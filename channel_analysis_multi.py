"""
channel_analysis_multi.py  --  multi-recording channel analysis for ONE CHB-MIT patient
=======================================================================================

Replaces the single-file heatmap approach (channel_analysis.py + heatmap_gen.py, which are left
untouched) with an analysis over ALL seizure recordings and many seizure-free recordings, with
per-recording results, a timing-matched null, redundancy handling, and a fold-safe mode.

EVERYTHING signal-related is imported from preprocess_chbmit.py (causal filter, window slicing,
feature definitions, pre/post-ictal durations), so this analysis cannot silently disagree with the
training pipeline.

TWO MODES (select with --mode)
------------------------------
exploratory  Uses ALL seizure files + normal files to rank channels and propose candidate sets.
             For understanding the data / generating hypotheses ONLY. A channel set chosen this way and
             then evaluated on the same seizures is NOT an unbiased result (test leakage).
fold_safe    For every LOSO fold, ranks channels using ONLY that fold's TRAIN files (training seizure
             recordings + training seizure-free recordings). The held-out TEST seizure and the VALIDATION
             seizure are never used for ranking. Also reports selection frequency across folds and a
             descriptive "does the training-derived ranking transfer to the held-out seizure" check.
both         (default) runs both.

SEGMENTS (a window belongs to a segment only if the WHOLE window lies inside it)
--------------------------------------------------------------------------------
preictal   [onset - preictal, onset)      default 20 min
ictal      [onset, offset]
postictal  (offset, offset + postictal]   default 10 min
interictal everything outside [onset - preictal - guard, offset + postictal + guard] of every seizure of
           this file AND of neighbouring files (cross-file zones from the summary's clock times).
Windows straddling a boundary, overlapping a neighbouring-file zone, or starting before --skip_start_sec
are EXCLUDED (counted and reported). Note: the training labels use window-CENTRE timing + soft labels;
this analysis deliberately uses the stricter whole-window rule.

EFFECT SIZE
-----------
Cliff's delta = P(a > b) - P(a < b) = 2*AUC - 1, computed from Mann-Whitney ranks, in [-1, 1]. It is
rank based, so it is invariant to any monotone rescaling of a feature (per-channel z-scoring, unit changes)
and robust to heavy tails. delta > 0: the feature is HIGHER in the event segment than in interictal.
Also reported: robust_d = (median_a - median_b) / pooled robust SD, with robust SD = IQR/1.349.
No p-values are reported: neighbouring windows overlap 50 % and are strongly autocorrelated, so window-level
tests would be badly anti-conservative. Uncertainty is shown instead as the spread ACROSS recordings.

TIMING-MATCHED NULL
-------------------
Within-file preictal-vs-interictal contrasts are confounded by slow drift / sleep stage within a recording.
For every seizure-free recording and every seizure onset, a PSEUDO event is placed at the same time in the
file (same onset/offset), and the same contrasts are computed. |delta| of these pseudo events shows how big
a "preictal effect" arises from time alone. Observed effects are reported as excess over the null mean.

RANKING SCORE (primary contrast: preictal vs interictal)
--------------------------------------------------------
per (channel, feature):  agree_frac  = fraction of seizure files whose delta has the same sign as the mean
                         excess      = max(0, |mean delta| - mean |null delta|)
                         score_cf    = excess * agree_frac
                         consistency = fraction of seizure files with same sign AND |delta| >= --min_effect
                                       AND |delta| > 95th percentile of |null delta|
per channel:             score_top   = mean of the --top_k best score_cf over features   (primary rank key)
                         score_all   = mean of score_cf over all features
                         consistency_top / consistency_all analogously.

Usage
-----
  python channel_analysis_multi.py --patient_dir "CHB DATASET/chb08" \
      --folds_json results/exp_019_loso_chb08/folds.json --outdir channel_analysis_out/chb08_v1 \
      --mode both --n_jobs 4
  # quick smoke test:  add  --n_normal_files 2 --outdir channel_analysis_out/smoke

Outputs (in --outdir): see README.md written by the script, and channel_analysis_report.md.
Requirements: pip install mne numpy scipy pandas matplotlib
"""
import argparse
import glob
import json
import os
import re
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, asdict

import numpy as np
import pandas as pd
from scipy.stats import rankdata

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from preprocess_chbmit import (
    causal_filter, extract_window_features, segment_windows,
    parse_seizure_summary, neighbor_seizures, parse_file_clock_times,
    FEATURE_SETS, DEFAULT_FEATURE_SET, WINDOW_SEC, DEFAULT_OVERLAP,
    PREICTAL_SEC, POSTICTAL_SEC, TARGET_SFREQ, CHANNEL_SETS,
)

warnings.filterwarnings("ignore", category=RuntimeWarning)

SCRIPT_VERSION = "1.0"

# The 23 standard CHB-MIT bipolar channels. The two physical T8-P8 channels are called T8-P8-0 / T8-P8-1
# (the names MNE gives them, identical to preprocess_chbmit.CHANNEL_SETS).
CANONICAL = [
    "FP1-F7", "F7-T7", "T7-P7", "P7-O1",
    "FP1-F3", "F3-C3", "C3-P3", "P3-O1",
    "FP2-F4", "F4-C4", "C4-P4", "P4-O2",
    "FP2-F8", "F8-T8", "T8-P8-0", "P8-O2",
    "FZ-CZ", "CZ-PZ",
    "P7-T7", "T7-FT9", "FT9-FT10", "FT10-T8", "T8-P8-1",
]
SEG_INTER, SEG_PRE, SEG_ICTAL, SEG_POST, SEG_EXCL = 0, 1, 2, 3, -1
SEG_NAMES = {0: "interictal", 1: "preictal", 2: "ictal", 3: "postictal"}
CONTRASTS = {"pre_vs_inter": SEG_PRE, "ictal_vs_inter": SEG_ICTAL, "post_vs_inter": SEG_POST}
PRIMARY = "pre_vs_inter"
R_START, R_STRADDLE, R_CTX = 1, 2, 3     # exclusion reasons
TOL = 1e-6
MIN_N = 10                               # minimum windows per side for an effect size


@dataclass
class AnalysisConfig:
    win_sec: float = WINDOW_SEC
    overlap: float = DEFAULT_OVERLAP
    feature_set: str = DEFAULT_FEATURE_SET
    preictal_sec: float = PREICTAL_SEC
    postictal_sec: float = POSTICTAL_SEC
    skip_start_sec: float = 30.0
    guard_sec: float = 0.0
    sfreq: float = float(TARGET_SFREQ)


# =====================================================================================
# Window labelling (whole-window rule)
# =====================================================================================
def label_windows_strict(t_start, cfg, seizures, ctx):
    """Returns (seg, reason). seg in {0,1,2,3,-1}; reason 0 = used, else R_* code."""
    t0 = np.asarray(t_start, float)
    t1 = t0 + cfg.win_sec
    n = len(t0)
    P, Q, g = cfg.preictal_sec, cfg.postictal_sec, cfg.guard_sec
    seg = np.full(n, SEG_INTER, np.int8)
    own_zone = np.zeros(n, bool)
    for on, off in seizures:
        own_zone |= (t0 < off + Q + g) & (t1 > on - P - g)
        post = (t0 >= off - TOL) & (t1 <= off + Q + TOL)
        pre = (t0 >= on - P - TOL) & (t1 <= on + TOL)
        ict = (t0 >= on - TOL) & (t1 <= off + TOL)
        seg[post] = SEG_POST        # precedence: ictal > preictal > postictal
        seg[pre] = SEG_PRE
        seg[ict] = SEG_ICTAL
    straddle = own_zone & (seg == SEG_INTER)
    ctx_zone = np.zeros(n, bool)
    for on, off in ctx:
        ctx_zone |= (t0 < off + Q + g) & (t1 > on - P - g)
    reason = np.zeros(n, np.int8)
    reason[straddle] = R_STRADDLE
    reason[ctx_zone] = R_CTX
    reason[t0 < cfg.skip_start_sec] = R_START
    seg = seg.copy()
    seg[reason > 0] = SEG_EXCL
    return seg, reason


# =====================================================================================
# Per-recording processing (EDF -> cached feature array for all 23 canonical channels)
# =====================================================================================
def file_duration(edf_path):
    import mne
    raw = mne.io.read_raw_edf(edf_path, preload=False, verbose="ERROR")
    return raw.n_times / raw.info["sfreq"]


def cache_key(job):
    return json.dumps({"v": SCRIPT_VERSION, "cfg": asdict(job["cfg"]), "sz": job["seizures"],
                       "ctx": job["ctx"], "name": job["name"]}, sort_keys=True)


def load_cache(path):
    d = np.load(path, allow_pickle=False)
    return {"feat": d["feat"], "t_start": d["t_start"], "seg": d["seg"], "reason": d["reason"],
            "meta": json.loads(str(d["meta"]))}


def process_recording(job):
    """Worker: returns small meta dict; arrays are written to job['cache_path']."""
    key, path = cache_key(job), job["cache_path"]
    if not job["recompute"] and os.path.isfile(path):
        try:
            m = load_cache(path)["meta"]
            if m.get("cache_key") == key:
                print(f"  [{job['name']}] cache hit")
                return m
        except Exception:
            pass
    import mne
    t_begin = time.time()
    cfg = job["cfg"]
    raw = mne.io.read_raw_edf(job["edf_path"], preload=True, verbose="ERROR")
    file_ch = list(raw.ch_names)
    upper = {n.strip().upper(): n for n in file_ch}
    present = [c for c in CANONICAL if c.upper() in upper]
    missing = [c for c in CANONICAL if c.upper() not in upper]
    renamed_dups = sorted(n for n in file_ch if re.match(r"^.+-\d+$", n))
    extras = sorted(n for n in file_ch if n.strip().upper() not in {c.upper() for c in CANONICAL})
    unsuffixed = [n for n in file_ch if n.strip().upper() == "T8-P8"]
    if not present:
        raise RuntimeError(f"{job['name']}: none of the canonical channels found in {file_ch}")
    raw.pick([upper[c.upper()] for c in present])
    raw.reorder_channels([upper[c.upper()] for c in present])
    fs = float(raw.info["sfreq"])
    if abs(fs - cfg.sfreq) > 1e-9:
        raw.resample(cfg.sfreq, verbose="ERROR")
        fs = cfg.sfreq
    data = raw.get_data() * 1e6                    # microvolts (rank-based effects are scale invariant)
    n_samples = data.shape[1]
    duration = n_samples / fs
    del raw
    filtered = causal_filter(data, fs)             # same causal chain as the training pipeline
    del data
    windows, wtimes = segment_windows(filtered, sfreq=fs, window_sec=cfg.win_sec, overlap=cfg.overlap)
    del filtered
    nW, nC = windows.shape[0], windows.shape[1]
    nF = len(FEATURE_SETS[cfg.feature_set])
    feat = np.full((nW, len(CANONICAL), nF), np.nan, np.float32)
    idx = [CANONICAL.index(c) for c in present]
    for wi in range(nW):
        v = extract_window_features(windows[wi], sfreq=fs, feature_set=cfg.feature_set)
        feat[wi, idx, :] = v.reshape(nC, nF)
        if (wi + 1) % 250 == 0 or wi + 1 == nW:
            print(f"  [{job['name']}] {wi + 1}/{nW} windows", flush=True)
    seg, reason = label_windows_strict(wtimes, cfg, job["seizures"], job["ctx"])
    meta = {
        "name": job["name"], "rec_type": job["rec_type"], "duration_s": duration, "sfreq": fs,
        "n_windows": int(nW), "file_channels": file_ch, "present": present, "missing": missing,
        "renamed_duplicates": renamed_dups, "extras": extras,
        "unsuffixed_T8_P8": unsuffixed, "seizures": job["seizures"], "ctx": job["ctx"],
        "n_seg": {SEG_NAMES[k]: int((seg == k).sum()) for k in SEG_NAMES},
        "n_excluded": {"start_trim": int((reason == R_START).sum()),
                       "straddles_zone_boundary": int((reason == R_STRADDLE).sum()),
                       "neighbour_file_zone": int((reason == R_CTX).sum())},
        "preictal_clipped": any(on - cfg.preictal_sec < 0 for on, _ in job["seizures"]),
        "postictal_clipped": any(off + cfg.postictal_sec > duration for _, off in job["seizures"]),
        "cache_key": key, "elapsed_s": time.time() - t_begin,
    }
    np.savez_compressed(path, feat=feat, t_start=wtimes, seg=seg, reason=reason,
                        meta=np.array(json.dumps(meta)))
    print(f"  [{job['name']}] done in {meta['elapsed_s']:.0f}s", flush=True)
    return meta


# =====================================================================================
# Effect sizes
# =====================================================================================
def cliffs_delta_1d(a, b, min_n=MIN_N):
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    n1, n2 = len(a), len(b)
    if n1 < min_n or n2 < min_n:
        return np.nan
    r = rankdata(np.concatenate([a, b]))
    return 2.0 * (r[:n1].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n2) - 1.0


def cliffs_delta_matrix(A, B, min_n=MIN_N):
    """A (n1, m), B (n2, m) -> delta per column (positive = A higher than B)."""
    m = A.shape[1]
    out = np.full(m, np.nan)
    n1, n2 = A.shape[0], B.shape[0]
    if n1 < min_n or n2 < min_n:
        return out
    X = np.vstack([A, B])
    finite = np.isfinite(X).all(axis=0)
    if finite.any():
        R = rankdata(X[:, finite], axis=0)
        out[finite] = 2.0 * (R[:n1].sum(axis=0) - n1 * (n1 + 1) / 2.0) / (n1 * n2) - 1.0
    for j in np.where(~finite)[0]:
        out[j] = cliffs_delta_1d(A[:, j], B[:, j], min_n)
    return out


def robust_d_matrix(A, B, min_n=MIN_N):
    m = A.shape[1]
    if A.shape[0] < min_n or B.shape[0] < min_n:
        return np.full(m, np.nan)
    sA = (np.nanpercentile(A, 75, axis=0) - np.nanpercentile(A, 25, axis=0)) / 1.349
    sB = (np.nanpercentile(B, 75, axis=0) - np.nanpercentile(B, 25, axis=0)) / 1.349
    pooled = np.sqrt((sA ** 2 + sB ** 2) / 2.0)
    d = (np.nanmedian(A, axis=0) - np.nanmedian(B, axis=0)) / np.where(pooled > 0, pooled, np.nan)
    return d


def effect_rows(feat2d, mask_a, mask_b, contrast, recording, rec_type, event_id, feat_names):
    A, B = feat2d[mask_a], feat2d[mask_b]
    delta = cliffs_delta_matrix(A, B)
    rd = robust_d_matrix(A, B)
    nC, nF = len(CANONICAL), len(feat_names)
    ok = np.isfinite(delta)
    if not ok.any():
        return None
    ch = np.repeat(np.array(CANONICAL), nF)
    ft = np.tile(np.array(feat_names), nC)
    return pd.DataFrame({
        "recording": recording, "rec_type": rec_type, "event_id": event_id, "contrast": contrast,
        "channel": ch[ok], "feature": ft[ok], "delta": delta[ok], "robust_d": rd[ok],
        "n_a": len(A), "n_b": len(B),
    })


def per_segment_stats(feat3d, seg, recording, rec_type, feat_names):
    rows = []
    nW = feat3d.shape[0]
    f2 = feat3d.reshape(nW, -1)
    for code, sname in SEG_NAMES.items():
        M = f2[seg == code]
        if len(M) == 0:
            continue
        mean, sd = np.nanmean(M, 0), np.nanstd(M, 0, ddof=1) if len(M) > 1 else np.full(M.shape[1], np.nan)
        q25, med, q75 = np.nanpercentile(M, [25, 50, 75], axis=0)
        mn, mx = np.nanmin(M, 0), np.nanmax(M, 0)
        n = np.isfinite(M).sum(0)
        ch = np.repeat(np.array(CANONICAL), len(feat_names))
        ft = np.tile(np.array(feat_names), len(CANONICAL))
        ok = n > 0
        rows.append(pd.DataFrame({
            "recording": recording, "rec_type": rec_type, "segment": sname, "channel": ch[ok],
            "feature": ft[ok], "n": n[ok], "mean": mean[ok], "std": sd[ok], "median": med[ok],
            "q25": q25[ok], "q75": q75[ok], "iqr": (q75 - q25)[ok], "min": mn[ok], "max": mx[ok]}))
    return rows


def spearman_per_feature(feat3d, usable):
    """(nF, nC, nC) Spearman matrices over usable windows; NaN for absent channels."""
    nW, nC, nF = feat3d.shape
    out = np.full((nF, nC, nC), np.nan)
    X = feat3d[usable]
    for f in range(nF):
        M = X[:, :, f]
        cols = np.isfinite(M).all(axis=0)
        rows = np.isfinite(M[:, cols]).all(axis=1) if cols.any() else np.zeros(len(M), bool)
        if cols.sum() < 2 or rows.sum() < MIN_N:
            continue
        R = rankdata(M[np.ix_(rows, cols)], axis=0)
        C = np.corrcoef(R.T)
        ci = np.where(cols)[0]
        out[f][np.ix_(ci, ci)] = C
    return out


def pseudo_event_masks(rec, on, off, cfg):
    """Masks (pre, ictal, post, inter) for a PSEUDO event placed at (on, off) in a seizure-free file."""
    t0 = rec["t_start"]
    t1 = t0 + cfg.win_sec
    use = rec["reason"] == 0
    P, Q, g = cfg.preictal_sec, cfg.postictal_sec, cfg.guard_sec
    pre = use & (t0 >= on - P - TOL) & (t1 <= on + TOL)
    ict = use & (t0 >= on - TOL) & (t1 <= off + TOL)
    post = use & (t0 >= off - TOL) & (t1 <= off + Q + TOL)
    zone = (t0 < off + Q + g) & (t1 > on - P - g)
    inter = use & ~zone
    return {SEG_PRE: pre, SEG_ICTAL: ict, SEG_POST: post}, inter


# =====================================================================================
# Aggregation / ranking
# =====================================================================================
KEYS = ["contrast", "channel", "feature"]


def aggregate(eff, sz_files, norm_files, src_files, min_effect):
    es = eff[(eff.rec_type == "seizure") & eff.recording.isin(sz_files)]
    en = eff[(eff.rec_type == "normal_null") & eff.recording.isin(norm_files) & eff.event_id.isin(src_files)]
    if es.empty:
        return pd.DataFrame()
    piv = es.pivot_table(index=KEYS, columns="recording", values="delta", aggfunc="first")
    pivr = es.pivot_table(index=KEYS, columns="recording", values="robust_d", aggfunc="first")
    V = piv.values
    n_files = np.isfinite(V).sum(1)
    mean = np.nanmean(V, 1)
    sd = np.where(n_files > 1, np.nanstd(V, 1, ddof=1), np.nan)
    agree = (np.sign(V) == np.sign(mean)[:, None]).sum(1) / np.maximum(n_files, 1)
    if len(en):
        nl = en.assign(a=en.delta.abs()).groupby(KEYS)["a"].agg(
            null_mean_abs="mean", null_p95_abs=lambda x: float(np.quantile(x, 0.95)), n_null="count")
        nl = nl.reindex(piv.index)
        nmean = nl.null_mean_abs.fillna(0).values
        np95 = nl.null_p95_abs.fillna(0).values
        nn = nl.n_null.fillna(0).values.astype(int)
    else:
        nmean = np.zeros(len(piv)); np95 = np.zeros(len(piv)); nn = np.zeros(len(piv), int)
    meets = ((np.sign(V) == np.sign(mean)[:, None]) & (np.abs(V) >= min_effect)
             & (np.abs(V) > np95[:, None])).sum(1)
    excess = np.maximum(0.0, np.abs(mean) - nmean)
    out = piv.index.to_frame(index=False)
    out["n_files"] = n_files
    out["mean_delta"] = mean
    out["sd_delta"] = sd
    out["median_delta"] = np.nanmedian(V, 1)
    out["min_delta"] = np.nanmin(V, 1)
    out["max_delta"] = np.nanmax(V, 1)
    out["agree_frac"] = agree
    out["n_meets_effect_and_null"] = meets
    out["consistency"] = meets / np.maximum(n_files, 1)
    out["mean_robust_d"] = np.nanmean(pivr.reindex(piv.index).values, 1)
    out["null_mean_abs"] = nmean
    out["null_p95_abs"] = np95
    out["n_null_events"] = nn
    out["excess"] = excess
    out["score_cf"] = excess * agree
    out["exceeds_null_p95"] = np.abs(mean) > np95
    for i, c in enumerate(piv.columns):
        out[f"delta__{c}"] = V[:, i]
    return out


def channel_scores(agg, contrast, channels, top_k):
    sub = agg[agg.contrast == contrast]
    rows = []
    for ch in channels:
        s = sub[sub.channel == ch].sort_values("score_cf", ascending=False)
        if s.empty:
            rows.append({"channel": ch}); continue
        top = s.head(top_k)
        rows.append({
            "channel": ch, "n_features": len(s), "n_files": int(s.n_files.min()),
            "score_top": top.score_cf.mean(), "score_all": s.score_cf.mean(),
            "consistency_top": top.consistency.mean(), "consistency_all": s.consistency.mean(),
            "mean_abs_delta": s.mean_delta.abs().mean(),
            "n_features_exceeding_null": int(s.exceeds_null_p95.sum()),
            "best_features": ",".join(top.feature)})
    df = pd.DataFrame(rows)
    return df


def electrodes(ch):
    return ch.split("-")[:2]


def mean_corr(corr_by_rec, rec_names):
    arrs = [corr_by_rec[r] for r in rec_names if r in corr_by_rec]
    if not arrs:
        return np.full((len(CANONICAL),) * 2, np.nan)
    A = np.nanmean(np.abs(np.stack(arrs)), axis=0)      # (nF, nC, nC) mean |r| over recordings
    return np.nanmean(A, axis=0)                         # mean over features


def build_candidates(rank_df, corr, eligible, n_select, corr_thr):
    ci = {c: i for i, c in enumerate(CANONICAL)}
    el = rank_df[rank_df.channel.isin(eligible)].copy()
    el["score_top"] = el.score_top.fillna(0)
    el["consistency_top"] = el.consistency_top.fillna(0)
    el["mean_abs_delta"] = el.mean_abs_delta.fillna(0)
    by_score = el.sort_values(["score_top", "mean_abs_delta"], ascending=False).channel.tolist()
    by_cons = el.sort_values(["consistency_top", "score_top"], ascending=False).channel.tolist()
    sets = {"top8_effect": {"channels": by_score[:n_select],
                            "description": "Top by primary score (excess pre-vs-inter effect x sign agreement), "
                                           "ignoring redundancy."},
            "top8_consistency": {"channels": by_cons[:n_select],
                                 "description": "Top by consistency across seizure files "
                                                "(sign agreement, |delta|>=min_effect, above null p95)."}}
    sel, relaxed = [], []
    for c in by_score:
        if len(sel) >= n_select:
            break
        if all(not (corr[ci[c], ci[s]] >= corr_thr) for s in sel):
            sel.append(c)
    rest = [c for c in by_score if c not in sel]
    while len(sel) < n_select and rest:
        best = min(rest, key=lambda c: (np.nanmax([corr[ci[c], ci[s]] for s in sel]) if sel else 0.0))
        sel.append(best); rest.remove(best); relaxed.append(best)
    sets["top8_diverse"] = {"channels": sel, "relaxed_fill": relaxed,
                            "description": f"Greedy by primary score, skipping channels with mean |Spearman r| >= "
                                           f"{corr_thr} to an already selected one; {len(relaxed)} slot(s) filled "
                                           f"by least-correlated remaining channel."}
    return sets


def set_metrics(chs, rank_df, corr, eligible):
    ci = {c: i for i, c in enumerate(CANONICAL)}
    rk = rank_df.set_index("channel")
    pair = [corr[ci[a], ci[b]] for i, a in enumerate(chs) for b in chs[i + 1:]]
    pair = [p for p in pair if np.isfinite(p)]
    els = sorted({e for c in chs for e in electrodes(c)})
    return {
        "n_channels": len(chs), "n_distinct_electrodes": len(els), "electrodes": els,
        "mean_score_top": float(np.nanmean([rk.score_top.get(c, np.nan) for c in chs])),
        "mean_consistency_top": float(np.nanmean([rk.consistency_top.get(c, np.nan) for c in chs])),
        "mean_pairwise_abs_r": float(np.mean(pair)) if pair else None,
        "max_pairwise_abs_r": float(np.max(pair)) if pair else None,
        "all_channels_full_coverage": all(c in eligible for c in chs),
        "n_channels_with_features_above_null": int(sum(
            (rk.n_features_exceeding_null.get(c, 0) or 0) > 0 for c in chs)),
    }


def heldout_check(agg_train, eff, heldout, chs, top_k):
    """Descriptive: do the training-derived top features of `chs` show the same sign/size in the held-out seizure?"""
    h = eff[(eff.rec_type == "seizure") & (eff.recording == heldout) & (eff.contrast == PRIMARY)]
    hd = h.set_index(["channel", "feature"])["delta"]
    tr = agg_train[agg_train.contrast == PRIMARY]

    def stat(channels):
        al, ag = [], []
        for ch in channels:
            s = tr[tr.channel == ch].sort_values("score_cf", ascending=False).head(top_k)
            for _, r in s.iterrows():
                d = hd.get((ch, r.feature), np.nan)
                if np.isfinite(d) and r.mean_delta != 0:
                    al.append(np.sign(r.mean_delta) * d)
                    ag.append(float(np.sign(d) == np.sign(r.mean_delta)))
        return (float(np.mean(ag)) if ag else np.nan, float(np.mean(al)) if al else np.nan)
    sel = stat(chs)
    ref = stat(sorted(tr.channel.unique()))
    return {"heldout_sign_agree": sel[0], "heldout_mean_aligned_delta": sel[1],
            "heldout_allch_sign_agree": ref[0], "heldout_allch_mean_aligned_delta": ref[1]}


# =====================================================================================
# File selection
# =====================================================================================
def union_len(zones, lo, hi):
    iv = sorted((max(lo, a), min(hi, b)) for a, b in zones if b > lo and a < hi)
    tot, cur_s, cur_e = 0.0, None, None
    for a, b in iv:
        if cur_e is None or a > cur_e:
            if cur_e is not None:
                tot += cur_e - cur_s
            cur_s, cur_e = a, b
        else:
            cur_e = max(cur_e, b)
    return tot + (cur_e - cur_s if cur_e is not None else 0.0)


def select_normal_files(normals, summary, cfg, durations, n_normal, min_frac, explicit):
    rows = []
    for f in normals:
        dur = durations[f]
        ctx = neighbor_seizures(summary, f, max(cfg.preictal_sec, cfg.postictal_sec) + 60.0)
        zones = [(a - cfg.preictal_sec - cfg.guard_sec, b + cfg.postictal_sec + cfg.guard_sec) for a, b in ctx]
        usable = dur - cfg.skip_start_sec - union_len(zones, cfg.skip_start_sec, dur)
        rows.append({"file": f, "duration_s": dur, "usable_s": usable, "usable_frac": usable / dur if dur else 0})
    tab = pd.DataFrame(rows)
    if explicit:
        chosen = [f for f in explicit if f in set(normals)]
        miss = set(explicit) - set(chosen)
        if miss:
            print(f"[WARNING] --normal_files not found among seizure-free files: {sorted(miss)}")
    else:
        elig = tab[tab.usable_frac >= min_frac].file.tolist()
        if n_normal and len(elig) > n_normal:
            idx = sorted(set(np.linspace(0, len(elig) - 1, n_normal).round().astype(int)))
            elig = [elig[i] for i in idx]
        chosen = elig
    tab["selected"] = tab.file.isin(chosen)
    return chosen, tab


# =====================================================================================
# Plots
# =====================================================================================
def _matrix(agg, contrast, col, feat_names):
    M = np.full((len(CANONICAL), len(feat_names)), np.nan)
    sub = agg[agg.contrast == contrast]
    ci = {c: i for i, c in enumerate(CANONICAL)}; fi = {f: i for i, f in enumerate(feat_names)}
    for _, r in sub.iterrows():
        M[ci[r.channel], fi[r.feature]] = r[col]
    return M


def plot_effect_heatmap(agg, feat_names, path, title, contrast=PRIMARY):
    M = _matrix(agg, contrast, "mean_delta", feat_names)
    N = _matrix(agg, contrast, "n_files", feat_names)
    A = _matrix(agg, contrast, "agree_frac", feat_names)
    fig, ax = plt.subplots(figsize=(1.0 * len(feat_names) + 3, 0.42 * len(CANONICAL) + 2))
    im = ax.imshow(M, cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
    ax.set_xticks(range(len(feat_names))); ax.set_xticklabels(feat_names, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(range(len(CANONICAL))); ax.set_yticklabels(CANONICAL, fontsize=8)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if np.isfinite(M[i, j]):
                ax.text(j, i, f"{int(round(A[i, j] * N[i, j]))}/{int(N[i, j])}", ha="center", va="center", fontsize=5)
    fig.colorbar(im, ax=ax, label="mean Cliff's delta across seizure files (+ = higher than interictal)")
    ax.set_title(title + "\ncell text = seizure files agreeing in sign with the mean", fontsize=10)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_per_seizure(agg, feat_names, path, title):
    cols = [c for c in agg.columns if c.startswith("delta__")]
    sub = agg[agg.contrast == PRIMARY]
    fig, axes = plt.subplots(1, len(cols), figsize=(3.6 * len(cols), 0.3 * len(CANONICAL) + 2), sharey=True)
    axes = np.atleast_1d(axes)
    ci = {c: i for i, c in enumerate(CANONICAL)}; fi = {f: i for i, f in enumerate(feat_names)}
    for ax, col in zip(axes, cols):
        M = np.full((len(CANONICAL), len(feat_names)), np.nan)
        for _, r in sub.iterrows():
            M[ci[r.channel], fi[r.feature]] = r[col]
        ax.imshow(M, cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
        ax.set_title(col.replace("delta__", ""), fontsize=9)
        ax.set_xticks(range(len(feat_names))); ax.set_xticklabels(feat_names, rotation=90, fontsize=6)
    axes[0].set_yticks(range(len(CANONICAL))); axes[0].set_yticklabels(CANONICAL, fontsize=7)
    fig.suptitle(title, fontsize=10)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def plot_ranking(rank_df, path, title):
    d = rank_df.dropna(subset=["score_top"]).sort_values("score_top")
    fig, ax = plt.subplots(figsize=(8, 0.32 * len(d) + 1.5))
    colors = ["#2e7d32" if e else "#9e9e9e" for e in d.eligible]
    ax.barh(d.channel, d.score_top, color=colors)
    for y, (s, c) in enumerate(zip(d.score_top, d.consistency_top)):
        ax.text(s, y, f" cons={c:.2f}", va="center", fontsize=7)
    ax.set_xlabel("score_top  (excess |delta| over null x sign agreement, mean of top features)")
    ax.set_title(title + "\n(grey = not present in every seizure file)", fontsize=10)
    fig.tight_layout(); fig.savefig(path, dpi=140); plt.close(fig)


def plot_task_bars(rank_df, plot_dir, patient):
    """3 bar graphs: best channels for preictal, for ictal, and for both (black edge = model's set c)."""
    d = rank_df.set_index("channel")
    pre, ict = d.score_top.fillna(0).clip(lower=0), d.ictal_score_top.fillna(0).clip(lower=0)
    # "both" = the weaker of the two scores, each scaled to its own max, so a channel must be good at both
    both = np.minimum(pre / (pre.max() or 1), ict / (ict.max() or 1))
    for name, s, xl in (("preictal", pre, "preictal-vs-interictal score_top"),
                        ("ictal", ict, "ictal-vs-interictal score (ictal_score_top)"),
                        ("both", both, "min(preictal, ictal) score, each scaled to its max")):
        s = s.sort_values()
        fig, ax = plt.subplots(figsize=(8, 0.32 * len(s) + 1.5))
        top = set(s.index[-5:][s.iloc[-5:] > 0])
        ax.barh(s.index, s.values, color=["#2e7d32" if c in top else "#9e9e9e" for c in s.index],
                edgecolor=["black" if c in CHANNEL_SETS["c"] else "none" for c in s.index], linewidth=1.2)
        ax.set_xlabel(xl)
        ax.set_title(f"{patient}: best channels for {name} (green = top 5, black edge = model's 8 channels)",
                     fontsize=10)
        fig.tight_layout(); fig.savefig(os.path.join(plot_dir, f"channel_best_{name}.png"), dpi=140); plt.close(fig)
    out = pd.DataFrame({"preictal_score": pre, "ictal_score": ict, "both_score": both,
                        "in_set_c": [c in CHANNEL_SETS["c"] for c in d.index]}).sort_values("both_score", ascending=False)
    out.to_csv(os.path.join(plot_dir, "..", "channel_task_scores.csv"), index_label="channel")


def plot_corr(corr, order_by, path, title):
    from scipy.cluster.hierarchy import linkage, leaves_list
    from scipy.spatial.distance import squareform
    C = np.nan_to_num(corr.copy(), nan=0.0)
    np.fill_diagonal(C, 1.0)
    D = 1 - np.clip((C + C.T) / 2, 0, 1); np.fill_diagonal(D, 0)
    order = leaves_list(linkage(squareform(D, checks=False), "average"))
    names = [CANONICAL[i] for i in order]
    fig, ax = plt.subplots(figsize=(9, 8))
    im = ax.imshow(C[np.ix_(order, order)], cmap="viridis", vmin=0, vmax=1)
    ax.set_xticks(range(len(names))); ax.set_xticklabels(names, rotation=90, fontsize=7)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=7)
    fig.colorbar(im, ax=ax, label="mean |Spearman r| (features and recordings)")
    ax.set_title(title + "\n(bipolar channels sharing an electrode are correlated by construction)", fontsize=10)
    fig.tight_layout(); fig.savefig(path, dpi=140); plt.close(fig)


def plot_distributions(recs, sz_files, feat_names, top_channels, outdir):
    os.makedirs(outdir, exist_ok=True)
    ci = {c: i for i, c in enumerate(CANONICAL)}
    for fi, fname in enumerate(feat_names):
        fig, ax = plt.subplots(figsize=(1.6 * len(top_channels) + 2, 4.5))
        data, pos, cols = [], [], []
        palette = {0: "#9e9e9e", 1: "#ff9800", 2: "#e53935", 3: "#1e88e5"}
        for k, ch in enumerate(top_channels):
            for s in range(4):
                vals = []
                for f in sz_files:
                    r = recs[f]; x = r["feat"][:, ci[ch], fi]
                    base = x[r["seg"] == SEG_INTER]; base = base[np.isfinite(base)]
                    if len(base) < MIN_N:
                        continue
                    med = np.median(base); mad = 1.4826 * np.median(np.abs(base - med))
                    if mad <= 0:
                        continue
                    v = (x[r["seg"] == s] - med) / mad
                    vals.append(v[np.isfinite(v)])
                data.append(np.clip(np.concatenate(vals), -15, 15) if vals else np.array([np.nan]))
                pos.append(k * 5 + s); cols.append(palette[s])
        bp = ax.boxplot(data, positions=pos, widths=0.8, patch_artist=True, showfliers=False)
        for patch, c in zip(bp["boxes"], cols):
            patch.set_facecolor(c); patch.set_alpha(0.7)
        ax.set_xticks([k * 5 + 1.5 for k in range(len(top_channels))])
        ax.set_xticklabels(top_channels, rotation=45, ha="right", fontsize=8)
        ax.set_ylabel("robust z vs. the file's own interictal")
        ax.set_title(f"{fname}: grey=interictal orange=preictal red=ictal blue=postictal (pooled over seizure files)",
                     fontsize=9)
        fig.tight_layout(); fig.savefig(os.path.join(outdir, f"{fname}.png"), dpi=110); plt.close(fig)


def plot_selection_freq(freq_df, path):
    piv = freq_df.pivot_table(index="method", columns="channel", values="n_folds_selected", fill_value=0)
    piv = piv.reindex(columns=[c for c in CANONICAL if c in piv.columns])
    fig, ax = plt.subplots(figsize=(0.45 * piv.shape[1] + 2, 0.6 * piv.shape[0] + 2))
    im = ax.imshow(piv.values, cmap="Greens", vmin=0, vmax=max(1, piv.values.max()), aspect="auto")
    ax.set_xticks(range(piv.shape[1])); ax.set_xticklabels(piv.columns, rotation=90, fontsize=7)
    ax.set_yticks(range(piv.shape[0])); ax.set_yticklabels(piv.index, fontsize=8)
    for i in range(piv.shape[0]):
        for j in range(piv.shape[1]):
            ax.text(j, i, int(piv.values[i, j]), ha="center", va="center", fontsize=7)
    fig.colorbar(im, ax=ax, label="folds in which the channel was selected")
    ax.set_title("Fold-safe selection frequency (training files of each fold only)", fontsize=10)
    fig.tight_layout(); fig.savefig(path, dpi=140); plt.close(fig)


# =====================================================================================
# Reporting helpers
# =====================================================================================
def md_table(df, floatfmt="{:.3f}"):
    if df is None or len(df) == 0:
        return "_(empty)_\n"
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            cells.append(floatfmt.format(v) if isinstance(v, (float, np.floating)) and np.isfinite(v)
                         else ("" if (isinstance(v, float) and not np.isfinite(v)) else str(v)))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


def per_seizure_table(agg, rank_df, sz_files, top_k, n_rows=12):
    """Per channel x seizure file: mean over the channel's top-k features of sign(mean) * delta."""
    tr = agg[agg.contrast == PRIMARY]
    rows = []
    for ch in rank_df.sort_values("score_top", ascending=False).channel.head(n_rows):
        s = tr[tr.channel == ch].sort_values("score_cf", ascending=False).head(top_k)
        row = {"channel": ch, "best_features": ",".join(s.feature)}
        vals = []
        for f in sz_files:
            col = f"delta__{f}"
            v = float(np.nanmean(np.sign(s.mean_delta.values) * s[col].values)) if col in s else np.nan
            row[f.replace(".edf", "")] = v; vals.append(v)
        row["mean"] = float(np.nanmean(vals)); row["n_files_positive"] = int(np.sum(np.array(vals) > 0))
        rows.append(row)
    return pd.DataFrame(rows)


README_TEXT = """# Multi-recording channel analysis ({patient})

Generated by channel_analysis_multi.py v{ver} on {when}.

## What was analysed
- Seizure recordings ({n_sz}): {sz}
- Seizure-free recordings used for the timing-matched null / correlations ({n_nm}): {nm}
- Window {win:g} s, hop {hop:g} s, feature set {fs} ({nf} features/channel), {sfreq:g} Hz, causal 0.5-80 Hz band-pass +
  60 Hz notch (preprocess_chbmit.causal_filter). Pre-ictal {pre:g} min, post-ictal {post:g} min, first {skip:g} s of every
  file skipped (filter warm-up), interictal guard {guard:g} s.
- A window belongs to a segment only if the WHOLE window is inside it; straddling / neighbouring-file-zone windows are
  excluded (counts in per_recording_summary.csv).

## Files
| File | Content |
|---|---|
| channel_analysis_summary.json | configuration, files, ranking, candidate sets, fold-safe summary, caveats |
| channel_analysis_report.md | the human-readable report (paste this into ChatGPT together with the CSV/JSON files) |
| per_recording_summary.csv | per recording: duration, windows per segment, exclusions, missing/duplicate channels |
| normal_file_selection.csv | which seizure-free files were eligible/selected and why |
| channel_coverage.csv, channel_coverage_summary.csv | channel presence per recording; coverage per channel |
| channel_feature_statistics.csv | per recording x segment x channel x feature: n, mean, std, median, IQR, min, max |
| channel_effect_sizes.csv | per recording contrasts (seizure files and timing-matched null events): Cliff's delta, robust d |
| channel_feature_aggregate.csv | exploratory aggregate over all seizure files per channel x feature x contrast, with null |
| channel_rankings.csv | exploratory channel ranking and scores |
| channel_correlations.csv | channel-channel mean |Spearman r| (overall and per feature) |
| channel_set_candidates.json | candidate channel sets (<= {nsel} channels) with metrics |
| fold_safe_channel_selection.csv | per fold: ranking + selected sets built from TRAIN files only (+ held-out descriptive check) |
| fold_safe_selection_frequency.csv | how often each channel is selected across folds |
| plots/ | effect heatmaps, per-seizure heatmaps, ranking, correlation heatmap, distributions, selection frequency |

## Interpretation rules
1. EXPLORATORY outputs use every seizure file. They generate hypotheses; they are not unbiased test results.
2. FOLD-SAFE outputs use only each fold's training files. Evaluate channel sets with the TCN under the same LOSO folds
   (change only the channel set) before declaring a winner.
3. Cliff's delta is rank-based and unitless: |d|<0.147 negligible, <0.33 small, <0.474 medium, else large (Romano et al.).
4. Window-level statistics are autocorrelated; the meaningful spread is ACROSS recordings (5 seizures).
5. 'excess' subtracts the mean |delta| of timing-matched pseudo events in seizure-free files (drift/sleep confound).
6. Bipolar channels that share an electrode are correlated by construction; redundancy is descriptive.
7. Features like Hjorth mobility, ZCR, Higuchi FD and gamma/beta all describe signal 'roughness' and move together;
   high-frequency features in temporal/frontal channels may reflect muscle/eye artefact rather than neural change.
"""


# =====================================================================================
# Main
# =====================================================================================
def load_folds(path, files, smap):
    if path:
        with open(path) as f:
            return json.load(f)["folds"]
    try:
        from run_loso import make_folds
    except ImportError:
        raise SystemExit("fold_safe mode needs --folds_json (or run_loso.py importable).")
    print("[WARNING] --folds_json not given: rebuilding folds with run_loso.make_folds over the analysed files; "
          "these match the experiments only if the file set is identical.")
    return make_folds(files, smap)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--patient_dir", required=True)
    ap.add_argument("--summary", default=None)
    ap.add_argument("--outdir", default="channel_analysis_out/run")
    ap.add_argument("--mode", default="both", choices=["exploratory", "fold_safe", "both"])
    ap.add_argument("--folds_json", default=None,
                    help="folds.json of a LOSO experiment (restricts the file universe to the files it used)")
    ap.add_argument("--seizure_files", nargs="+", default=None)
    ap.add_argument("--normal_files", nargs="+", default=None)
    ap.add_argument("--n_normal_files", type=int, default=0, help="0 = all eligible seizure-free files")
    ap.add_argument("--min_normal_usable_frac", type=float, default=0.8)
    ap.add_argument("--win_sec", type=float, default=WINDOW_SEC)
    ap.add_argument("--overlap", type=float, default=DEFAULT_OVERLAP)
    ap.add_argument("--feature_set", default=DEFAULT_FEATURE_SET, choices=list(FEATURE_SETS))
    ap.add_argument("--preictal_min", type=float, default=PREICTAL_SEC / 60)
    ap.add_argument("--postictal_min", type=float, default=POSTICTAL_SEC / 60)
    ap.add_argument("--skip_start_sec", type=float, default=30.0)
    ap.add_argument("--interictal_guard_min", type=float, default=0.0)
    ap.add_argument("--target_sfreq", type=float, default=float(TARGET_SFREQ))
    ap.add_argument("--min_effect", type=float, default=0.33, help="|Cliff's delta| counted as consistent")
    ap.add_argument("--corr_thr", type=float, default=0.75)
    ap.add_argument("--n_select", type=int, default=8)
    ap.add_argument("--top_k_features", type=int, default=3)
    ap.add_argument("--n_jobs", type=int, default=1)
    ap.add_argument("--recompute", action="store_true", help="ignore cached per-file features")
    ap.add_argument("--no_plots", action="store_true")
    a = ap.parse_args()

    cfg = AnalysisConfig(win_sec=a.win_sec, overlap=a.overlap, feature_set=a.feature_set,
                         preictal_sec=a.preictal_min * 60, postictal_sec=a.postictal_min * 60,
                         skip_start_sec=a.skip_start_sec, guard_sec=a.interictal_guard_min * 60,
                         sfreq=a.target_sfreq)
    feat_names = FEATURE_SETS[cfg.feature_set]
    hop = cfg.win_sec * (1 - cfg.overlap)
    out = a.outdir
    cache_dir, plot_dir = os.path.join(out, "cache"), os.path.join(out, "plots")
    for d in (out, cache_dir, plot_dir):
        os.makedirs(d, exist_ok=True)
    summary = a.summary or (glob.glob(os.path.join(a.patient_dir, "*-summary.txt")) or [None])[0]
    if not summary:
        raise SystemExit(f"No *-summary.txt in {a.patient_dir}")
    patient = os.path.basename(os.path.normpath(a.patient_dir))
    t_all = time.time()

    # ---- file universe -------------------------------------------------------
    folds = None
    all_edfs = sorted(os.path.basename(p) for p in glob.glob(os.path.join(a.patient_dir, "*.edf")))
    if a.folds_json:
        with open(a.folds_json) as f:
            folds = json.load(f)["folds"]
        universe = sorted({x for fo in folds for k in ("train", "val", "test") for x in fo[k]})
        absent = [x for x in universe if x not in all_edfs]
        if absent:
            raise SystemExit(f"Files listed in folds_json but missing from {a.patient_dir}: {absent}")
        print(f"File universe from folds_json: {len(universe)} files "
              f"(directory holds {len(all_edfs)}; not used: {sorted(set(all_edfs) - set(universe))})")
    else:
        universe = all_edfs
    smap = {}
    for f in universe:
        try:
            smap[f] = parse_seizure_summary(summary, f)
        except ValueError:
            smap[f] = []
    sz_files = a.seizure_files or [f for f in universe if smap[f]]
    normals_all = [f for f in universe if not smap[f]]
    dur = {f: file_duration(os.path.join(a.patient_dir, f)) for f in normals_all}
    normal_files, sel_tab = select_normal_files(normals_all, summary, cfg, dur, a.n_normal_files,
                                                a.min_normal_usable_frac, a.normal_files)
    sel_tab.to_csv(os.path.join(out, "normal_file_selection.csv"), index=False)
    print(f"Seizure files ({len(sz_files)}): {sz_files}")
    print(f"Seizure-free files used ({len(normal_files)}): {normal_files}")

    # ---- per-recording feature extraction (cached) ----------------------------
    horizon = max(cfg.preictal_sec, cfg.postictal_sec) + 60.0
    jobs = []
    for f, rtype in [(x, "seizure") for x in sz_files] + [(x, "normal") for x in normal_files]:
        jobs.append({"name": f, "edf_path": os.path.join(a.patient_dir, f), "rec_type": rtype, "cfg": cfg,
                     "seizures": [list(s) for s in smap[f]],
                     "ctx": [list(s) for s in neighbor_seizures(summary, f, horizon)],
                     "cache_path": os.path.join(cache_dir, f"{f.replace('.edf', '')}_{cfg.win_sec:g}s_{cfg.feature_set}.npz"),
                     "recompute": a.recompute})
    print(f"\nExtracting features for {len(jobs)} recordings (n_jobs={a.n_jobs}) ...")
    if a.n_jobs > 1:
        with ProcessPoolExecutor(max_workers=a.n_jobs) as ex:
            metas = list(ex.map(process_recording, jobs))
    else:
        metas = [process_recording(j) for j in jobs]
    recs = {m["name"]: {**load_cache(j["cache_path"])} for m, j in zip(metas, jobs)}
    meta = {m["name"]: m for m in metas}

    # ---- coverage / per-recording summary ------------------------------------
    cov_rows, rec_rows = [], []
    for f in sz_files + normal_files:
        m = meta[f]
        for c in CANONICAL:
            cov_rows.append({"recording": f, "rec_type": m["rec_type"], "channel": c,
                             "present": int(c in m["present"]),
                             "note": "renamed duplicate" if c in m["renamed_duplicates"] else ""})
        rec_rows.append({
            "recording": f, "rec_type": m["rec_type"], "duration_s": round(m["duration_s"], 1),
            "n_windows": m["n_windows"],
            **{f"n_win_{k}": v for k, v in m["n_seg"].items()},
            **{f"approx_s_{k}": v * hop for k, v in m["n_seg"].items()},
            **{f"excluded_{k}": v for k, v in m["n_excluded"].items()},
            "seizure_onset_offset_s": json.dumps(m["seizures"]), "neighbour_zones_s": json.dumps(m["ctx"]),
            "preictal_clipped_by_file_start": m["preictal_clipped"],
            "postictal_clipped_by_file_end": m["postictal_clipped"],
            "channels_missing": ";".join(m["missing"]), "renamed_duplicates": ";".join(m["renamed_duplicates"]),
            "extra_channels": ";".join(m["extras"]), "unsuffixed_T8-P8": ";".join(m["unsuffixed_T8_P8"])})
    cov = pd.DataFrame(cov_rows)
    cov.to_csv(os.path.join(out, "channel_coverage.csv"), index=False)
    cov_sum = (cov.pivot_table(index="channel", columns="rec_type", values="present", aggfunc="mean")
               .add_prefix("coverage_").reindex(CANONICAL).reset_index())
    cov_sum.to_csv(os.path.join(out, "channel_coverage_summary.csv"), index=False)
    pd.DataFrame(rec_rows).to_csv(os.path.join(out, "per_recording_summary.csv"), index=False)

    # ---- per-recording statistics, effect sizes, correlations ----------------
    print("\nComputing statistics, effect sizes and correlations ...")
    stat_frames, eff_frames, corr_by_rec = [], [], {}
    for f in sz_files:
        r = recs[f]
        stat_frames += per_segment_stats(r["feat"], r["seg"], f, "seizure", feat_names)
        f2 = r["feat"].reshape(len(r["feat"]), -1)
        for cname, code in CONTRASTS.items():
            fr = effect_rows(f2, r["seg"] == code, r["seg"] == SEG_INTER, cname, f, "seizure", f, feat_names)
            if fr is not None:
                eff_frames.append(fr)
        corr_by_rec[f] = spearman_per_feature(r["feat"], r["seg"] >= 0)
    onsets = [(f, on, off) for f in sz_files for on, off in smap[f]]
    for f in normal_files:
        r = recs[f]
        seg_norm = np.where(r["reason"] == 0, SEG_INTER, SEG_EXCL).astype(np.int8)
        stat_frames += per_segment_stats(r["feat"], seg_norm, f, "normal", feat_names)
        f2 = r["feat"].reshape(len(r["feat"]), -1)
        corr_by_rec[f] = spearman_per_feature(r["feat"], r["reason"] == 0)
        for src, on, off in onsets:
            if on > meta[f]["duration_s"]:
                continue
            masks, inter = pseudo_event_masks(r, on, off, cfg)
            expected_pre = (cfg.preictal_sec - cfg.win_sec) / hop + 1
            for cname, code in CONTRASTS.items():
                if code == SEG_PRE and masks[code].sum() < 0.5 * expected_pre:
                    continue
                fr = effect_rows(f2, masks[code], inter, cname, f, "normal_null", src, feat_names)
                if fr is not None:
                    eff_frames.append(fr)
    pd.concat(stat_frames).to_csv(os.path.join(out, "channel_feature_statistics.csv"), index=False)
    eff = pd.concat(eff_frames, ignore_index=True)
    eff.to_csv(os.path.join(out, "channel_effect_sizes.csv"), index=False)

    corr_cols = None
    def corr_df(corr_overall, per_feat):
        rows = []
        for i, a_ in enumerate(CANONICAL):
            for j, b_ in enumerate(CANONICAL):
                if j <= i:
                    continue
                row = {"channel_a": a_, "channel_b": b_, "mean_abs_spearman": corr_overall[i, j],
                       "shares_electrode": bool(set(electrodes(a_)) & set(electrodes(b_))),
                       "above_threshold": bool(corr_overall[i, j] >= a.corr_thr)}
                for k, fn in enumerate(feat_names):
                    row[f"{fn}_mean_abs_r"] = per_feat[k, i, j]
                rows.append(row)
        return pd.DataFrame(rows)

    def corr_for(recnames):
        arrs = [corr_by_rec[r] for r in recnames if r in corr_by_rec]
        per_feat = np.nanmean(np.abs(np.stack(arrs)), axis=0)
        return np.nanmean(per_feat, axis=0), per_feat

    results = {"mode": a.mode}
    caveats = [
        "Only 5 seizures: rankings are descriptive; a one- or two-seizure difference is not evidence.",
        "Exploratory results use all seizure files; they must not be reported as unbiased performance.",
        "Window-level autocorrelation: no p-values reported; use spread across recordings.",
        "Within-file interictal baseline is confounded by drift/sleep; the timing-matched null quantifies this.",
        "High-frequency features in frontal/temporal channels can reflect muscle/eye artefact.",
        "Whole-window labelling here differs from the centre-based soft labels used for training.",
        "Channel quality of the CHB-MIT bipolar montage does not transfer 1:1 to ADS1299 wiring "
        "(shared electrodes need multiple inputs); n_distinct_electrodes is reported per set.",
    ]

    # ================= exploratory ==============================================
    present_all = cov[cov.rec_type == "seizure"].groupby("channel").present.mean()
    eligible_all = [c for c in CANONICAL if present_all.get(c, 0) >= 1.0]
    agg_all = aggregate(eff, sz_files, normal_files, sz_files, a.min_effect)
    if a.mode in ("exploratory", "both"):
        rank = channel_scores(agg_all, PRIMARY, CANONICAL, a.top_k_features)
        for cn, tag in (("ictal_vs_inter", "ictal"), ("post_vs_inter", "post")):
            o = channel_scores(agg_all, cn, CANONICAL, a.top_k_features)[["channel", "score_top", "consistency_top"]]
            rank = rank.merge(o.rename(columns={"score_top": f"{tag}_score_top",
                                                "consistency_top": f"{tag}_consistency_top"}), on="channel", how="left")
        rank["coverage_seizure_files"] = rank.channel.map(present_all)
        rank["eligible"] = rank.channel.isin(eligible_all)
        rank = rank.sort_values(["score_top", "mean_abs_delta"], ascending=False).reset_index(drop=True)
        rank.insert(0, "rank", np.arange(1, len(rank) + 1))
        rank.to_csv(os.path.join(out, "channel_rankings.csv"), index=False)
        agg_all.to_csv(os.path.join(out, "channel_feature_aggregate.csv"), index=False)
        corr_all, per_feat_all = corr_for(sz_files + normal_files)
        corr_df(corr_all, per_feat_all).to_csv(os.path.join(out, "channel_correlations.csv"), index=False)
        cands = build_candidates(rank, corr_all, eligible_all, a.n_select, a.corr_thr)
        for name, chs in (("current_set_c_8ch", CHANNEL_SETS["c"]), ("current_set_a_5ch", CHANNEL_SETS["a"]),
                          ("current_set_b_5ch", CHANNEL_SETS["b"])):
            cands[name] = {"channels": list(chs), "description": "existing set in preprocess_chbmit.CHANNEL_SETS"}
        for name, c in cands.items():
            c.update(set_metrics(c["channels"], rank, corr_all, eligible_all))
            c["overlap_with_current_c"] = len(set(c["channels"]) & set(CHANNEL_SETS["c"]))
        with open(os.path.join(out, "channel_set_candidates.json"), "w") as f:
            json.dump({"analysis_mode": "EXPLORATORY (all seizure files; hypothesis generating, not unbiased)",
                       "n_select_max": a.n_select, "eligible_channels": eligible_all, "candidates": cands}, f, indent=2)
        results["exploratory"] = {"ranking_top10": rank.head(10)[["rank", "channel", "score_top", "consistency_top",
                                                                   "best_features"]].to_dict("records"),
                                  "candidates": cands}
        if not a.no_plots:
            plot_effect_heatmap(agg_all, feat_names, os.path.join(plot_dir, "effect_heatmap_pre_vs_inter.png"),
                                "EXPLORATORY: preictal vs interictal, mean Cliff's delta over seizure files")
            plot_effect_heatmap(agg_all, feat_names, os.path.join(plot_dir, "effect_heatmap_ictal_vs_inter.png"),
                                "EXPLORATORY: ictal vs interictal", "ictal_vs_inter")
            plot_per_seizure(agg_all, feat_names, os.path.join(plot_dir, "per_seizure_heatmaps_pre_vs_inter.png"),
                             "Per-seizure preictal-vs-interictal Cliff's delta (EXPLORATORY)")
            plot_ranking(rank, os.path.join(plot_dir, "channel_ranking.png"), "EXPLORATORY channel ranking")
            plot_task_bars(rank, plot_dir, os.path.basename(os.path.normpath(a.patient_dir)))
            plot_corr(corr_all, None, os.path.join(plot_dir, "channel_correlation_heatmap.png"),
                      "Channel redundancy")
            top = [c for c in rank.channel if c in eligible_all][:8]
            plot_distributions(recs, sz_files, feat_names, top, os.path.join(plot_dir, "distributions"))

    # ================= fold-safe ================================================
    fold_rows, freq_rows = [], []
    if a.mode in ("fold_safe", "both"):
        if folds is None:
            folds = load_folds(None, universe, smap)
        sz_set, nm_set = set(sz_files), set(normal_files)
        print(f"\nFold-safe selection over {len(folds)} folds ...")
        for fo in folds:
            tr_sz = [f for f in fo["train"] if f in sz_set]
            tr_nm = [f for f in fo["train"] if f in nm_set]
            if len(tr_sz) < 2:
                print(f"[WARNING] fold {fo['id']}: only {len(tr_sz)} training seizure files; skipped")
                continue
            if not tr_nm:
                print(f"[WARNING] fold {fo['id']}: no seizure-free TRAIN files analysed -> no null for this fold")
            leak = (set(tr_sz) | set(tr_nm)) & (set(fo["val"]) | set(fo["test"]))
            assert not leak, f"LEAKAGE: fold {fo['id']} ranking files overlap val/test: {leak}"
            ag = aggregate(eff, tr_sz, tr_nm, tr_sz, a.min_effect)
            rk = channel_scores(ag, PRIMARY, CANONICAL, a.top_k_features)
            pres = cov[(cov.rec_type == "seizure") & cov.recording.isin(tr_sz)].groupby("channel").present.mean()
            elig = [c for c in CANONICAL if pres.get(c, 0) >= 1.0]
            rk = rk.sort_values(["score_top", "mean_abs_delta"], ascending=False).reset_index(drop=True)
            cm, _ = corr_for(tr_sz + tr_nm)
            sets = build_candidates(rk, cm, elig, a.n_select, a.corr_thr)
            for mname, sinfo in sets.items():
                chs = sinfo["channels"]
                hc = heldout_check(ag, eff, fo["test_seizure_file"], chs, a.top_k_features)
                sm = set_metrics(chs, rk, cm, elig)
                for pos, ch in enumerate(chs, 1):
                    r_ = rk[rk.channel == ch].iloc[0]
                    fold_rows.append({
                        "fold": fo["id"], "heldout_test_seizure_file": fo["test_seizure_file"],
                        "validation_files_NOT_used": ";".join(fo["val"]),
                        "train_seizure_files_used": ";".join(tr_sz), "train_normal_files_used": ";".join(tr_nm),
                        "method": mname, "position": pos, "channel": ch, "score_top": r_.score_top,
                        "consistency_top": r_.consistency_top, "best_features": r_.best_features,
                        "set_channels": ";".join(chs), "set_n_distinct_electrodes": sm["n_distinct_electrodes"],
                        "set_mean_pairwise_abs_r": sm["mean_pairwise_abs_r"], **hc})
                    freq_rows.append({"method": mname, "channel": ch, "fold": fo["id"]})
        fs_df = pd.DataFrame(fold_rows)
        fs_df.to_csv(os.path.join(out, "fold_safe_channel_selection.csv"), index=False)
        fr_df = (pd.DataFrame(freq_rows).groupby(["method", "channel"]).fold.nunique()
                 .rename("n_folds_selected").reset_index()
                 .sort_values(["method", "n_folds_selected"], ascending=[True, False]))
        fr_df["n_folds_total"] = len(folds)
        fr_df.to_csv(os.path.join(out, "fold_safe_selection_frequency.csv"), index=False)
        per_fold_sets = {}
        for (fid, m), g in fs_df.groupby(["fold", "method"]):
            per_fold_sets.setdefault(int(fid), {})[m] = g.sort_values("position").channel.tolist()
        with open(os.path.join(out, "fold_safe_candidate_sets.json"), "w") as f:
            json.dump({"analysis_mode": "FOLD-SAFE (each fold's sets built from that fold's TRAIN files only)",
                       "folds": per_fold_sets}, f, indent=2)
        results["fold_safe"] = {"selection_frequency": fr_df.to_dict("records"), "per_fold_sets": per_fold_sets}
        if not a.no_plots and len(fr_df):
            plot_selection_freq(fr_df, os.path.join(plot_dir, "fold_safe_selection_frequency.png"))

    # ================= summary json / report / readme ===========================
    when = time.strftime("%Y-%m-%d %H:%M")
    summary_json = {
        "script_version": SCRIPT_VERSION, "generated": when, "patient": patient, "config": asdict(cfg),
        "cli": vars(a), "seizure_files": sz_files, "normal_files": normal_files,
        "seizures": {f: smap[f] for f in sz_files}, "eligible_channels_all_seizure_files": eligible_all,
        "channels_missing_somewhere": {f: meta[f]["missing"] for f in sz_files + normal_files if meta[f]["missing"]},
        "renamed_duplicates_present_in": {f: meta[f]["renamed_duplicates"] for f in sz_files + normal_files
                                          if meta[f]["renamed_duplicates"]},
        "results": results, "caveats": caveats, "runtime_s": time.time() - t_all}
    with open(os.path.join(out, "channel_analysis_summary.json"), "w") as f:
        json.dump(summary_json, f, indent=2, default=str)

    rep = [f"# Channel analysis report: {patient}\n",
           f"Generated {when}. Window {cfg.win_sec:g} s / hop {hop:g} s, feature set {cfg.feature_set}, "
           f"pre-ictal {cfg.preictal_sec / 60:g} min, post-ictal {cfg.postictal_sec / 60:g} min.\n",
           "## 1. Recordings used\n", md_table(pd.DataFrame(rec_rows)[
               ["recording", "rec_type", "duration_s", "n_win_interictal", "n_win_preictal", "n_win_ictal",
                "n_win_postictal", "excluded_straddles_zone_boundary", "excluded_neighbour_file_zone",
                "channels_missing", "renamed_duplicates"]]),
           "## 2. Channel coverage / duplicates\n", md_table(cov_sum)]
    if a.mode in ("exploratory", "both"):
        rep += ["## 3. EXPLORATORY channel ranking (all seizure files; NOT unbiased)\n",
                md_table(rank[["rank", "channel", "score_top", "consistency_top", "mean_abs_delta",
                               "n_features_exceeding_null", "best_features", "ictal_score_top", "eligible"]]),
                "## 4. Per-seizure consistency (mean over each channel's best features of sign-aligned "
                "Cliff's delta; + = same direction as the aggregate)\n",
                md_table(per_seizure_table(agg_all, rank, sz_files, a.top_k_features)),
                "## 5. Candidate channel sets (EXPLORATORY)\n"]
        crows = [{"set": n, "channels": ", ".join(c["channels"]), "n_electrodes": c["n_distinct_electrodes"],
                  "mean_score_top": c["mean_score_top"], "mean_consistency": c["mean_consistency_top"],
                  "n_ch_above_null": c["n_channels_with_features_above_null"], "mean_pair_|r|": c["mean_pairwise_abs_r"], "max_pair_|r|": c["max_pairwise_abs_r"],
                  "overlap_with_set_c": c["overlap_with_current_c"]} for n, c in cands.items()]
        rep.append(md_table(pd.DataFrame(crows)))
    if a.mode in ("fold_safe", "both") and fold_rows:
        rep += ["## 6. FOLD-SAFE selection frequency (sets built from each fold's TRAIN files only)\n",
                md_table(fr_df)]
        hs = (fs_df.groupby(["method", "fold"])[["heldout_sign_agree", "heldout_mean_aligned_delta",
                                                  "heldout_allch_sign_agree", "heldout_allch_mean_aligned_delta"]]
              .first().reset_index())
        rep += ["## 7. Descriptive transfer check on the held-out seizure\n"
                "heldout_sign_agree = fraction of the selected channels' training-best features whose held-out delta has "
                "the same sign as in training; *_allch_* is the same statistic over ALL channels (reference). "
                "A selected set that is not better than the all-channel reference does not transfer.\n",
                md_table(hs)]
    rep += ["## Caveats\n"] + [f"- {c}" for c in caveats] + [""]
    with open(os.path.join(out, "channel_analysis_report.md"), "w") as f:
        f.write("\n".join(rep))
    with open(os.path.join(out, "README.md"), "w") as f:
        f.write(README_TEXT.format(
            patient=patient, ver=SCRIPT_VERSION, when=when, n_sz=len(sz_files), sz=", ".join(sz_files),
            n_nm=len(normal_files), nm=", ".join(normal_files), win=cfg.win_sec, hop=hop, fs=cfg.feature_set,
            nf=len(feat_names), sfreq=cfg.sfreq, pre=cfg.preictal_sec / 60, post=cfg.postictal_sec / 60,
            skip=cfg.skip_start_sec, guard=cfg.guard_sec, nsel=a.n_select))
    print(f"\nDONE in {(time.time() - t_all) / 60:.1f} min. Outputs in {out}")
    print(f"  start with: {os.path.join(out, 'channel_analysis_report.md')}")


if __name__ == "__main__":
    main()
