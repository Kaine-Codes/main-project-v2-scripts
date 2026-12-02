"""
evaluate_events.py  (v2)
========================
Event-level evaluation of saved per-sequence predictions (predictions_*.npz written
by the patched eeg_tcn.py). What a seizure-warning device is judged on:
per-seizure sensitivity, false alarms per hour, lead time.

ALARM RULES (fixed BEFORE looking at results -- change them only deliberately and log it)
------------------------------------------------------------------------------------
1. Collapse 4 classes -> 3: Normal = Interictal + Postictal, Preictal, Ictal.
   alert score a_t = P(Preictal) + P(Ictal).
2. Causal smoothing: mean of the last `smooth_k` decisions (default 3).
3. Hysteresis state machine: ON when smoothed score >= thr_on, OFF when < thr_on - hysteresis.
4. An ALARM is a rising edge (OFF -> ON). If the state is already ON at the first decision of a
   file (start-up) that is NOT an alarm (strict: no free hits).
5. Decision time of a sequence = END time of its last window.
6. HIT (strict): >= 1 alarm edge in [onset - sop, onset - sph) (default sop = 20 min, sph = 0).
   Lead time = onset - first such edge.
7. EARLY-ALARM-PERSISTING (new, reported separately): no edge inside the window, but the alert state
   is ON at some decision inside the window because an alarm started BEFORE the window (or at
   start-up) and never switched off. Strict rule = not a hit. It is NOT silently a "model failure":
   it is reported as its own outcome, and `sens_lenient` = (hits + early_persisting) / seizures.
   The early edge itself is still a false alarm under rule 8 (and flagged `persists_into_window`).
8. FALSE ALARM: an alarm edge outside every exclusion zone [onset - sop, offset + post_excl]
   (post_excl = 10 min). False alarms closer than `refractory_sec` (10 min) to the previous
   false-alarm edge are one episode (not counted again).
9. FA/h denominator = time of decisions outside all exclusion zones.
10. Ictal detection (secondary): state ON at any decision in [onset, offset].
11. OPTIONAL persistence (min_on_n, default 1 = off): the state only turns ON after the smoothed score has been
    >= thr_on for min_on_n consecutive decisions (causal; the alarm time is the confirmation time).
12. OPTIONAL context zones: seizures of NEIGHBOURING files (found through the summary's file clock times)
    whose pre/post zones reach into this file are excluded exactly like own seizures (alarm edges there are
    kind "ctx_zone": neither false alarm nor hit; their time is removed from the FA/h denominator).

Every alarm edge is logged with: file, time, kind (hit_window | pre_onset_sph | during_seizure |
postictal_excluded | false_alarm), whether it counted as a false alarm, whether it persisted into a
seizure's pre-onset window, and its signed distance to the nearest seizure onset/offset.

THRESHOLD SELECTION (select_threshold): done on VALIDATION predictions only, then frozen:
  candidates = thresholds whose validation FA/h <= fa_target;
  among them take the highest validation (strict) sensitivity; if several tie take the MIDDLE one;
  if no threshold meets fa_target take the one with the lowest FA/h (ties: highest sensitivity, middle).

Prior correction (optional, post-hoc): p_adj ~ p * pi_true / pi_train (== logit adjustment).
Files are evaluated independently (no state carried across EDF files).

Usage:
  python evaluate_events.py --pred results/exp_017/predictions_test.npz \
      --part_npz 4s_windows_v2/chb08_test.npz --config 4s_windows_v2/chb08_config.json --part test \
      --summary "CHB DATASET/chb08/chb08-summary.txt" --plots analysis_out
  # choose the threshold on validation predictions first:
  ... --val_pred results/exp_017/predictions_val.npz --val_part_npz 4s_windows_v2/chb08_val.npz --fa_target 0.5
"""
import argparse
import json
import os
from dataclasses import dataclass, asdict, replace

import numpy as np

CLASS_NAMES = ["Interictal", "Preictal", "Ictal", "Postictal"]
THR_GRID = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]   # 0.1/0.2 matter when training is not balanced


@dataclass
class EventParams:
    thr_on: float = 0.5
    hysteresis: float = 0.1
    smooth_k: int = 3
    refractory_sec: float = 600.0
    sop_sec: float = 1200.0
    sph_sec: float = 0.0
    post_excl_sec: float = 600.0
    min_on_n: int = 1                       # persistence, in decisions (1 = off)


# ----------------------------------------------------------------------------- core
def prior_correct(probs, pi_train, pi_true):
    w = (np.asarray(pi_true, float) + 1e-12) / (np.asarray(pi_train, float) + 1e-12)
    adj = probs * w[None, :]
    return adj / adj.sum(axis=1, keepdims=True)


def decision_times(n, seq_len, stride, hop_sec, win_sec):
    """End time (s from file start) of the last window of each sequence of a file."""
    last_win = (seq_len - 1) + np.arange(n) * stride
    return last_win * hop_sec + win_sec


def alert_signal(probs, k):
    a = probs[:, 1] + probs[:, 2]
    if k <= 1:
        return a
    c = np.concatenate([[0.0], np.cumsum(a)])
    out = np.empty_like(a)
    for i in range(len(a)):
        lo = max(0, i - k + 1)
        out[i] = (c[i + 1] - c[lo]) / (i + 1 - lo)
    return out


def alarm_state(s, thr_on, hysteresis, min_on_n=1):
    thr_off = thr_on - hysteresis
    st = np.zeros(len(s), dtype=bool)
    on, cnt = False, 0
    for i, v in enumerate(s):
        if not on:
            cnt = cnt + 1 if v >= thr_on else 0
            if cnt >= max(1, min_on_n):
                on = True
        elif v < thr_off:
            on, cnt = False, 0
        st[i] = on
    return st


def _on_runs(st):
    """[(start_idx, end_idx_exclusive)] of contiguous ON stretches."""
    runs, i, n = [], 0, len(st)
    while i < n:
        if st[i]:
            j = i
            while j < n and st[j]:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    return runs


def _nearest_seizure(e, seizures):
    best = None
    for on, off in seizures:
        d = 0.0 if on <= e <= off else (on - e if e < on else e - off)
        if best is None or d < best[0]:
            best = (d, on, off)
    return best


def evaluate_file(t, probs, seizures, p: EventParams, step_sec, fname=None, ctx_seizures=()):
    n = len(t)
    s = alert_signal(probs, p.smooth_k)
    st = alarm_state(s, p.thr_on, p.hysteresis, p.min_on_n)
    runs = _on_runs(st)
    startup = [r for r in runs if r[0] == 0]
    edge_runs = [r for r in runs if r[0] > 0]            # rule 4: a run starting at index 0 is not an alarm

    def run_end_t(r):
        return float(t[r[1]]) if r[1] < n else float(t[-1])

    # ---- per-seizure outcomes
    sz_out = []
    for onset, offset in seizures:
        lo, hi = onset - p.sop_sec, onset - p.sph_sec
        hit_edges = [float(t[i]) for i, _ in edge_runs if lo <= t[i] < hi]
        in_win = (t >= lo) & (t < hi)
        active = np.where(st & in_win)[0]
        hit = bool(hit_edges)
        early = (not hit) and len(active) > 0
        run_start = None
        if early:                                         # which ON-run is covering the window?
            for a, b in runs:
                if a <= active[0] < b:
                    run_start = float(t[a])
                    break
        ictal_on = np.where(st & (t >= onset) & (t <= offset))[0]
        sz_out.append({
            "onset": onset, "offset": offset,
            "outcome": "hit" if hit else ("early_alarm_persisting" if early else "miss"),
            "hit": hit,
            "lead_s": float(onset - hit_edges[0]) if hit else None,
            "early_persisting": early,
            "early_alarm_start_s": run_start,
            "lead_lenient_s": float(onset - t[active[0]]) if len(active) else None,
            "ictal_detected": bool(len(ictal_on)),
            "ictal_latency_s": float(max(0.0, t[ictal_on[0]] - onset)) if len(ictal_on) else None,
        })

    # ---- every alarm edge, classified
    ctx_seizures = list(ctx_seizures)
    alarms = []
    zones = [(on - p.sop_sec, off + p.post_excl_sec) for on, off in list(seizures) + ctx_seizures]
    last_fa = -1e18
    n_fa = n_fa_early = 0
    for a, b in edge_runs:
        e, end = float(t[a]), run_end_t((a, b))
        kind = "false_alarm"
        for on, off in seizures:
            if on - p.sop_sec <= e < on - p.sph_sec:
                kind = "hit_window"; break
            if on - p.sph_sec <= e < on:
                kind = "pre_onset_sph"; break
            if on <= e <= off:
                kind = "during_seizure"; break
            if off < e <= off + p.post_excl_sec:
                kind = "postictal_excluded"; break
        if kind == "false_alarm" and any(on - p.sop_sec <= e <= off + p.post_excl_sec
                                         for on, off in ctx_seizures):
            kind = "ctx_zone"
        persists = any(e < on - p.sop_sec <= end for on, _ in seizures)
        rec = {"file": fname, "t_s": e, "run_end_s": end, "kind": kind,
               "counted_fa": False, "persists_into_window": bool(persists),
               "rel_onset_s": None, "rel_offset_s": None}
        if seizures:
            _, on, off = _nearest_seizure(e, seizures)
            rec["rel_onset_s"], rec["rel_offset_s"] = e - on, e - off
        if kind == "false_alarm":
            if e - last_fa >= p.refractory_sec:
                rec["counted_fa"] = True
                n_fa += 1
                n_fa_early += int(persists)
            last_fa = e
        alarms.append(rec)

    eligible = np.array([not any(lo <= ti <= hi for lo, hi in zones) for ti in t])
    return {"seizures": sz_out, "alarms": alarms, "n_fa": n_fa, "n_fa_early_persisting": n_fa_early,
            "exposure_h": float(eligible.sum() * step_sec / 3600.0), "n_alarm_edges": len(edge_runs),
            "startup_on": bool(startup)}


def evaluate_partition(probs, groups, files, seizure_map, seq_len, stride, hop_sec, win_sec,
                       p: EventParams, ctx_map=None):
    res = {"seizures": [], "alarms": [], "n_fa": 0, "n_fa_early_persisting": 0,
           "exposure_h": 0.0, "n_alarm_edges": 0}
    for gi, fname in enumerate(files):
        m = groups == gi
        if not m.any():
            continue
        t = decision_times(int(m.sum()), seq_len, stride, hop_sec, win_sec)
        r = evaluate_file(t, probs[m], seizure_map.get(fname, []), p, stride * hop_sec, fname,
                          (ctx_map or {}).get(fname, []))
        for z in r["seizures"]:
            z["file"] = fname
        res["seizures"] += r["seizures"]
        res["alarms"] += r["alarms"]
        for k in ("n_fa", "n_fa_early_persisting", "exposure_h", "n_alarm_edges"):
            res[k] += r[k]
    return res


def summarize(res):
    n = len(res["seizures"])
    hits = sum(z["hit"] for z in res["seizures"])
    early = sum(z["early_persisting"] for z in res["seizures"])
    leads = [z["lead_s"] for z in res["seizures"] if z["hit"]]
    nan = float("nan")
    return {
        "n_seizures": n, "hits": hits, "early_persisting": early,
        "sensitivity": hits / n if n else nan,
        "sens_lenient": (hits + early) / n if n else nan,
        "false_alarms": res["n_fa"], "fa_early_persisting": res["n_fa_early_persisting"],
        "exposure_h": round(res["exposure_h"], 3),
        "fa_per_h": res["n_fa"] / res["exposure_h"] if res["exposure_h"] > 0 else nan,
        "mean_lead_min": float(np.mean(leads)) / 60 if leads else None,
        "n_leads": len(leads), "leads_s": leads,
        "ictal_detected": sum(z["ictal_detected"] for z in res["seizures"]),
    }


def select_threshold(probs, groups, files, seizure_map, seq_len, stride, hop_sec, win_sec,
                     smooth_k=3, fa_target=0.5, grid=THR_GRID, base=None, ctx_map=None):
    """Pick the operating threshold from VALIDATION predictions only (rule in the module docstring)."""
    table = []
    base = base or EventParams(smooth_k=smooth_k)
    for thr in grid:
        res = evaluate_partition(probs, groups, files, seizure_map, seq_len, stride, hop_sec, win_sec,
                                 replace(base, thr_on=thr), ctx_map)
        s = summarize(res)
        table.append({"thr": thr, "sens": s["sensitivity"], "fa_h": s["fa_per_h"], "hits": s["hits"],
                      "n": s["n_seizures"], "fa": s["false_alarms"]})
    ok = [r for r in table if r["fa_h"] <= fa_target]

    def middle(rs):
        rs = sorted(rs, key=lambda r: r["thr"])
        return rs[(len(rs) - 1) // 2]

    if ok:
        best = max(r["sens"] for r in ok)
        pick = middle([r for r in ok if r["sens"] == best])
        why = f"FA/h<={fa_target}, best val sensitivity {best:.2f}"
    else:
        low = min(r["fa_h"] for r in table)
        c = [r for r in table if r["fa_h"] == low]
        best = max(r["sens"] for r in c)
        pick = middle([r for r in c if r["sens"] == best])
        why = f"no threshold meets FA/h<={fa_target}; took the lowest val FA/h"
    return pick["thr"], {"reason": why, "table": table}


# ----------------------------------------------------------------------------- diagnostics
FP_BINS = ["no seizure in file", ">20 min before onset", "0-20 min before onset", "during seizure",
           "0-10 min after offset", "10-20 min after offset", "20-30 min after offset",
           "30-60 min after offset", ">60 min after offset"]


def phase_bin(tt, szs, sop_sec=1200.0):
    if not szs:
        return "no seizure in file"
    _, on, off = _nearest_seizure(tt, szs)
    if on <= tt <= off:
        return "during seizure"
    if tt < on:
        return "0-20 min before onset" if on - tt <= sop_sec else ">20 min before onset"
    m = (tt - off) / 60.0
    for hi, lab in [(10, "0-10 min after offset"), (20, "10-20 min after offset"),
                    (30, "20-30 min after offset"), (60, "30-60 min after offset")]:
        if m < hi:
            return lab
    return ">60 min after offset"


def postictal_fp_table(y_true, probs, groups, files, seizure_map, seq_len, stride, hop_sec, win_sec):
    """False Postictal predictions (pred=3, label!=3), split by phase relative to the nearest
    seizure: before onset / DURING the seizure / after offset (binned). A pile-up at 10-20 min after
    offset = the label's 10-min postictal cutoff is shorter than the real postictal slowing."""
    pred = probs.argmax(1)
    counts = {k: 0 for k in FP_BINS}
    for gi, fname in enumerate(files):
        m = np.where(groups == gi)[0]
        if len(m) == 0:
            continue
        t = decision_times(len(m), seq_len, stride, hop_sec, win_sec)
        szs = seizure_map.get(fname, [])
        for j, idx in enumerate(m):
            if pred[idx] == 3 and y_true[idx] != 3:
                counts[phase_bin(t[j], szs)] += 1
    return counts


def plot_file(path, fname, t, probs, seizures, p, thr, alarms=()):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    s = alert_signal(probs, p.smooth_k)
    fig, ax = plt.subplots(figsize=(14, 4))
    for c in range(4):
        ax.plot(t / 60, probs[:, c], lw=0.7, alpha=0.55, label=CLASS_NAMES[c])
    ax.plot(t / 60, s, "k", lw=1.5, label="alert = P(pre)+P(ictal), smoothed")
    ax.axhline(thr, ls="--", color="gray", lw=0.8)
    for on, off in seizures:
        ax.axvspan((on - p.sop_sec) / 60, on / 60, color="orange", alpha=0.15)
        ax.axvspan(on / 60, off / 60, color="red", alpha=0.3)
        ax.axvspan(off / 60, (off + p.post_excl_sec) / 60, color="blue", alpha=0.08)
    col = {"hit_window": "green", "false_alarm": "red", "during_seizure": "darkred",
           "postictal_excluded": "navy", "pre_onset_sph": "green", "ctx_zone": "gray"}
    for a in alarms:
        ax.axvline(a["t_s"] / 60, color=col.get(a["kind"], "gray"), lw=2.2,
                   ls="-" if a["counted_fa"] or a["kind"] != "false_alarm" else ":")
    ax.set_xlabel("minutes from file start")
    ax.set_ylabel("probability")
    ax.set_title(f"{fname}   (alarm edges: green=hit, red=false alarm, dotted=suppressed by refractory)")
    ax.legend(fontsize=7, ncol=5, loc="upper left")
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


# ----------------------------------------------------------------------------- CLI helpers
def load_seizure_map(files, summary_path):
    from preprocess_chbmit import parse_seizure_summary
    out = {}
    for f in files:
        try:
            out[f] = parse_seizure_summary(summary_path, f)
        except ValueError:
            out[f] = []
    return out


def load_ctx_map(files, summary_path, horizon_sec=2400.0):
    """{file: [(onset, offset), ...]} seizures of NEIGHBOURING files on this file's clock (needs the
    'File Start/End Time' lines of the CHB-MIT summary). Empty dict (with a warning) if unavailable."""
    try:
        from preprocess_chbmit import neighbor_seizures
    except ImportError:
        print("[warn] preprocess_chbmit.neighbor_seizures not available -> no cross-file exclusion zones")
        return {}
    return {f: neighbor_seizures(summary_path, f, horizon_sec) for f in files}


def seq_params(cfg):
    hop = cfg["window_sec"] * (1 - cfg["overlap"])
    return cfg["seq_len"], cfg["seq_stride"], hop, cfg["window_sec"]


def print_summary(title, s):
    lead = f"{s['mean_lead_min']:.1f} min (n={s['n_leads']})" if s["mean_lead_min"] is not None else "n/a (n=0)"
    print(f"  {title:<26s} hit {s['hits']}/{s['n_seizures']} (+{s['early_persisting']} early-persisting)  "
          f"FA {s['false_alarms']} ({s['fa_early_persisting']} early-persisting) in {s['exposure_h']:.2f} h "
          f"= {s['fa_per_h']:.2f}/h  lead {lead}  ictal {s['ictal_detected']}/{s['n_seizures']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--part_npz", required=True, help="the partition .npz (for 'groups')")
    ap.add_argument("--config", required=True, help="{patient}_config.json / fold_config.json")
    ap.add_argument("--part", required=True, choices=["train", "val", "test"])
    ap.add_argument("--summary", default=None)
    ap.add_argument("--prior_correct", action="store_true")
    ap.add_argument("--thr", type=float, default=0.5)
    ap.add_argument("--smooth_k", type=int, default=3)
    ap.add_argument("--persist_n", type=int, default=1, help="min consecutive decisions above thr (1 = off)")
    ap.add_argument("--sop_min", type=float, default=20.0, help="pre-onset window in which an alarm is a hit")
    ap.add_argument("--sph_min", type=float, default=0.0, help="minimum useful lead (alarms later than this "
                                                              "before onset are not hits)")
    ap.add_argument("--no_ctx_zones", action="store_true")
    ap.add_argument("--val_pred", default=None, help="validation predictions: choose the threshold on them")
    ap.add_argument("--val_part_npz", default=None)
    ap.add_argument("--fa_target", type=float, default=0.5, help="val FA/h allowed when selecting thr")
    ap.add_argument("--plots", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    for pth in (a.pred, a.part_npz, a.config):
        if not os.path.isfile(pth):
            raise SystemExit(f"Missing file: {pth}")
    cfg = json.load(open(a.config))
    files = cfg[f"{a.part}_files"]
    seq_len, stride, hop, win = seq_params(cfg)
    pr = np.load(a.pred)
    probs, y_true = pr["probs"], pr["y_true"]
    groups = np.load(a.part_npz)["groups"]
    assert len(groups) == len(probs), f"{len(groups)} sequences in npz vs {len(probs)} predictions"
    summary = a.summary
    if summary is None:
        import glob
        summary = glob.glob(os.path.join(cfg["patient_dir"], "*-summary.txt"))[0]
    smap = load_seizure_map(files, summary)
    base = EventParams(smooth_k=a.smooth_k, min_on_n=a.persist_n, sop_sec=a.sop_min * 60, sph_sec=a.sph_min * 60)
    ctx = {} if a.no_ctx_zones else load_ctx_map(files, summary, base.sop_sec + base.post_excl_sec)

    out = {}
    if a.val_pred:
        vfiles = cfg["val_files"]
        vpr = np.load(a.val_pred)
        vg = np.load(a.val_part_npz)["groups"]
        vctx = {} if a.no_ctx_zones else load_ctx_map(vfiles, summary, base.sop_sec + base.post_excl_sec)
        thr, info = select_threshold(vpr["probs"], vg, vfiles, load_seizure_map(vfiles, summary),
                                     seq_len, stride, hop, win, a.smooth_k, a.fa_target, base=base, ctx_map=vctx)
        print(f"Threshold chosen on VALIDATION: {thr}  ({info['reason']})")
        a.thr = thr
        out["val_selection"] = {"thr": thr, **info}

    variants = {"raw": probs}
    if a.prior_correct:
        variants["prior_corrected"] = prior_correct(probs, cfg["train_balanced_distribution"],
                                                    cfg["train_distribution"])
    out["params"] = asdict(replace(base, thr_on=a.thr))
    last_alarms = []
    for vname, P in variants.items():
        print(f"\n=== {vname} | partition {a.part} | thr {a.thr} ===")
        p = replace(base, thr_on=a.thr)
        res = evaluate_partition(P, groups, files, smap, seq_len, stride, hop, win, p, ctx)
        s = summarize(res)
        print_summary("operating point", s)
        for z in res["seizures"]:
            lead = f"lead {z['lead_s']/60:.1f} min" if z["hit"] else (
                f"EARLY alarm persisting (started {(z['onset'] - z['early_alarm_start_s'])/60:.1f} min before onset)"
                if z["early_persisting"] else "MISSED")
            print(f"    {z['file']} onset {z['onset']:.0f}s: {lead}; ictal "
                  f"{'detected' if z['ictal_detected'] else 'missed'}")
        print("  alarms (every rising edge):")
        for al in res["alarms"]:
            rel = f"{al['rel_onset_s']/60:+.1f} min vs onset" if al["rel_onset_s"] is not None else "no seizure in file"
            print(f"    {al['file']} t={al['t_s']/60:6.1f} min  {al['kind']:<19s} "
                  f"{'FA-counted' if al['counted_fa'] else '          '} "
                  f"{'persists-into-window ' if al['persists_into_window'] else ''}{rel}")
        print("  threshold sweep (diagnostic only -- do not pick the best row on test data):")
        sweep = []
        for thr in THR_GRID:
            ss = summarize(evaluate_partition(P, groups, files, smap, seq_len, stride, hop, win,
                                              replace(base, thr_on=thr), ctx))
            print_summary(f"thr {thr:.1f}", ss)
            sweep.append({"thr": thr, **ss})
        collapse = np.array([0, 1, 2, 0])
        from sklearn.metrics import f1_score
        f1_3 = f1_score(collapse[y_true], collapse[P.argmax(1)], average="macro", zero_division=0)
        print(f"  3-class (normal/pre/ictal) window macro-F1: {f1_3:.3f}")
        out[vname] = {"operating_point": s, "seizures": res["seizures"], "alarms": res["alarms"],
                      "sweep": sweep, "macro_f1_3class": float(f1_3)}
        last_alarms = res["alarms"]

    print("\nFalse Postictal predictions by phase relative to the nearest seizure (raw):")
    tab = postictal_fp_table(y_true, probs, groups, files, smap, seq_len, stride, hop, win)
    for k, v in tab.items():
        print(f"    {k:<26s} {v}")
    out["false_postictal_by_phase"] = tab

    if a.plots:
        os.makedirs(a.plots, exist_ok=True)
        p = replace(base, thr_on=a.thr)
        Pl = variants[list(variants)[-1]]
        for gi, fname in enumerate(files):
            m = groups == gi
            if m.any():
                t = decision_times(int(m.sum()), seq_len, stride, hop, win)
                plot_file(os.path.join(a.plots, f"{a.part}_{fname}.png"), fname, t, Pl[m],
                          smap.get(fname, []), p, a.thr, [x for x in last_alarms if x["file"] == fname])
        print(f"  plots -> {a.plots}")

    path = a.out or os.path.splitext(a.pred)[0] + "_events.json"
    json.dump(out, open(path, "w"), indent=2, default=float)
    print(f"\nSaved {path}")


if __name__ == "__main__":
    main()