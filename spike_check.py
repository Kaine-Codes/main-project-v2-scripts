"""
spike_check.py -- plan A: do spikes come more often / closer together before seizures? (analysis only, no training)

Per EDF: the 8 model channels (set c), same causal 0.5-80 Hz filter as training, then a simple spike detector per
channel: a sharp peak (either polarity) higher than K x the channel's robust std (MAD), 20-200 ms wide.
Per 10 s block it stores spikes per channel; per minute it stores spike count and the gaps between spikes.
Segments use the training definitions: preictal = 20 min before onset, postictal = 10 min after offset,
interictal = everything else (first 30 s of each file skipped for filter warm-up).

  python -X utf8 spike_check.py --patients chb08 chb10 --out_dir spike_check_out

shortcut: amplitude/width detector, no expert-marked spikes; muscle and eye artefacts also count as spikes.
"""
import argparse
import glob
import os
from multiprocessing import Pool

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd
from scipy.signal import find_peaks

import preprocess_chbmit as P

DATA = r"D:\main_project\ic_project\ecg_data_folder"
K = 5.0          # spike height in robust std
SKIP = 30        # s
BLOCK = 10       # s, for the ">2.5 spikes/s for 10 s" seizure rule (ACNS: > 25 discharges in 10 s)


def detect(x, fs):
    sigma = np.median(np.abs(x)) / 0.6745
    kw = dict(height=K * sigma, width=(0.02 * fs, 0.2 * fs), distance=int(0.07 * fs))
    t = np.concatenate([find_peaks(x, **kw)[0], find_peaks(-x, **kw)[0]])
    return np.unique(t) / fs


def process(job):
    patient, edf = job
    fs = P.TARGET_SFREQ
    chs = P.get_channels("c")
    raw = mne.io.read_raw_edf(edf, preload=False, verbose="ERROR")
    raw.pick(chs); raw.reorder_channels(chs); raw.load_data(verbose="ERROR")
    if raw.info["sfreq"] != fs:
        raw.resample(fs, verbose="ERROR")
    x = P.filter_data(raw, "causal_iir")
    dur = x.shape[1] / fs
    sz = P.parse_seizure_summary(os.path.join(DATA, patient, f"{patient}-summary.txt"), os.path.basename(edf))

    def seg(t0, t1):
        for on, off in sz:
            if t0 < off and t1 > on: return "ictal"
        for on, off in sz:
            if t0 < off + P.POSTICTAL_SEC and t1 > off: return "postictal"
        for on, off in sz:
            if t1 > on - P.PREICTAL_SEC and t0 < on:
                return "preictal_20-10" if t0 < on - 600 else "preictal_10-0"
        return "interictal"

    spikes = [detect(x[c, int(SKIP * fs):], fs) + SKIP for c in range(len(chs))]
    rows, blocks = [], []
    for t0 in np.arange(SKIP, dur - 60, 60):
        cnt, gaps = 0, []
        for s in spikes:
            m = s[(s >= t0) & (s < t0 + 60)]
            cnt += len(m); gaps += list(np.diff(m))
        rows.append(dict(patient=patient, file=os.path.basename(edf), t0=t0, segment=seg(t0, t0 + 60),
                         spikes_per_min=cnt / len(chs), median_gap_s=np.median(gaps) if gaps else np.nan,
                         rel_onset_min=min(((t0 - on) / 60 for on, _ in sz), key=abs, default=np.nan)))
    for t0 in np.arange(SKIP, dur - BLOCK, BLOCK):
        mx = max(((s >= t0) & (s < t0 + BLOCK)).sum() for s in spikes)
        blocks.append(dict(patient=patient, file=os.path.basename(edf), t0=t0, segment=seg(t0, t0 + BLOCK),
                           max_ch_spikes=mx))
    print(f"  {os.path.basename(edf)}: {dur / 3600:.1f} h, {len(sz)} seizure(s)", flush=True)
    return rows, blocks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--patients", nargs="+", default=["chb08", "chb10"])
    ap.add_argument("--out_dir", default="spike_check_out")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    jobs = [(p, f) for p in a.patients for f in sorted(glob.glob(os.path.join(DATA, p, "*.edf")))]
    with Pool(a.workers) as pool:
        res = pool.map(process, jobs)
    mins = pd.DataFrame([r for rs, _ in res for r in rs])
    blk = pd.DataFrame([b for _, bs in res for b in bs])
    mins.to_csv(os.path.join(a.out_dir, "spikes_per_minute.csv"), index=False)
    blk.to_csv(os.path.join(a.out_dir, "spikes_per_10s.csv"), index=False)

    order = ["interictal", "preictal_20-10", "preictal_10-0", "ictal", "postictal"]
    summ = mins.groupby(["patient", "segment"]).agg(minutes=("t0", "size"), spikes_per_min=("spikes_per_min", "median"),
                                                   median_gap_s=("median_gap_s", "median")).reset_index()
    print(summ.to_string(index=False))
    summ.to_csv(os.path.join(a.out_dir, "segment_summary.csv"), index=False)

    # Plot 1: box plots per segment
    fig, ax = plt.subplots(2, len(a.patients), figsize=(6 * len(a.patients), 8), squeeze=False)
    for j, p in enumerate(a.patients):
        d = mins[mins.patient == p]
        for i, (col, lab) in enumerate((("spikes_per_min", "spikes per minute (mean of 8 ch)"),
                                        ("median_gap_s", "median gap between spikes (s)"))):
            ax[i, j].boxplot([d[d.segment == s][col].dropna() for s in order], showfliers=False)
            ax[i, j].set_xticks(range(1, 6), order, rotation=20, fontsize=8)
            ax[i, j].set_title(f"{p}: {lab}", fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(a.out_dir, "fig_spikes_by_segment.png"), dpi=130); plt.close(fig)

    # Plot 2: spike rate around each seizure onset
    fig, ax = plt.subplots(1, len(a.patients), figsize=(7 * len(a.patients), 4), squeeze=False)
    for j, p in enumerate(a.patients):
        d = mins[(mins.patient == p) & mins.rel_onset_min.between(-60, 20)]
        for f, g in d.groupby("file"):
            ax[0, j].plot(g.rel_onset_min, g.spikes_per_min, lw=1, label=f)
        ax[0, j].axvspan(-20, 0, color="orange", alpha=0.15, label="preictal (20 min)")
        ax[0, j].axvline(0, color="red", lw=1)
        ax[0, j].set_xlabel("minutes from seizure onset"); ax[0, j].set_ylabel("spikes per minute")
        ax[0, j].set_title(f"{p}: spike rate around each seizure", fontsize=10); ax[0, j].legend(fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(a.out_dir, "fig_spikes_around_onset.png"), dpi=130); plt.close(fig)

    # Plan C check: ">25 spikes in 10 s on any channel" as a seizure rule
    blk["flag"] = blk.max_ch_spikes > 25
    for p in a.patients:
        b = blk[blk.patient == p]
        hrs = (b.segment != "ictal").sum() * BLOCK / 3600
        hit = b[b.segment == "ictal"].groupby("file").flag.any()
        fa = b[(b.segment == "interictal") & b.flag]
        print(f"{p} rule >25 spikes/10 s: seizures flagged {hit.sum()}/{len(hit)}, "
              f"flagged non-seizure 10 s blocks {len(fa)} ({len(fa) / max(hrs, 1e-9):.1f} per hour)")


if __name__ == "__main__":
    main()
