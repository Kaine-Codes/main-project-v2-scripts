"""
alarm_persist.py -- re-score saved LOSO predictions with a persistence rule (no retraining).

Rule (Roshan, 2026-12-08): the alarm only turns on once the smoothed alert score has stayed >= threshold for
N consecutive decisions (one decision every 8 s). This is evaluate_events.EventParams.min_on_n; nothing else changes
(no extra lock-out after an alarm).

1. Diagnostic grid on the TEST files: thresholds x N, mean over seeds (do not pick the best row from this).
2. Fair choice per fold: on that fold's VALIDATION files, take the (thr, N) that catches the validation seizure with
   the fewest false alarms (none catches it -> default 0.5 / N=1); then score the fold's TEST files with it.

  python -X utf8 alarm_persist.py results/loso_chb08 results/loso_chb10 ... --out_dir results/alarm_persist
"""
import argparse
import json
import os
from dataclasses import replace

import numpy as np
import pandas as pd

import evaluate_events as EV

THRS = [0.5, 0.6, 0.7]
NS = [1, 4, 8, 15, 23, 38]          # decisions of 8 s: off, 32 s, ~1, 2, 3, 5 min


def load_part(run, fo, part, seed):
    fdir = os.path.join(run, f"fold{fo['id']}_{fo['test_seizure_file'].replace('.edf', '')}")
    groups = np.load(os.path.join(fdir, f"{part}.npz"))["groups"]
    probs = np.load(os.path.join(fdir, f"seed{seed}", f"predictions_{part}.npz"))["probs"].astype(np.float64)
    assert len(groups) == len(probs), f"{fdir} {part} seed{seed}: groups/probs length differ"
    return probs, groups, list(fo[part])


def score(run_ctx, probs, groups, files, thr, n):
    smap, ctx_map, sp, base = run_ctx
    r = EV.evaluate_partition(probs, groups, files, smap, *sp, replace(base, thr_on=thr, min_on_n=n), ctx_map)
    return EV.summarize(r), r["exposure_h"]


def analyse(run):
    fj = json.load(open(os.path.join(run, "folds.json")))
    ra = fj.get("args", {})
    first = fj["folds"][0]
    cfg = json.load(open(os.path.join(run, f"fold{first['id']}_{first['test_seizure_file'].replace('.edf', '')}",
                                      "fold_config.json")))
    sp = EV.seq_params(cfg)
    files = sorted({f for fo in fj["folds"] for f in fo["test"] + fo["val"]})
    base = EV.EventParams(smooth_k=ra.get("smooth_k", 3), sop_sec=ra.get("sop_min", 20.0) * 60)
    smap = EV.load_seizure_map(files, ra["summary"])
    ctx_map = EV.load_ctx_map(files, ra["summary"], base.sop_sec + base.post_excl_sec)
    ctx = (smap, ctx_map, sp, base)
    seeds = ra.get("seeds", [42, 123, 2026])
    name = os.path.basename(os.path.normpath(run))

    grid, chosen = [], []
    for seed in seeds:
        acc = {}
        for fo in fj["folds"]:
            te = load_part(run, fo, "test", seed)
            va = load_part(run, fo, "val", seed)
            best = None
            for thr in THRS:
                for n in NS:
                    st, ex = score(ctx, *te, thr, n)
                    a = acc.setdefault((thr, n), dict(hits=0, n=0, fa=0, ex=0.0, leads=[]))
                    a["hits"] += st["hits"]; a["n"] += st["n_seizures"]; a["fa"] += st["false_alarms"]
                    a["ex"] += ex; a["leads"] += st["leads_s"]
                    sv, exv = score(ctx, *va, thr, n)
                    key = (sv["hits"] < sv["n_seizures"], sv["false_alarms"] / max(exv, 1e-9), -thr, -n)
                    if best is None or key < best[0]:
                        best = (key, thr, n)
            thr, n = (best[1], best[2]) if not best[0][0] else (0.5, 1)
            st, ex = score(ctx, *te, thr, n)
            chosen.append(dict(run=name, seed=seed, fold=fo["id"], thr=thr, n=n, hits=st["hits"],
                               n_sz=st["n_seizures"], fa=st["false_alarms"], ex=ex,
                               lead=np.mean(st["leads_s"]) / 60 if st["leads_s"] else np.nan))
        for (thr, n), a in acc.items():
            grid.append(dict(run=name, seed=seed, thr=thr, n=n, caught=a["hits"], n_sz=a["n"],
                             fa_per_day=24 * a["fa"] / a["ex"], lead_min=np.mean(a["leads"]) / 60 if a["leads"] else np.nan))
    g = pd.DataFrame(grid).groupby(["run", "thr", "n"]).agg(
        caught=("caught", "mean"), n_sz=("n_sz", "first"), fa_per_day=("fa_per_day", "mean"),
        lead_min=("lead_min", "mean")).reset_index()
    c = pd.DataFrame(chosen)
    cs = c.groupby("seed").agg(caught=("hits", "sum"), n_sz=("n_sz", "sum"), fa=("fa", "sum"), ex=("ex", "sum"),
                               lead=("lead", "mean"))
    val = dict(run=name, caught=cs.caught.mean(), n_sz=int(cs.n_sz.iloc[0]),
               fa_per_day=(24 * cs.fa / cs.ex).mean(), lead_min=cs.lead.mean())
    return g, c, val


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--out_dir", default="results/alarm_persist")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    gs, cs, vs = zip(*(analyse(r) for r in a.runs))
    g, c, v = pd.concat(gs), pd.concat(cs), pd.DataFrame(vs)
    g["hold_s"] = g.n * 8
    g.to_csv(os.path.join(a.out_dir, "test_grid.csv"), index=False)
    c.to_csv(os.path.join(a.out_dir, "val_chosen_per_fold.csv"), index=False)
    v.to_csv(os.path.join(a.out_dir, "val_chosen_summary.csv"), index=False)
    pd.set_option("display.width", 200)
    print(g.round(2).to_string(index=False))
    print("\nChosen on validation, per fold:\n", v.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
