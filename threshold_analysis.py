"""
threshold_analysis.py
=====================
Per-patient THRESHOLD ANALYSIS of a finished LOSO run (run_loso.py). No training: it re-scores the saved
per-sequence test predictions (fold*/seed*/predictions_test.npz) with exactly the same alarm rules as
evaluate_events.py / run_loso.py (alert = P(pre)+P(ictal), smoothing, hysteresis, strict hit rule,
refractory period, exclusion zones incl. neighbouring-file zones).

Reporting rule (unchanged, D4 in the context file): PRIMARY = fixed threshold 0.5, SECONDARY = val@1.
This sweep is DIAGNOSTIC: it shows the trade-off curve. Never pick "the best threshold" from it and report
that as a result -- that would be choosing on test data.

What it produces in <exp_dir>/threshold_analysis[_tag]/
  fig_threshold_sweep.png  sensitivity vs threshold, FA/h vs threshold, sensitivity vs FA/h (with the
                           chance curve) and a per-seizure hit heatmap (hits out of n seeds per threshold)
  fig_confusion.png        4-class and 3-class window confusion matrices of the best checkpoints (test folds)
  fig_false_alarms.png     false-alarm context: per file, per time of day, alarm durations, feature deviations
  sweep.csv                one row per threshold (event metrics + decision-level confusion counts)
  per_seizure.csv          outcome of every seizure x seed x threshold
  false_alarms.csv         every COUNTED false alarm at every threshold
  false_alarm_context.csv  context of each counted false alarm at --fa_thr (default 0.5)
  false_alarm_features.csv feature deviations at false alarms vs at true warnings (per channel x feature)
  confusion.json, summary.json, README.md (everything in tables)
and the confusion matrices are also written into <exp_dir>/README.txt (a marked section, replaced on re-run).

Confusion matrices
  * 4-class window level: argmax of the best checkpoint (= best validation macro-F1) on each fold's TEST set,
    pooled over folds; per seed and summed over seeds. Threshold-free.
  * Decision level, per threshold: every 8-s decision is either inside a warning-worthy period
    ([onset - SOP, offset] of an own seizure = POSITIVE) or outside every exclusion zone (= NEGATIVE; same
    time base as the FA/h denominator). TP = alarm state ON in a positive decision, FP = ON in a negative one.
    Postictal-excluded and neighbouring-file zones are left out (they are neither).

False-alarm context (at --fa_thr) -- every counted false alarm gets:
  file, minute in file, alarm duration, peak alert score, whether P(ictal) or P(pre) drove it, clock time of
  day (from the summary's File Start Time), hours since the last / to the next seizure (whole patient clock),
  a category (pre-onset 20-60 min / post-seizure 10-60 min / file start / file end / interictal), how many
  seeds raised an alarm at the same place (systematic vs seed noise), and the input features that deviate
  most from normal EEG: robust z = (x - median) / (IQR/1.349) of the last 4-s window of the decisions around
  the alarm onset (+-2 decisions = +-16 s; per input the most deviant value is kept), against (a) all normal
  decisions of the same test fold and (b) the normal decisions of the same file (strictly positive inputs --
  powers, ratios -- on a log scale). An input "deviates" at |z| >= 4. Deviating vs (b) = a transient event
  inside the file; vs (a) only = the whole file is in a different state. The SAME rule is applied to ~2,000
  random moments of normal EEG per fold (the "background"): with 80 inputs x 5 decisions there are many
  chances for a chance deviation, so a flag only means something when it is clearly more frequent at false
  alarms than in the background. The feature "flags" (amplitude, fast/EMG-like, slowing, spiky, complexity)
  are HEURISTIC hints for where to look in the raw EEG, not diagnoses.

Usage
  # runs automatically at the end of run_loso.py (switch off with --no_threshold_analysis), or on any
  # finished run:
  python threshold_analysis.py --exp_dir results/exp_040_loso_chb08 --summary "CHB DATASET/chb08/chb08-summary.txt"
  python threshold_analysis.py --exp_dir results/exp_041_loso_chb10 --fa_thr 0.5 --thr_grid 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
  # cross-patient table + figure once several patients are done:
  python threshold_analysis.py --collect results/exp_040_loso_chb08 results/exp_041_loso_chb10 --out_dir results/threshold_summary
"""
import argparse
import csv
import glob
import json
import os
import re
from collections import Counter, defaultdict
from dataclasses import asdict, replace

import numpy as np

import evaluate_events as EV

CLASS_NAMES = EV.CLASS_NAMES
CLASS3 = ["Normal", "Preictal", "Ictal"]
DEFAULT_GRID = list(EV.THR_GRID)          # 0.1 ... 0.9

# per-channel feature names used by preprocess_chbmit (longest first so suffix matching is unambiguous)
FEATURE_KINDS = sorted(["hjorth_activity", "hjorth_mobility", "hjorth_complexity", "zero_crossing_rate",
                        "theta_alpha_ratio", "higuchi_fd", "gamma_beta_ratio", "theta_beta_ratio",
                        "beta_alpha_ratio", "kurtosis", "line_length"], key=len, reverse=True)
# heuristic families: an input that DEVIATES UPWARDS (|z| >= Z_FLAG) puts the alarm in that family
FAMILY = {"hjorth_activity": "amplitude", "line_length": "amplitude",
          "gamma_beta_ratio": "fast/EMG-like", "zero_crossing_rate": "fast/EMG-like",
          "hjorth_mobility": "fast/EMG-like", "beta_alpha_ratio": "fast/EMG-like",
          "theta_alpha_ratio": "slowing", "theta_beta_ratio": "slowing",
          "kurtosis": "spiky/transient", "higuchi_fd": "complexity", "hjorth_complexity": "complexity"}
Z_FLAG = 4.0          # an input "deviates" when its robust z (log scale for positive inputs) is >= 4
HOUR_BINS = [(0, 4), (4, 8), (8, 12), (12, 16), (16, 20), (20, 24)]

# chart colours (validated reference palette, fixed order) + text inks
C_BLUE, C_ORANGE, C_AQUA, C_GRAY = "#257de0", "#f47230", "#00b894", "#8a8a8a"
C_TEXT, C_TEXT2, C_GRID = "#191919", "#666666", "#e6e6e6"

README_BEGIN = "=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ==="
README_END = "=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ==="


# ============================================================================ helpers
def split_feature(name):
    for k in FEATURE_KINDS:
        if name.endswith("_" + k):
            return name[: -len(k) - 1], k
    return name, name


def fdn_of(fold):
    return f"fold{fold['id']}_{fold['test_seizure_file'].replace('.edf', '')}"


def sd(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    return float(np.std(x, ddof=1)) if len(x) > 1 else 0.0


def nanmean(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    return float(np.mean(x)) if x else float("nan")


def fmt(v, nd=2):
    return "n/a" if v is None or (isinstance(v, float) and not np.isfinite(v)) else f"{v:.{nd}f}"


def cm_from(y, pred, k=4):
    return np.bincount(k * np.asarray(y, int) + np.asarray(pred, int), minlength=k * k).reshape(k, k)


def cm_scores(cm):
    tp = np.diag(cm).astype(float)
    rec = np.divide(tp, cm.sum(1), out=np.full(len(tp), np.nan), where=cm.sum(1) > 0)
    prec = np.divide(tp, cm.sum(0), out=np.full(len(tp), np.nan), where=cm.sum(0) > 0)
    f1 = np.where((rec + prec) > 0, 2 * rec * prec / np.where((rec + prec) > 0, rec + prec, 1), 0.0)
    f1 = np.where(cm.sum(1) > 0, f1, np.nan)
    return prec, rec, f1, float(np.nanmean(f1))


def collapse3(y):
    return np.array([0, 1, 2, 0])[np.asarray(y, int)]


def zones_masks(t, own, ctx, p):
    """positive = [onset - SOP, offset] of own seizures; excluded = any [onset - SOP, offset + post] zone."""
    pos = np.zeros(len(t), bool)
    excl = np.zeros(len(t), bool)
    for on, off in own:
        pos |= (t >= on - p.sop_sec) & (t <= off)
        excl |= (t >= on - p.sop_sec) & (t <= off + p.post_excl_sec)
    for on, off in ctx:
        excl |= (t >= on - p.sop_sec) & (t <= off + p.post_excl_sec)
    return pos, ~excl


# ============================================================================ loading
def load_run(exp_dir, pred_dir=None, seeds=None):
    fj_path = os.path.join(exp_dir, "folds.json")
    if not os.path.isfile(fj_path):
        raise SystemExit(f"{fj_path} not found -- is {exp_dir} a run_loso.py experiment folder?")
    fj = json.load(open(fj_path))
    run_args = fj.get("args", {})
    pred_root = pred_dir or exp_dir
    folds = []
    for fo in fj["folds"]:
        fdn = fdn_of(fo)
        fdir = os.path.join(exp_dir, fdn)
        te_path, fc_path = os.path.join(fdir, "test.npz"), os.path.join(fdir, "fold_config.json")
        if not os.path.isfile(fc_path) and not glob.glob(os.path.join(pred_root, fdn, "seed*", "predictions_test.npz")):
            print(f"[warn] {fdn}: skipped (never trained, e.g. 0 training Preictal in run_loso.py)")
            continue
        if not (os.path.isfile(te_path) and os.path.isfile(fc_path)):
            raise SystemExit(f"{fdir} lacks test.npz / fold_config.json (written by run_loso.py)")
        cfg = json.load(open(fc_path))
        te = np.load(te_path, allow_pickle=False)
        X = te["features"]
        Xlast = (X[:, -1, :] if X.ndim == 3 else X).astype(np.float32)   # last 4-s window = decision time
        del X
        fnames = [str(s) for s in te["feature_names"]] if "feature_names" in te.files else \
            [f"f{i}" for i in range(Xlast.shape[1])]
        if seeds:
            sl = list(seeds)
        else:
            sl = sorted(int(m.group(1)) for d in glob.glob(os.path.join(pred_root, fdn, "seed*"))
                        if (m := re.search(r"seed(\d+)$", d)))
        preds = {}
        for s in sl:
            p = os.path.join(pred_root, fdn, f"seed{s}", "predictions_test.npz")
            if not os.path.isfile(p):
                print(f"  [warn] missing {p} -- seed {s} skipped for fold {fo['id']}")
                continue
            pr = np.load(p)
            if len(pr["probs"]) != len(te["groups"]):
                raise SystemExit(f"{p}: {len(pr['probs'])} predictions vs {len(te['groups'])} sequences in test.npz")
            preds[s] = pr["probs"].astype(np.float64)
        folds.append({"id": fo["id"], "fdn": fdn, "test_seizure_file": fo["test_seizure_file"],
                      "test_files": list(fo["test"]), "cfg": cfg, "groups": te["groups"],
                      "y": te["labels"].astype(int), "Xlast": Xlast, "feat_names": fnames, "preds": preds})
    return folds, run_args


def global_clock(summary):
    """(clock {file: (start, end)}, [(abs_onset, abs_offset)] of every seizure in the summary)."""
    from preprocess_chbmit import parse_file_clock_times, parse_seizure_summary
    try:
        clock = parse_file_clock_times(summary)
    except Exception as e:                                   # noqa: BLE001 -- context only, never fatal
        print(f"  [warn] no file clock times ({e!r}): time-of-day / hours-to-seizure context disabled")
        return {}, []
    sz = []
    for name, (c0, _) in clock.items():
        try:
            for on, off in parse_seizure_summary(summary, name):
                sz.append((c0 + on, c0 + off))
        except ValueError:
            pass
    return clock, sorted(sz)


# ============================================================================ analysis
def run_analysis(exp_dir, summary=None, pred_dir=None, seeds=None, thr_grid=None, fa_thr=0.5,
                 smooth_k=None, persist_n=None, sop_min=None, sph_min=None, ctx_zones=None,
                 out_dir=None, tag="", recur_tol_s=120.0, make_plots=True):
    thr_grid = sorted(float(x) for x in (thr_grid or DEFAULT_GRID))
    folds, ra = load_run(exp_dir, pred_dir, seeds)
    # alarm parameters: explicit argument > the run's own folds.json args > run_loso defaults
    smooth_k = smooth_k if smooth_k is not None else ra.get("smooth_k", 3)
    persist_n = persist_n if persist_n is not None else ra.get("persist_n", 1)
    sop_min = sop_min if sop_min is not None else ra.get("sop_min", 20.0)
    sph_min = sph_min if sph_min is not None else ra.get("sph_min", 0.0)
    ctx_zones = ctx_zones if ctx_zones is not None else not ra.get("no_ctx_zones", False)
    cfg0 = folds[0]["cfg"]
    patient = ra.get("patient") or os.path.basename(cfg0.get("patient_dir", "")) or "patient"
    if summary is None:
        summary = ra.get("summary") or glob.glob(os.path.join(cfg0["patient_dir"], "*-summary.txt"))[0]
    out_dir = out_dir or os.path.join(exp_dir, f"threshold_analysis{tag}")
    os.makedirs(out_dir, exist_ok=True)

    seq_len, stride, hop, win = EV.seq_params(cfg0)
    step = stride * hop
    files = sorted({f for fo in folds for f in fo["test_files"]})
    smap = EV.load_seizure_map(files, summary)
    base = EV.EventParams(smooth_k=smooth_k, min_on_n=persist_n, sop_sec=sop_min * 60, sph_sec=sph_min * 60)
    ctx_map = EV.load_ctx_map(files, summary, base.sop_sec + base.post_excl_sec) if ctx_zones else {}
    all_seeds = sorted({s for fo in folds for s in fo["preds"]})
    if not all_seeds:
        raise SystemExit("No predictions found -- nothing to analyse.")
    win_h = (base.sop_sec - base.sph_sec) / 3600.0
    print(f"\n[threshold analysis] {patient}: {len(folds)} folds, seeds {all_seeds}, thresholds {thr_grid}, "
          f"smooth_k={smooth_k} persist_n={persist_n} SOP={sop_min:g} min SPH={sph_min:g} min "
          f"ctx_zones={'on' if ctx_map else 'off'}")

    # per fold: decision times per file, eligibility, positive zones (seed independent)
    for fo in folds:
        fo["slices"] = []
        for gi, f in enumerate(fo["test_files"]):
            idx = np.where(fo["groups"] == gi)[0]
            if len(idx) == 0:
                continue
            t = EV.decision_times(len(idx), seq_len, stride, hop, win)
            pos, neg = zones_masks(t, smap.get(f, []), ctx_map.get(f, []), base)
            fo["slices"].append({"file": f, "idx": idx, "t": t, "pos": pos, "neg": neg})

    # ------------------------------------------------------------------ 1. sweep
    sweep_rows, seizure_rows, fa_rows = [], [], []
    for thr in thr_grid:
        p = replace(base, thr_on=thr)
        per_seed = []
        for s in all_seeds:
            a = dict(n=0, hits=0, early=0, fa=0, exposure=0.0, leads=[], ictal=0, tp=0, fn=0, fp=0, tn=0)
            for fo in folds:
                if s not in fo["preds"]:
                    continue
                P = fo["preds"][s]
                res = EV.evaluate_partition(P, fo["groups"], fo["test_files"], smap, seq_len, stride, hop, win,
                                            p, ctx_map)
                sm = EV.summarize(res)
                a["n"] += sm["n_seizures"]; a["hits"] += sm["hits"]; a["early"] += sm["early_persisting"]
                a["fa"] += sm["false_alarms"]; a["exposure"] += res["exposure_h"]; a["leads"] += sm["leads_s"]
                a["ictal"] += sm["ictal_detected"]
                for z in res["seizures"]:
                    seizure_rows.append({"thr": thr, "seed": s, "fold": fo["id"], "file": z["file"],
                                         "onset_s": z["onset"], "outcome": z["outcome"],
                                         "lead_min": None if z["lead_s"] is None else round(z["lead_s"] / 60, 2),
                                         "ictal_detected": z["ictal_detected"],
                                         "ictal_latency_s": z["ictal_latency_s"]})
                for al in res["alarms"]:
                    if al["counted_fa"]:
                        fa_rows.append({"thr": thr, "seed": s, "fold": fo["id"], "file": al["file"],
                                        "t_min": round(al["t_s"] / 60, 2),
                                        "dur_min": round((al["run_end_s"] - al["t_s"]) / 60, 2),
                                        "rel_onset_min": None if al["rel_onset_s"] is None
                                        else round(al["rel_onset_s"] / 60, 1),
                                        "persists_into_window": al["persists_into_window"]})
                for sl in fo["slices"]:                  # decision-level confusion
                    sc = EV.alert_signal(P[sl["idx"]], p.smooth_k)
                    st = EV.alarm_state(sc, p.thr_on, p.hysteresis, p.min_on_n)
                    a["tp"] += int((st & sl["pos"]).sum()); a["fn"] += int((~st & sl["pos"]).sum())
                    a["fp"] += int((st & sl["neg"]).sum()); a["tn"] += int((~st & sl["neg"]).sum())
            a["sens"] = a["hits"] / a["n"] if a["n"] else float("nan")
            a["sens_len"] = (a["hits"] + a["early"]) / a["n"] if a["n"] else float("nan")
            a["fa_h"] = a["fa"] / a["exposure"] if a["exposure"] else float("nan")
            a["lead_min"] = float(np.mean(a["leads"])) / 60 if a["leads"] else float("nan")
            per_seed.append(a)
        g = lambda k: [x[k] for x in per_seed]                       # noqa: E731
        tp, fn, fp, tn = (int(sum(g(k))) for k in ("tp", "fn", "fp", "tn"))
        fa_h = nanmean(g("fa_h"))
        sweep_rows.append({
            "thr": thr, "n_seeds": len(per_seed), "n_seizures": per_seed[0]["n"],
            "sens_mean": nanmean(g("sens")), "sens_sd": sd(g("sens")), "hits_per_seed": nanmean(g("hits")),
            "sens_lenient_mean": nanmean(g("sens_len")), "early_per_seed": nanmean(g("early")),
            "fa_h_mean": fa_h, "fa_h_sd": sd(g("fa_h")), "fa_total": int(sum(g("fa"))),
            "exposure_h_per_seed": nanmean(g("exposure")), "lead_min_mean": nanmean(g("lead_min")),
            "ictal_detected_per_seed": nanmean(g("ictal")),
            "chance_sens": 1 - np.exp(-fa_h * win_h) if np.isfinite(fa_h) else float("nan"),
            "dec_TP": tp, "dec_FN": fn, "dec_FP": fp, "dec_TN": tn,
            "dec_sens": tp / (tp + fn) if tp + fn else float("nan"),
            "dec_spec": tn / (tn + fp) if tn + fp else float("nan"),
            "dec_ppv": tp / (tp + fp) if tp + fp else float("nan"),
        })
        r = sweep_rows[-1]
        print(f"  thr {thr:.2f}: sens {r['sens_mean']:.2f}+-{r['sens_sd']:.2f} ({r['hits_per_seed']:.1f}/"
              f"{r['n_seizures']})  FA/h {r['fa_h_mean']:.2f}+-{r['fa_h_sd']:.2f}  lead {fmt(r['lead_min_mean'], 1)} min"
              f"  chance {r['chance_sens']:.2f}")

    # per-seizure matrix: hits out of n seeds at each threshold
    sz_keys = sorted({(z["file"], z["onset_s"]) for z in seizure_rows}, key=lambda k: (k[0], k[1]))
    sz_hits = {k: {} for k in sz_keys}
    sz_lead = {k: {} for k in sz_keys}
    for z in seizure_rows:
        k = (z["file"], z["onset_s"])
        sz_hits[k].setdefault(z["thr"], []).append(z["outcome"] == "hit")
        if z["lead_min"] is not None:
            sz_lead[k].setdefault(z["thr"], []).append(z["lead_min"])

    # ------------------------------------------------------------------ 2. confusion matrices (best checkpoints)
    cms = {}
    for s in all_seeds:
        ys, ps = [], []
        for fo in folds:
            if s in fo["preds"]:
                ys.append(fo["y"]); ps.append(fo["preds"][s].argmax(1))
        cms[s] = cm_from(np.concatenate(ys), np.concatenate(ps))
    cm4 = sum(cms.values())
    cm3 = np.zeros((3, 3), int)
    for i in range(4):
        for j in range(4):
            cm3[collapse3([i])[0], collapse3([j])[0]] += cm4[i, j]
    f1_4_seed = {s: cm_scores(c)[3] for s, c in cms.items()}
    f1_3_seed = {}
    for s, c in cms.items():
        c3 = np.zeros((3, 3), int)
        for i in range(4):
            for j in range(4):
                c3[collapse3([i])[0], collapse3([j])[0]] += c[i, j]
        f1_3_seed[s] = cm_scores(c3)[3]
    conf = {"note": "window-level test confusion of the best checkpoints (argmax), pooled over folds; "
                    "rows = true class, columns = predicted class",
            "classes4": CLASS_NAMES, "per_seed": {str(s): c.tolist() for s, c in cms.items()},
            "sum_over_seeds": cm4.tolist(), "classes3": CLASS3, "sum_over_seeds_3class": cm3.tolist(),
            "macro_f1_4class_per_seed": {str(k): v for k, v in f1_4_seed.items()},
            "macro_f1_3class_per_seed": {str(k): v for k, v in f1_3_seed.items()},
            "decision_level_per_threshold": [{k: r[k] for k in ("thr", "dec_TP", "dec_FN", "dec_FP", "dec_TN",
                                                                "dec_sens", "dec_spec", "dec_ppv")}
                                             for r in sweep_rows]}
    json.dump(conf, open(os.path.join(out_dir, "confusion.json"), "w"), indent=1, default=float)

    # ------------------------------------------------------------------ 3. false-alarm context at fa_thr
    fa_ctx, hit_ctx, bg_ctx, feat_names = false_alarm_context(folds, all_seeds, smap, ctx_map, base, fa_thr, summary,
                                                      seq_params=(seq_len, stride, hop, win),
                                                      recur_tol_s=recur_tol_s)
    tod = time_of_day_rates(folds, fa_ctx, all_seeds, summary, step)
    persist = []
    for N in (1, 2, 3, 4, 5):
        p = replace(base, thr_on=fa_thr, min_on_n=N)
        ss, ff = [], []
        for s in all_seeds:
            hits = n = fa = 0; ex = 0.0
            for fo in folds:
                if s in fo["preds"]:
                    r_ = EV.evaluate_partition(fo["preds"][s], fo["groups"], fo["test_files"], smap, seq_len,
                                               stride, hop, win, p, ctx_map)
                    sm = EV.summarize(r_); hits += sm["hits"]; n += sm["n_seizures"]; fa += sm["false_alarms"]
                    ex += r_["exposure_h"]
            ss.append(hits / n if n else np.nan); ff.append(fa / ex if ex else np.nan)
        persist.append({"persist_n": N, "sens_mean": nanmean(ss), "fa_h_mean": nanmean(ff)})
    feat_table = feature_contrast(fa_ctx, hit_ctx, bg_ctx, feat_names)

    # ------------------------------------------------------------------ 4. write files
    def wcsv(name, rows, fields=None):
        if not rows:
            open(os.path.join(out_dir, name), "w").close()
            return
        fields = fields or list(rows[0])
        with open(os.path.join(out_dir, name), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
            w.writeheader(); w.writerows(rows)

    wcsv("sweep.csv", sweep_rows)
    wcsv("per_seizure.csv", seizure_rows)
    wcsv("false_alarms.csv", fa_rows, ["thr", "seed", "fold", "file", "t_min", "dur_min", "rel_onset_min",
                                       "persists_into_window"])
    wcsv("false_alarm_context.csv", [{k: v for k, v in r.items() if not k.startswith("_")} for r in fa_ctx])
    wcsv("false_alarm_features.csv", feat_table)
    meta = {"patient": patient, "exp_dir": exp_dir, "summary": summary, "seeds": all_seeds,
            "n_folds": len(folds), "thr_grid": thr_grid, "fa_thr": fa_thr,
            "alarm_params": asdict(base), "ctx_zones": bool(ctx_map), "step_s": step,
            "sweep": sweep_rows, "persist_rescore": persist, "time_of_day": tod,
            "background_moments": len(bg_ctx),
            "macro_f1_4class_per_seed": f1_4_seed, "macro_f1_3class_per_seed": f1_3_seed}
    json.dump(meta, open(os.path.join(out_dir, "summary.json"), "w"), indent=1, default=float)

    if make_plots:
        try:
            plot_sweep(os.path.join(out_dir, "fig_threshold_sweep.png"), patient, sweep_rows, sz_keys, sz_hits,
                       thr_grid, win_h, len(all_seeds))
            plot_confusion(os.path.join(out_dir, "fig_confusion.png"), patient, cm4, cm3, len(all_seeds))
            plot_false_alarms(os.path.join(out_dir, "fig_false_alarms.png"), patient, fa_ctx, hit_ctx, tod,
                              feat_table, fa_thr, step)
        except Exception as e:                                       # noqa: BLE001
            print(f"  [warn] plotting failed ({e!r}); the CSV/JSON/README outputs are complete")

    md = build_readme(patient, exp_dir, meta, sweep_rows, sz_keys, sz_hits, sz_lead, thr_grid, cms, cm4, cm3,
                      f1_4_seed, f1_3_seed, fa_ctx, hit_ctx, bg_ctx, tod, persist, feat_table, fa_thr, step)
    open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8").write(md)
    write_readme_txt_section(exp_dir, tag, cms, cm4, cm3, f1_4_seed, f1_3_seed, sweep_rows, out_dir)
    print(f"[threshold analysis] outputs -> {out_dir}  (README.md, fig_*.png, *.csv); confusion matrices also "
          f"in {os.path.join(exp_dir, 'README' + tag + '.txt')}")
    return meta


# ---------------------------------------------------------------------------- false alarms
def false_alarm_context(folds, seeds, smap, ctx_map, base, fa_thr, summary, seq_params, recur_tol_s=120.0):
    seq_len, stride, hop, win = seq_params
    step = stride * hop
    p = replace(base, thr_on=fa_thr)
    clock, all_sz = global_clock(summary)
    fa_ctx, hit_ctx, bg = [], [], []
    feat_names = folds[0]["feat_names"]
    edges_by_file = defaultdict(list)           # every false-alarm EDGE (counted or not): recurrence check

    for fo in folds:
        X = fo["Xlast"].astype(np.float64)
        pos_cols = (X > 0).all(0)                   # strictly positive inputs (powers, ratios, ...) -> log scale
        X[:, pos_cols] = np.log(X[:, pos_cols])
        # robust reference: all NORMAL decisions (outside every exclusion zone) of this test fold
        neg_idx = np.concatenate([sl["idx"][sl["neg"]] for sl in fo["slices"]]) if fo["slices"] else []
        med_f, sc_f = robust_ref(X[neg_idx] if len(neg_idx) else X)
        file_ref = {}
        for sl in fo["slices"]:
            ii = sl["idx"][sl["neg"]]
            file_ref[sl["file"]] = robust_ref(X[ii]) if len(ii) >= 30 else (None, None)
        bg += background_sample(fo, X, med_f, sc_f, file_ref)
        for s in seeds:
            if s not in fo["preds"]:
                continue
            P = fo["preds"][s]
            for sl in fo["slices"]:
                f, idx, t = sl["file"], sl["idx"], sl["t"]
                sc = EV.alert_signal(P[idx], p.smooth_k)
                st = EV.alarm_state(sc, p.thr_on, p.hysteresis, p.min_on_n)
                r = EV.evaluate_file(t, P[idx], smap.get(f, []), p, step, f, ctx_map.get(f, []))
                for al in r["alarms"]:
                    if al["kind"] == "false_alarm":
                        edges_by_file[f].append((s, al["t_s"]))
                    if not (al["counted_fa"] or al["kind"] == "hit_window"):
                        continue
                    i = int(np.searchsorted(t, al["t_s"] - 1e-6))
                    j = i
                    while j < len(t) and st[j]:
                        j += 1
                    j = max(j, i + 1)
                    rows = idx[i:j]
                    # features around the alarm ONSET (+-2 decisions = +-16 s): per input, the most deviant value
                    # (averaging over a long alarm would dilute a short artefact that triggered it)
                    nb = idx[max(0, i - 2):min(len(idx), i + 3)]
                    zf = peak_z(X[nb], med_f, sc_f)
                    mfi, sfi = file_ref[f]
                    zl = peak_z(X[nb], mfi, sfi) if mfi is not None else np.full_like(zf, np.nan)
                    rec = {"seed": s, "fold": fo["id"], "file": f, "kind": al["kind"],
                           "t_min": round(al["t_s"] / 60, 2),
                           "n_decisions": j - i, "dur_min": round((j - i) * step / 60, 2),
                           "ends_at_file_end": j >= len(t),
                           "peak_alert": round(float(sc[i:j].max()), 3),
                           "mean_p_pre": round(float(P[rows, 1].mean()), 3),
                           "mean_p_ictal": round(float(P[rows, 2].mean()), 3),
                           "_zf": zf, "_zl": zl}
                    rec["driver"] = "ictal-like" if rec["mean_p_ictal"] > rec["mean_p_pre"] else "preictal-like"
                    if al["kind"] == "hit_window":
                        rec["lead_min"] = round(-al["rel_onset_s"] / 60, 2) if al["rel_onset_s"] is not None else None
                        hit_ctx.append(rec)
                        continue
                    # ---- timing context
                    rec["min_from_file_start"] = round((al["t_s"] - t[0]) / 60, 1)
                    rec["min_to_file_end"] = round((t[-1] - al["t_s"]) / 60, 1)
                    h_next = h_last = None
                    if f in clock:
                        at = clock[f][0] + al["t_s"]
                        rec["clock_hour"] = round((at % 86400) / 3600, 2)
                        nxt = [on - at for on, _ in all_sz if on > at]
                        lst = [at - off for _, off in all_sz if off < at]
                        h_next = min(nxt) / 3600 if nxt else None
                        h_last = min(lst) / 3600 if lst else None
                    else:
                        rec["clock_hour"] = None
                        own = smap.get(f, [])
                        nxt = [on - al["t_s"] for on, _ in own if on > al["t_s"]]
                        lst = [al["t_s"] - off for _, off in own if off < al["t_s"]]
                        h_next = min(nxt) / 3600 if nxt else None
                        h_last = min(lst) / 3600 if lst else None
                    rec["h_to_next_seizure"] = None if h_next is None else round(h_next, 2)
                    rec["h_since_last_seizure"] = None if h_last is None else round(h_last, 2)
                    if h_next is not None and h_next * 60 <= 60:
                        cat = "pre-onset 20-60 min (just outside the warning window)"
                    elif h_last is not None and h_last * 60 <= 60:
                        cat = "post-seizure 10-60 min after offset"
                    elif al["t_s"] - t[0] <= 300:
                        cat = "file start (<= 5 min after the first decision)"
                    elif t[-1] - al["t_s"] <= 120:
                        cat = "file end (last 2 min)"
                    else:
                        cat = "interictal (> 60 min from any seizure)"
                    rec["category"] = cat
                    fa_ctx.append(rec)

    # features, flags -- same rule for false alarms, true warnings and random normal moments (background)
    for rec in fa_ctx + hit_ctx + bg:
        describe(rec, feat_names)
    n_seeds = len(seeds)
    for rec in fa_ctx:
        same = {s for s, tt in edges_by_file[rec["file"]] if abs(tt / 60 - rec["t_min"]) * 60 <= recur_tol_s}
        rec["n_seeds_same_place"] = len(same)
        rec["recurring"] = n_seeds > 1 and len(same) >= 2
    return fa_ctx, hit_ctx, bg, feat_names


def describe(rec, feat_names):
    zf, zl = rec["_zf"], rec["_zl"]
    dev_f = np.isfinite(zf) & (np.abs(zf) >= Z_FLAG)
    dev_l = np.isfinite(zl) & (np.abs(zl) >= Z_FLAG)
    rec["_dev"] = dev_f
    order = np.argsort(-np.nan_to_num(np.abs(zf), nan=-1))
    rec["top_features"] = "; ".join(f"{feat_names[k]} {zf[k]:+.1f}{'*' if dev_f[k] else ''}"
                                    for k in order[:3] if np.isfinite(zf[k]))
    rec["n_inputs_dev"] = int(dev_f.sum())
    rec["n_channels_dev"] = len({split_feature(feat_names[k])[0] for k in np.where(dev_f)[0]})
    rec["max_abs_z_fold"] = round(float(np.nanmax(np.abs(zf))), 2) if np.isfinite(zf).any() else None
    rec["max_abs_z_file"] = round(float(np.nanmax(np.abs(zl))), 2) if np.isfinite(zl).any() else None
    fam = set()
    for k in np.where(dev_f & (zf > 0))[0]:
        fam.add(FAMILY.get(split_feature(feat_names[k])[1], "other"))
    for k in np.where(dev_f & (zf < 0))[0]:
        if FAMILY.get(split_feature(feat_names[k])[1]) == "complexity":
            fam.add("complexity")
    rec["flags"] = ",".join(sorted(fam)) or "-"
    if dev_l.any():
        rec["deviation_type"] = "transient (differs from the rest of its own file)"
    elif dev_f.any():
        rec["deviation_type"] = "file-level state (the whole file differs from the fold)"
    else:
        rec["deviation_type"] = "no input beyond normal variation"


def background_sample(fo, X, med_f, sc_f, file_ref, n_samples=2000, seed=0):
    """Random moments of NORMAL EEG of this fold, described with exactly the same rule as the false alarms:
    the base rate a flag must beat before it means anything (80 inputs x 5 decisions give many chances)."""
    rng = np.random.default_rng(seed + int(fo["id"]))
    cand = [(sl, p) for sl in fo["slices"] for p in np.where(sl["neg"])[0]]
    if not cand:
        return []
    out = []
    for c in rng.choice(len(cand), min(n_samples, len(cand)), replace=False):
        sl, p = cand[c]
        nb = sl["idx"][max(0, p - 2):min(len(sl["idx"]), p + 3)]
        mfi, sfi = file_ref[sl["file"]]
        zf = peak_z(X[nb], med_f, sc_f)
        out.append({"_zf": zf, "_zl": peak_z(X[nb], mfi, sfi) if mfi is not None else np.full_like(zf, np.nan)})
    return out


def peak_z(Xn, med, scale):
    """Robust z of each decision in Xn (n, F); per feature return the value with the largest |z|."""
    Z = (Xn - med) / scale
    A = np.where(np.isfinite(Z), np.abs(Z), -1.0)
    k = A.argmax(0)
    out = Z[k, np.arange(Z.shape[1])]
    return np.where(A.max(0) >= 0, out, np.nan)


def robust_ref(X):
    med = np.median(X, axis=0)
    q75, q25 = np.percentile(X, [75, 25], axis=0)
    scale = (q75 - q25) / 1.349
    scale = np.where(scale > 1e-12, scale, np.nan)
    return med, scale


def time_of_day_rates(folds, fa_ctx, seeds, summary, step):
    """False alarms per hour of exposure, split by clock time of day (exposure = normal decisions)."""
    try:
        from preprocess_chbmit import parse_file_clock_times
        clock = parse_file_clock_times(summary)
    except Exception:                                                # noqa: BLE001
        return []
    expo = np.zeros(len(HOUR_BINS))
    for fo in folds:
        n_s = sum(1 for s in seeds if s in fo["preds"])
        for sl in fo["slices"]:
            if sl["file"] not in clock:
                continue
            hrs = ((clock[sl["file"]][0] + sl["t"][sl["neg"]]) % 86400) / 3600
            for b, (lo, hi) in enumerate(HOUR_BINS):
                expo[b] += ((hrs >= lo) & (hrs < hi)).sum() * step / 3600 * n_s
    out = []
    for b, (lo, hi) in enumerate(HOUR_BINS):
        n = sum(1 for r in fa_ctx if r.get("clock_hour") is not None and lo <= r["clock_hour"] < hi)
        out.append({"hours": f"{lo:02d}-{hi:02d}", "false_alarms": n, "exposure_h_all_seeds": round(expo[b], 2),
                    "fa_per_h": n / expo[b] if expo[b] > 0 else float("nan")})
    return out


def feature_contrast(fa_ctx, hit_ctx, bg_ctx, feat_names):
    rows = []
    for k, name in enumerate(feat_names):
        ch, kind = split_feature(name)
        zf = np.array([r["_zf"][k] for r in fa_ctx]) if fa_ctx else np.array([])
        zh = np.array([r["_zf"][k] for r in hit_ctx]) if hit_ctx else np.array([])
        rows.append({"feature": name, "channel": ch, "kind": kind,
                     "fa_mean_z": nanmean(list(zf)),
                     "fa_median_z": float(np.nanmedian(zf)) if len(zf) and np.isfinite(zf).any() else float("nan"),
                     "fa_frac_deviating": float(np.mean([r["_dev"][k] for r in fa_ctx])) if fa_ctx else float("nan"),
                     "hit_mean_z": nanmean(list(zh)),
                     "hit_frac_deviating": float(np.mean([r["_dev"][k] for r in hit_ctx])) if hit_ctx else float("nan"),
                     "background_frac_deviating": float(np.mean([r["_dev"][k] for r in bg_ctx])) if bg_ctx else float("nan"),
                     "n_fa": len(zf), "n_hit_edges": len(zh)})
    rows.sort(key=lambda r: -(abs(r["fa_mean_z"]) if np.isfinite(r["fa_mean_z"]) else -1))
    return rows


# ============================================================================ plots
def _style(ax, title=None):
    ax.grid(True, color=C_GRID, lw=0.6)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#bbbbbb")
    ax.tick_params(colors=C_TEXT2, labelsize=8)
    ax.xaxis.label.set_color(C_TEXT2); ax.yaxis.label.set_color(C_TEXT2)
    if title:
        ax.set_title(title, fontsize=10, color=C_TEXT, loc="left")


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def plot_sweep(path, patient, rows, sz_keys, sz_hits, grid, win_h, n_seeds):
    plt = _plt()
    thr = np.array([r["thr"] for r in rows])
    sens, ssd = np.array([r["sens_mean"] for r in rows]), np.array([r["sens_sd"] for r in rows])
    slen = np.array([r["sens_lenient_mean"] for r in rows])
    fah, fsd = np.array([r["fa_h_mean"] for r in rows]), np.array([r["fa_h_sd"] for r in rows])
    chance = np.array([r["chance_sens"] for r in rows])
    fig = plt.figure(figsize=(13, 9.5))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.38, wspace=0.25)

    ax = fig.add_subplot(gs[0, 0])
    ax.fill_between(thr, np.clip(sens - ssd, 0, 1), np.clip(sens + ssd, 0, 1), color=C_BLUE, alpha=0.15, lw=0)
    ax.plot(thr, sens, "-o", color=C_BLUE, lw=2, ms=6, label="strict sensitivity (mean, band = SD over seeds)")
    ax.plot(thr, slen, ":", color=C_BLUE, lw=1.5, label="incl. early-persisting alarms (not hits)")
    ax.plot(thr, chance, "--", color=C_GRAY, lw=1.5, label="chance at the same FA/h")
    ax.axvline(0.5, color=C_TEXT2, lw=0.8, ls="-")
    ax.text(0.505, 1.02, "primary 0.5", fontsize=8, color=C_TEXT2, va="bottom")
    ax.set_xlabel("alarm threshold"); ax.set_ylabel("seizures warned (fraction)")
    ax.set_ylim(-0.02, 1.08); ax.set_xticks(grid)
    _style(ax, "(a) Sensitivity vs threshold")
    ax.legend(fontsize=7.5, frameon=False, loc="lower left")

    ax = fig.add_subplot(gs[0, 1])
    ax.fill_between(thr, np.clip(fah - fsd, 0, None), fah + fsd, color=C_ORANGE, alpha=0.15, lw=0)
    ax.plot(thr, fah, "-o", color=C_ORANGE, lw=2, ms=6)
    for x, y in zip(thr, fah):
        if np.isfinite(y):
            ax.annotate(f"{y:.2f}", (x, y), textcoords="offset points", xytext=(0, 7), ha="center",
                        fontsize=7.5, color=C_TEXT2)
    ax.axvline(0.5, color=C_TEXT2, lw=0.8)
    ax.set_xlabel("alarm threshold"); ax.set_ylabel("false alarms per hour"); ax.set_xticks(grid)
    ax.set_ylim(bottom=0)
    _style(ax, "(b) False alarms / hour vs threshold (band = SD over seeds)")

    ax = fig.add_subplot(gs[1, 0])
    xmax = max(np.nanmax(fah) * 1.15 if np.isfinite(fah).any() else 1.0, 0.5)
    xx = np.linspace(0, xmax, 200)
    ax.plot(xx, 1 - np.exp(-xx * win_h), "--", color=C_GRAY, lw=1.5, label="chance (random alarms)")
    ax.plot(fah, sens, "-", color=C_BLUE, lw=0.8, alpha=0.35)            # thin guide in threshold order
    ax.plot(fah, sens, "o", color=C_BLUE, ms=7, mec="white", mew=1.5, label="model (one point per threshold)")
    groups = defaultdict(list)                                           # identical points share one label
    for x, y, t_ in zip(fah, sens, thr):
        if np.isfinite(x):
            groups[(round(float(x), 3), round(float(y), 3))].append(t_)
    for (x, y), ts in groups.items():
        ax.annotate(", ".join(f"{t_:g}" for t_ in ts), (x, y), textcoords="offset points", xytext=(6, -11),
                    fontsize=7.5, color=C_TEXT, fontweight="bold" if any(abs(t_ - 0.5) < 1e-9 for t_ in ts) else "normal")
    ax.set_xlabel("false alarms per hour"); ax.set_ylabel("seizures warned (fraction)")
    ax.set_xlim(0, xmax); ax.set_ylim(-0.02, 1.05)
    _style(ax, "(c) Trade-off curve (labels = threshold)")
    ax.legend(fontsize=7.5, frameon=False, loc="lower right")

    ax = fig.add_subplot(gs[1, 1])
    M = np.array([[np.mean(sz_hits[k].get(t_, [np.nan])) for t_ in grid] for k in sz_keys]) if sz_keys else np.zeros((1, len(grid)))
    im = ax.imshow(M, aspect="auto", cmap="Blues", vmin=0, vmax=1)
    for i, k in enumerate(sz_keys):
        for j, t_ in enumerate(grid):
            h = sz_hits[k].get(t_, [])
            if h:
                v = np.mean(h)
                ax.text(j, i, f"{sum(h)}/{len(h)}", ha="center", va="center", fontsize=7,
                        color="white" if v > 0.6 else C_TEXT)
    ax.set_xticks(range(len(grid))); ax.set_xticklabels([f"{t_:g}" for t_ in grid], fontsize=8)
    ax.set_yticks(range(len(sz_keys)))
    ax.set_yticklabels([f"{f.replace('.edf', '')} @{on:.0f}s" for f, on in sz_keys], fontsize=7.5)
    ax.set_xlabel("alarm threshold")
    ax.set_title(f"(d) Per seizure: warned in how many of {n_seeds} seeds", fontsize=10, color=C_TEXT, loc="left")
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(colors=C_TEXT2, length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.ax.tick_params(labelsize=7, colors=C_TEXT2); cb.outline.set_visible(False)

    fig.suptitle(f"{patient}: threshold sweep (strict event metric, LOSO test folds; diagnostic, not for choosing "
                 f"a threshold)", fontsize=11, color=C_TEXT, x=0.01, ha="left")
    fig.savefig(path, dpi=130, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _cm_axis(ax, cm, names, title):
    rown = cm / np.maximum(cm.sum(1, keepdims=True), 1)
    ax.imshow(rown, cmap="Blues", vmin=0, vmax=1)
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, f"{cm[i, j]:,}\n{rown[i, j]:.0%}", ha="center", va="center", fontsize=8,
                    color="white" if rown[i, j] > 0.6 else C_TEXT)
    ax.set_xticks(range(len(names))); ax.set_xticklabels(names, fontsize=8)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=8)
    ax.set_xlabel("predicted", color=C_TEXT2); ax.set_ylabel("true", color=C_TEXT2)
    ax.set_title(title, fontsize=10, color=C_TEXT, loc="left")
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(colors=C_TEXT2, length=0)


def plot_confusion(path, patient, cm4, cm3, n_seeds):
    plt = _plt()
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw={"width_ratios": [4, 3]})
    _cm_axis(axs[0], cm4, CLASS_NAMES, "4 classes (count, % of true row)")
    _cm_axis(axs[1], cm3, CLASS3, "3 classes (Normal = Interictal + Postictal)")
    fig.suptitle(f"{patient}: test-window confusion of the best checkpoints (argmax), all folds, summed over "
                 f"{n_seeds} seeds", fontsize=11, color=C_TEXT, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(path, dpi=130, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def plot_false_alarms(path, patient, fa_ctx, hit_ctx, tod, feat_table, fa_thr, step):
    plt = _plt()
    fig, axs = plt.subplots(2, 2, figsize=(13, 9.5))
    fig.subplots_adjust(hspace=0.42, wspace=0.45)

    # (a) per file: recurring vs single-seed
    ax = axs[0, 0]
    by = defaultdict(lambda: [0, 0])
    for r in fa_ctx:
        by[r["file"]][0 if r["recurring"] else 1] += 1
    files = sorted(by, key=lambda f: -(by[f][0] + by[f][1]))[:15][::-1]
    if files:
        rec = np.array([by[f][0] for f in files]); one = np.array([by[f][1] for f in files])
        y = np.arange(len(files))
        ax.barh(y, rec, color=C_BLUE, height=0.7, label="same place in >= 2 seeds (systematic)",
                edgecolor="white", linewidth=1)
        ax.barh(y, one, left=rec, color=C_ORANGE, height=0.7, label="one seed only", edgecolor="white", linewidth=1)
        ax.set_yticks(y); ax.set_yticklabels([f.replace(".edf", "") for f in files], fontsize=8)
        ax.legend(fontsize=7.5, frameon=False, loc="lower right")
    else:
        ax.text(0.5, 0.5, "no false alarms", ha="center", transform=ax.transAxes, color=C_TEXT2)
    ax.set_xlabel("counted false alarms (all seeds)")
    _style(ax, f"(a) False alarms per file (thr {fa_thr:g}, top 15)")

    # (b) FA rate by time of day
    ax = axs[0, 1]
    if tod:
        lab = [r["hours"] for r in tod]
        val = [r["fa_per_h"] if np.isfinite(r["fa_per_h"]) else 0 for r in tod]
        bars = ax.bar(range(len(lab)), val, color=C_BLUE, width=0.7)
        for b_, r in zip(bars, tod):
            txt = (f"{r['false_alarms']} FA\n{r['exposure_h_all_seeds']:.0f} h" if r["exposure_h_all_seeds"] > 0
                   else "no\nrecording")
            ax.annotate(txt, (b_.get_x() + b_.get_width() / 2, b_.get_height()), textcoords="offset points",
                        xytext=(0, 3), ha="center", fontsize=7, color=C_TEXT2)
        ax.set_xticks(range(len(lab))); ax.set_xticklabels(lab, fontsize=8)
        ax.set_ylim(0, max(val + [0.1]) * 1.35)
    else:
        ax.text(0.5, 0.5, "no clock times in the summary", ha="center", transform=ax.transAxes, color=C_TEXT2)
    ax.set_xlabel("clock time of day (h)"); ax.set_ylabel("false alarms per hour")
    _style(ax, "(b) False-alarm rate by time of day")

    # (c) alarm durations: false alarms vs true warnings
    ax = axs[1, 0]
    edges = [1, 2, 3, 4, 6, 11, 21, 10 ** 9]
    labels = ["1", "2", "3", "4-5", "6-10", "11-20", ">20"]

    def hist(rs):
        n = np.array([r["n_decisions"] for r in rs])
        c = np.array([((n >= lo) & (n < hi)).sum() for lo, hi in zip(edges[:-1], edges[1:])], float)
        return c / max(len(n), 1)

    x = np.arange(len(labels)); w = 0.38
    ax.bar(x - w / 2 - 0.01, hist(fa_ctx), w, color=C_ORANGE, label=f"false alarms (n={len(fa_ctx)})")
    ax.bar(x + w / 2 + 0.01, hist(hit_ctx), w, color=C_BLUE, label=f"warnings that hit (n={len(hit_ctx)})")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8)
    ax.set_xlabel(f"alarm duration in decisions (1 decision = {step:g} s)"); ax.set_ylabel("fraction of alarms")
    ax.legend(fontsize=7.5, frameon=False)
    _style(ax, "(c) How long alarms stay ON")

    # (d) features that deviate most at false alarms vs at true warnings
    ax = axs[1, 1]
    top = [r for r in feat_table if np.isfinite(r["fa_mean_z"])][:12][::-1]
    if top:
        y = np.arange(len(top))
        ax.barh(y + 0.2, [r["fa_mean_z"] for r in top], 0.38, color=C_ORANGE, label="at false alarms")
        ax.barh(y - 0.2, [r["hit_mean_z"] if np.isfinite(r["hit_mean_z"]) else 0 for r in top], 0.38,
                color=C_BLUE, label="at warnings that hit")
        ax.set_yticks(y); ax.set_yticklabels([r["feature"] for r in top], fontsize=7)
        ax.axvline(0, color="#999999", lw=0.8)
        ax.legend(fontsize=7.5, frameon=False, loc="lower right")
    ax.set_xlabel("mean robust z vs normal EEG of the same fold")
    _style(ax, "(d) Inputs that deviate most at false alarms")

    fig.suptitle(f"{patient}: false-alarm context at threshold {fa_thr:g}", fontsize=11, color=C_TEXT, x=0.01,
                 ha="left")
    fig.savefig(path, dpi=130, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ============================================================================ README
def md_cm(cm, names):
    rown = cm / np.maximum(cm.sum(1, keepdims=True), 1)
    s = "| true \\ predicted | " + " | ".join(names) + " | total |\n|---|" + "---|" * (len(names) + 1) + "\n"
    for i, n in enumerate(names):
        s += f"| **{n}** | " + " | ".join(f"{cm[i, j]:,} ({rown[i, j]:.0%})" for j in range(len(names))) + \
             f" | {cm[i].sum():,} |\n"
    return s


def txt_cm(cm, names):
    w = max(12, max(len(n) for n in names) + 2)
    s = "true\\pred".ljust(w) + "".join(n[:w - 1].rjust(w) for n in names) + "recall".rjust(9) + "\n"
    for i, n in enumerate(names):
        rec = cm[i, i] / cm[i].sum() if cm[i].sum() else float("nan")
        s += n.ljust(w) + "".join(f"{cm[i, j]:,}".rjust(w) for j in range(len(names))) + f"{rec:9.2f}\n"
    return s


def build_readme(patient, exp_dir, meta, rows, sz_keys, sz_hits, sz_lead, grid, cms, cm4, cm3, f1_4, f1_3,
                 fa_ctx, hit_ctx, bg_ctx, tod, persist, feat_table, fa_thr, step):
    ap = meta["alarm_params"]
    L = [f"# Threshold analysis — {patient}", "",
         f"Run: `{exp_dir}` · folds {meta['n_folds']} · seeds {meta['seeds']} · smooth_k {ap['smooth_k']} · "
         f"persist_n {ap['min_on_n']} · SOP {ap['sop_sec'] / 60:g} min · SPH {ap['sph_sec'] / 60:g} min · "
         f"hysteresis {ap['hysteresis']} · cross-file zones {'on' if meta['ctx_zones'] else 'off'}", "",
         "> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it "
         "shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).",
         "", "![sweep](fig_threshold_sweep.png)", "",
         "## 1. Threshold sweep (strict event metric, mean ± SD over seeds)", "",
         "| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed |"
         " chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        b = "**" if abs(r["thr"] - 0.5) < 1e-9 else ""
        L.append(f"| {b}{r['thr']:g}{b} | {b}{r['sens_mean']:.2f} ± {r['sens_sd']:.2f}{b} | "
                 f"{r['hits_per_seed']:.1f}/{r['n_seizures']} | {r['early_per_seed']:.1f} | "
                 f"{b}{r['fa_h_mean']:.2f} ± {r['fa_h_sd']:.2f}{b} | {r['fa_total']} | {fmt(r['lead_min_mean'], 1)} | "
                 f"{r['ictal_detected_per_seed']:.1f} | {r['chance_sens']:.2f} | {r['dec_TP']:,} | {r['dec_FN']:,} | "
                 f"{r['dec_FP']:,} | {r['dec_TN']:,} | {fmt(r['dec_sens'])} | {fmt(r['dec_spec'], 3)} |")
    L += ["", "*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. "
          "*dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], "
          "negative = outside every exclusion zone), summed over seeds."]
    degenerate = [r["thr"] for r in rows if r["thr"] - ap["hysteresis"] <= 1e-9]
    if degenerate:
        L += ["", f"Note: at thr {', '.join(f'{t:g}' for t in degenerate)} the OFF level (thr − hysteresis "
              f"{ap['hysteresis']:g}) is ≤ 0, so once ON an alarm never switches off: each file gives at most one "
              f"alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows "
              f"as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept."]
    L += ["",
          "## 2. Per seizure (warned in how many seeds; mean lead in minutes)", "",
          "| seizure | " + " | ".join(f"{t:g}" for t in grid) + " |", "|---|" + "---|" * len(grid)]
    for k in sz_keys:
        cells = []
        for t in grid:
            h = sz_hits[k].get(t, [])
            ld = sz_lead[k].get(t, [])
            cells.append(f"{sum(h)}/{len(h)}" + (f" ({np.mean(ld):.0f}′)" if ld else ""))
        L.append(f"| {k[0].replace('.edf', '')} @ {k[1]:.0f} s | " + " | ".join(cells) + " |")

    L += ["", "## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)", "",
          "![confusion](fig_confusion.png)", "", f"**4 classes, summed over {len(cms)} seeds**", "", md_cm(cm4, CLASS_NAMES),
          "**3 classes (Normal = Interictal + Postictal), summed over seeds**", "", md_cm(cm3, CLASS3),
          "Macro-F1 per seed — 4-class: " + ", ".join(f"{s}: {v:.3f}" for s, v in f1_4.items()) +
          " · 3-class: " + ", ".join(f"{s}: {v:.3f}" for s, v in f1_3.items()), ""]
    for s, c in cms.items():
        L += [f"<details><summary>seed {s} (4 classes)</summary>", "", md_cm(c, CLASS_NAMES), "</details>", ""]
    r5 = min(rows, key=lambda r: abs(r["thr"] - fa_thr))
    L += [f"**Decision-level alarm confusion at thr {r5['thr']:g} (summed over seeds)**", "",
          "| | alarm ON | alarm OFF |", "|---|---|---|",
          f"| warning-worthy (pre-onset window + seizure) | TP {r5['dec_TP']:,} | FN {r5['dec_FN']:,} |",
          f"| normal (outside every exclusion zone) | FP {r5['dec_FP']:,} | TN {r5['dec_TN']:,} |", ""]

    # ---- false alarms
    n_fa, n_s = len(fa_ctx), len(meta["seeds"])
    L += [f"## 4. False-alarm context at threshold {fa_thr:g}", "", "![false alarms](fig_false_alarms.png)", ""]
    if not fa_ctx:
        L += ["No counted false alarms at this threshold.", ""]
    else:
        def share(pred):
            k = sum(1 for r in fa_ctx if pred(r))
            return f"{k} ({k / n_fa:.0%})"
        dur_fa = np.array([r["n_decisions"] for r in fa_ctx])
        dur_hit = np.array([r["n_decisions"] for r in hit_ctx]) if hit_ctx else np.array([])
        def bshare(pred):
            if not bg_ctx:
                return "n/a"
            return f"{sum(1 for r in bg_ctx if pred(r)) / len(bg_ctx):.0%}"
        L += [f"{n_fa} counted false alarms over {n_s} seeds ({n_fa / n_s:.1f} per seed).", "",
              "| aspect | count (share) |", "|---|---|",
              f"| systematic: same place (±2 min) in ≥ 2 seeds | {share(lambda r: r['recurring'])} |",
              f"| driven by P(Ictal) > P(Preictal) ('ictal-like') | {share(lambda r: r['driver'] == 'ictal-like')} |",
              f"| short: ≤ 2 decisions (≤ {2 * step:g} s) | {share(lambda r: r['n_decisions'] <= 2)} |",
              f"| still ON at the end of the file | {share(lambda r: r['ends_at_file_end'])} |"]
        for cat, k in Counter(r["category"] for r in fa_ctx).most_common():
            L.append(f"| category: {cat} | {k} ({k / n_fa:.0%}) |")
        L += ["", f"**Input features around the alarm onset** — compare each share with the same rule applied to "
              f"{len(bg_ctx):,} random moments of normal EEG (*background*); only a share well above background "
              f"means something. Hits = alarms that were correct warnings.", "",
              "| features | false alarms | hits | background |", "|---|---|---|---|"]
        n_h = max(len(hit_ctx), 1)
        for dt in ["transient (differs from the rest of its own file)",
                   "file-level state (the whole file differs from the fold)", "no input beyond normal variation"]:
            k = sum(r["deviation_type"] == dt for r in fa_ctx)
            kh = sum(r["deviation_type"] == dt for r in hit_ctx)
            L.append(f"| {dt} | {k} ({k / n_fa:.0%}) | {kh / n_h:.0%} | {bshare(lambda r, d=dt: r['deviation_type'] == d)} |")
        fams = sorted({fl for r in fa_ctx + hit_ctx for fl in r["flags"].split(",") if fl != "-"})
        for fl in fams:
            k = sum(fl in r["flags"].split(",") for r in fa_ctx)
            kh = sum(fl in r["flags"].split(",") for r in hit_ctx)
            L.append(f"| flag: {fl} (an input of that kind rises, \\|z\\| ≥ {Z_FLAG:g}) | {k} ({k / n_fa:.0%}) | "
                     f"{kh / n_h:.0%} | {bshare(lambda r, f_=fl: f_ in r['flags'].split(','))} |")
        L += ["", f"*Deviating* input = robust z ≥ {Z_FLAG:g} (median/IQR of normal decisions; log scale for "
              f"strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the "
              f"alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own "
              f"file's normal EEG; *file-level state* = deviates only from the fold's."]
        L += ["", f"Alarm duration (decisions of {step:g} s): false alarms median {np.median(dur_fa):.0f} "
              f"(IQR {np.percentile(dur_fa, 25):.0f}–{np.percentile(dur_fa, 75):.0f})"
              + (f"; warnings that hit median {np.median(dur_hit):.0f} (IQR {np.percentile(dur_hit, 25):.0f}–"
                 f"{np.percentile(dur_hit, 75):.0f})." if len(dur_hit) else "; no hits to compare."), ""]
        L += ["**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**", "",
              "| persist_n | strict sens | FA/h |", "|---|---|---|"]
        L += [f"| {p['persist_n']} | {p['sens_mean']:.2f} | {p['fa_h_mean']:.2f} |" for p in persist]
        if tod:
            L += ["", "**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)", "",
                  "| hours | false alarms | exposure (h, all seeds) | FA/h |", "|---|---|---|---|"]
            L += [f"| {r['hours']} | {r['false_alarms']} | {r['exposure_h_all_seeds']:.1f} | {fmt(r['fa_per_h'])} |"
                  for r in tod]
        byf = Counter(r["file"] for r in fa_ctx)
        L += ["", "**Files with most false alarms**: " + ", ".join(f"{f.replace('.edf', '')} {k}" for f, k in
                                                                   byf.most_common(8)), "",
              "**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; "
              "compare with true warnings)", "",
              "| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |",
              "|---|---|---|---|---|---|"]
        for r in feat_table[:12]:
            L.append(f"| {r['feature']} | {fmt(r['fa_mean_z'])} | {fmt(r['fa_frac_deviating'])} | "
                     f"{fmt(r['hit_mean_z'])} | {fmt(r['hit_frac_deviating'])} | {fmt(r['background_frac_deviating'], 3)} |")
        L += ["", "**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**", ""]
        L += hints(fa_ctx, hit_ctx, bg_ctx, tod, persist, step)
        L += ["", "**False-alarm episodes (most systematic first, max 40)**", "",
              "| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        seen, shown = set(), 0
        for r in sorted(fa_ctx, key=lambda r: (-r["n_seeds_same_place"], r["file"], r["t_min"])):
            key = (r["file"], round(r["t_min"] / 2))
            if key in seen:
                continue
            seen.add(key); shown += 1
            L.append(f"| {r['n_seeds_same_place']}/{n_s} | {r['file'].replace('.edf', '')} | {r['t_min']:.1f} | "
                     f"{r['dur_min']:.2f} | {r['peak_alert']:.2f} | {r['driver']} | {r['category'].split(' (')[0]} | "
                     f"{fmt(r['h_to_next_seizure'], 1)} | {fmt(r['clock_hour'], 1)} | {r['deviation_type'].split(' (')[0]} | "
                     f"{r['flags']} | {r['top_features']} |")
            if shown >= 40:
                break
    L += ["", "Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), "
          "`false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`."]
    return "\n".join(L) + "\n"


def hints(fa_ctx, hit_ctx, bg_ctx, tod, persist, step):
    out, n = [], len(fa_ctx)
    short = sum(r["n_decisions"] <= 2 for r in fa_ctx) / n
    hit_med = np.median([r["n_decisions"] for r in hit_ctx]) if hit_ctx else None
    if short >= 0.5 and (hit_med is None or hit_med > 3):
        out.append(f"- {short:.0%} of false alarms last ≤ 2 decisions while warnings that hit last longer "
                   f"(median {fmt(hit_med, 0)}) → a persistence rule (`--persist_n`) could remove many of them; "
                   f"choose N on validation, then report it as a pre-declared change.")
    ict = sum(r["driver"] == "ictal-like" for r in fa_ctx) / n
    if ict >= 0.5:
        out.append(f"- {ict:.0%} are driven by P(Ictal): the model thinks it sees a seizure. Look at the raw EEG at "
                   f"the listed times for artefacts (movement, chewing/EMG, electrode pops) — see the amplitude / "
                   f"fast flags.")
    rec = sum(r["recurring"] for r in fa_ctx) / n
    if rec >= 0.5:
        out.append(f"- {rec:.0%} recur at the same place across seeds → caused by the data at those times, not by "
                   f"training noise; inspect those files first (table below).")
    fam = Counter(fl for r in fa_ctx for fl in r["flags"].split(",") if fl != "-")
    for fl, k in fam.most_common():
        b = (sum(fl in r["flags"].split(",") for r in bg_ctx) / len(bg_ctx)) if bg_ctx else 0.0
        if k / n >= 0.2 and k / n >= 3 * max(b, 0.01):
            out.append(f"- Flag **{fl}** at {k / n:.0%} of false alarms vs {b:.0%} of random normal moments. "
                       f"Amplitude → artefact or high-voltage activity; fast/EMG-like → muscle; slowing → "
                       f"drowsiness/sleep; spiky → transients; complexity → irregular signal. Check the raw EEG.")
    state = sum(r["deviation_type"].startswith("file-level") for r in fa_ctx) / n
    b_state = (sum(r["deviation_type"].startswith("file-level") for r in bg_ctx) / len(bg_ctx)) if bg_ctx else 0.0
    if state >= 0.3 and state >= 2 * b_state:
        out.append(f"- {state:.0%} occur in files whose overall EEG differs from the rest of the fold (file-level "
                   f"state, e.g. sleep vs wake) rather than at a transient event (background: {b_state:.0%}).")
    pre = sum(r["category"].startswith("pre-onset") for r in fa_ctx) / n
    if pre >= 0.15:
        out.append(f"- {pre:.0%} fall 20–60 min before a seizure: possibly real but too-early warnings. The "
                   f"pre-declared SOP-30 re-score (secondary) would show how many become hits.")
    post = sum(r["category"].startswith("post-seizure") for r in fa_ctx) / n
    if post >= 0.15:
        out.append(f"- {post:.0%} fall 10–60 min after a seizure: postictal changes may outlast the 10-min "
                   f"postictal label/exclusion.")
    if tod:
        rates = [(r["hours"], r["fa_per_h"]) for r in tod if np.isfinite(r["fa_per_h"]) and r["exposure_h_all_seeds"] >= 3]
        if len(rates) >= 2:
            hi = max(rates, key=lambda x: x[1]); lo = min(rates, key=lambda x: x[1])
            if lo[1] > 0 and hi[1] / lo[1] >= 2 or (lo[1] == 0 and hi[1] > 0):
                out.append(f"- False-alarm rate depends on time of day (highest {hi[0]} h: {hi[1]:.2f}/h, lowest "
                           f"{lo[0]} h: {lo[1]:.2f}/h) → consistent with a sleep/wake effect (hypothesis).")
    if len(persist) >= 3 and persist[0]["fa_h_mean"] > 0:
        p3 = persist[2]
        out.append(f"- Test-set diagnostic: persist_n 3 would give sens {p3['sens_mean']:.2f} @ {p3['fa_h_mean']:.2f} "
                   f"FA/h vs {persist[0]['sens_mean']:.2f} @ {persist[0]['fa_h_mean']:.2f} now.")
    return out or ["- No dominant pattern: false alarms are mixed in timing, duration and features."]


def write_readme_txt_section(exp_dir, tag, cms, cm4, cm3, f1_4, f1_3, rows, out_dir):
    path = os.path.join(exp_dir, f"README{tag}.txt")
    old = open(path, encoding="utf-8", errors="replace").read() if os.path.isfile(path) else ""
    if README_BEGIN in old and README_END in old:
        a, b = old.index(README_BEGIN), old.index(README_END) + len(README_END)
        old = (old[:a] + old[b:]).rstrip() + "\n"
    s = [README_BEGIN,
         "Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.",
         f"Sum over {len(cms)} seeds (4 classes):", txt_cm(cm4, CLASS_NAMES),
         "Sum over seeds (3 classes, Normal = Interictal + Postictal):", txt_cm(cm3, CLASS3)]
    for sd_, c in cms.items():
        s += [f"seed {sd_} (4 classes)  macro-F1 4-class {f1_4[sd_]:.3f}  3-class {f1_3[sd_]:.3f}", txt_cm(c, CLASS_NAMES)]
    s.append("Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], "
             "negative = outside every exclusion zone):")
    s.append("  thr     TP      FN        FP         TN   sens   spec")
    for r in rows:
        s.append(f"  {r['thr']:<4g} {r['dec_TP']:6d} {r['dec_FN']:7d} {r['dec_FP']:9d} {r['dec_TN']:10d}  "
                 f"{fmt(r['dec_sens'])}  {fmt(r['dec_spec'], 3)}")
    s.append(f"Full threshold analysis: {out_dir}/README.md")
    s.append(README_END)
    open(path, "w", encoding="utf-8").write(old + ("\n" if old else "") + "\n".join(s) + "\n")


# ============================================================================ cross-patient collection
def collect(exp_dirs, out_dir):
    plt = _plt()
    os.makedirs(out_dir, exist_ok=True)
    runs = []
    for d in exp_dirs:
        cands = sorted(glob.glob(os.path.join(d, "threshold_analysis*", "summary.json")))
        if not cands:
            print(f"  [warn] {d}: no threshold_analysis*/summary.json (run the analysis first) -- skipped")
            continue
        runs.append(json.load(open(cands[0])))
    if not runs:
        raise SystemExit("nothing to collect")
    grid = sorted({r["thr"] for run in runs for r in run["sweep"]})
    rows = []
    for run in runs:
        for r in run["sweep"]:
            rows.append({"patient": run["patient"], "exp_dir": run["exp_dir"], **{k: r[k] for k in (
                "thr", "n_seizures", "sens_mean", "sens_sd", "fa_h_mean", "fa_h_sd", "lead_min_mean", "chance_sens")}})
    with open(os.path.join(out_dir, "all_patients_sweep.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    colors = plt.get_cmap("tab10").colors
    # legend label: patient + how many seizures / seizure files (= LOSO folds) it was trained and tested on
    labels = [f"{run['patient']}: {run['sweep'][0]['n_seizures']} seizures in {run['n_folds']} files" for run in runs]
    for k, (key, lab) in enumerate([("sens_mean", "strict sensitivity"), ("fa_h_mean", "false alarms per hour")]):
        ax = axs[k]
        M = np.array([[next((r[key] for r in run["sweep"] if r["thr"] == t), np.nan) for t in grid] for run in runs])
        for i, row in enumerate(M):
            ax.plot(grid, row, "-o", color=colors[i % len(colors)], lw=1.6, ms=4, label=labels[i])
        if len(runs) > 1:
            ax.plot(grid, np.nanmedian(M, 0), "--", color=C_TEXT, lw=1.4, label=f"median of {len(runs)} patients")
        ax.axvline(0.5, color=C_TEXT2, lw=0.8)
        ax.set_xlabel("alarm threshold"); ax.set_ylabel(lab); ax.set_xticks(grid)
        _style(ax, lab)
        ax.legend(fontsize=7.5, frameon=False)
    fig.suptitle("Threshold sweep across patients (diagnostic)", fontsize=11, color=C_TEXT, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "fig_all_patients_sweep.png"), dpi=130, facecolor="white")
    plt.close(fig)

    L = ["# Threshold sweep across patients", "", "![all](fig_all_patients_sweep.png)", "",
         "Strict sensitivity @ FA/h (mean over seeds) per patient and threshold. **0.5 = primary.**", "",
         "| patient | seizures | seizure files | " + " | ".join(f"{t:g}" for t in grid) + " |", "|---|---|---|" + "---|" * len(grid)]
    for run in runs:
        cell = {r["thr"]: f"{r['sens_mean']:.2f} @ {r['fa_h_mean']:.2f}" for r in run["sweep"]}
        L.append(f"| {run['patient']} | {run['sweep'][0]['n_seizures']} | {run['n_folds']} | " + " | ".join(cell.get(t, "") for t in grid) + " |")
    open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"collected {len(runs)} runs -> {out_dir}")


# ============================================================================ CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exp_dir", help="a finished run_loso.py experiment folder (results/exp_NNN_loso_<patient>)")
    ap.add_argument("--summary", default=None, help="<patient>-summary.txt (default: from folds.json / fold config)")
    ap.add_argument("--pred_dir", default=None, help="read predictions from this experiment folder instead")
    ap.add_argument("--seeds", type=int, nargs="+", default=None, help="default: every seed folder found")
    ap.add_argument("--thr_grid", type=float, nargs="+", default=DEFAULT_GRID,
                    help="thresholds to sweep (default 0.1 ... 0.9; 0 and 1 are degenerate: always / never ON)")
    ap.add_argument("--fa_thr", type=float, default=0.5, help="threshold for the false-alarm context analysis")
    ap.add_argument("--smooth_k", type=int, default=None, help="default: the run's own value (folds.json)")
    ap.add_argument("--persist_n", type=int, default=None)
    ap.add_argument("--sop_min", type=float, default=None)
    ap.add_argument("--sph_min", type=float, default=None)
    ap.add_argument("--no_ctx_zones", action="store_true")
    ap.add_argument("--out_dir", default=None, help="default: <exp_dir>/threshold_analysis")
    ap.add_argument("--no_plots", action="store_true")
    ap.add_argument("--collect", nargs="+", default=None, help="experiment folders to combine (cross-patient)")
    a = ap.parse_args()
    if a.collect:
        collect(a.collect, a.out_dir or os.path.join("results", "threshold_summary"))
        return
    if not a.exp_dir:
        raise SystemExit("give --exp_dir (or --collect)")
    run_analysis(a.exp_dir, summary=a.summary, pred_dir=a.pred_dir, seeds=a.seeds, thr_grid=a.thr_grid,
                 fa_thr=a.fa_thr, smooth_k=a.smooth_k, persist_n=a.persist_n, sop_min=a.sop_min,
                 sph_min=a.sph_min, ctx_zones=False if a.no_ctx_zones else None, out_dir=a.out_dir,
                 make_plots=not a.no_plots)


if __name__ == "__main__":
    main()
