"""
=============================================================
channel_analysis.py  --  per-channel feature evolution for ONE EDF
=============================================================

Looks at how every EEG channel's features change across
interictal -> preictal -> ictal -> postictal in a single recording
(originally chb08_05.edf), to help choose which channels to keep.

WHAT CHANGED vs. the old version (timing / consistency fixes)
-------------------------------------------------------------
The old script had drifted away from the training pipeline:

  * docstring said "1 s windows, 0.5 s step" but the code ran 4 s / 2 s
  * segments were 10 min pre / 20 min post (pipeline: 20 / 10 min)
  * filtfilt zero-phase 0.5-45 Hz (pipeline: causal 0.5-80 Hz + 60 Hz notch)
  * "Alpha_Theta" was the INVERSE of the pipeline's theta_alpha_ratio, and
    HFD / Hjorth / band powers were re-implemented separately
  * seizure times and FILE_DURATION were hard-coded for chb08_05

Now EVERYTHING is imported from preprocess_chbmit.py (filter chain, window
length / hop, window slicing, feature definitions, pre/post-ictal durations),
so the analysis cannot silently disagree with the model again. The window
length is encoded in the output file name (chb08_05_features_4s.xlsx), which
is the name heatmap_gen.py expects.

Segments (seconds from file start):
    interictal : --interictal_start .. +--interictal_min   (default 60 s .. +10 min)
    preictal   : onset - preictal  .. onset                (default 20 min)
    ictal      : onset .. offset
    postictal  : offset .. offset + postictal              (default 10 min, clipped to file end)
A window belongs to a segment only if it lies entirely inside it.

Usage:
    python channel_analysis.py --edf "CHB DATASET/chb08/chb08_05.edf" \
        --summary "CHB DATASET/chb08/chb08-summary.txt" --outdir output
    # or give the seizure explicitly:
    python channel_analysis.py --edf chb08_05.edf --seizure_start 2856 --seizure_end 3046

Outputs (in --outdir):
    <stem>_features_<win>s.xlsx      Features_Long, Summary_Stats, one sheet per feature
    plots_<win>s/<feature>.png

Requirements: pip install mne numpy pandas scipy matplotlib openpyxl
"""

import argparse
import os
import warnings

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from preprocess_chbmit import (
    causal_filter, extract_window_features, segment_windows,
    parse_seizure_summary,
    FEATURE_SETS, DEFAULT_FEATURE_SET,
    WINDOW_SEC, DEFAULT_OVERLAP, PREICTAL_SEC, POSTICTAL_SEC,
)

warnings.filterwarnings("ignore")


# =============================================================
# 23 CHANNELS
# =============================================================
# The chb08 EDFs contain TWO channels called "T8-P8" (EDF channels 15 and 23).
# MNE renames them "T8-P8-0" and "T8-P8-1", so we use those names here --
# the same names preprocess_chbmit.CHANNEL_SETS['b'] uses.

CHANNELS = [
    "FP1-F7", "F7-T7", "T7-P7", "P7-O1",
    "FP1-F3", "F3-C3", "C3-P3", "P3-O1",
    "FP2-F4", "F4-C4", "C4-P4", "P4-O2",
    "FP2-F8", "F8-T8", "T8-P8-0", "P8-O2",
    "FZ-CZ", "CZ-PZ",
    "P7-T7", "T7-FT9", "FT9-FT10", "FT10-T8", "T8-P8-1",
]

SEGMENT_COLORS = {
    "interictal": "#9e9e9e",
    "preictal": "#ff9800",
    "ictal": "#e53935",
    "postictal": "#1e88e5",
}
SEGMENT_ORDER = ["interictal", "preictal", "ictal", "postictal"]

META_COLS = ["segment", "time_s", "time_rel_onset_s", "channel"]


# =============================================================
# SIGNAL LOADING
# =============================================================

def load_edf_channels(edf_path, channel_names):
    """Load the requested channels with MNE. Returns (data_uV, names, fs)."""
    import mne

    raw = mne.io.read_raw_edf(edf_path, preload=True, verbose=False)
    all_names = raw.ch_names
    upper = [n.strip().upper() for n in all_names]

    picked_idx = []
    for name in channel_names:
        try:
            picked_idx.append(upper.index(name.strip().upper()))
        except ValueError:
            raise ValueError(
                f"Channel '{name}' not found in EDF. Available: {all_names}"
            )

    data = raw.get_data(picks=picked_idx) * 1e6        # volts -> microvolts
    fs = float(raw.info["sfreq"])
    return data, list(channel_names), fs


# =============================================================
# SEGMENTS
# =============================================================

def get_segments(onset, offset, duration, preictal_sec, postictal_sec,
                 interictal_start, interictal_sec):
    """segment name -> (t_start, t_end) in seconds, clipped to the file."""
    segs = {
        "interictal": (interictal_start, interictal_start + interictal_sec),
        "preictal": (max(0.0, onset - preictal_sec), onset),
        "ictal": (onset, offset),
        "postictal": (offset, min(offset + postictal_sec, duration)),
    }

    if onset - preictal_sec < 0:
        print(f"[WARNING] preictal window ({preictal_sec/60:.0f} min) starts before "
              f"t=0; clipped to {segs['preictal'][1] - segs['preictal'][0]:.0f} s.")

    # The interictal baseline must not run into the preictal segment.
    if segs["interictal"][1] > segs["preictal"][0]:
        new_end = segs["preictal"][0]
        print(f"[WARNING] interictal baseline overlaps preictal; truncating it to "
              f"{interictal_start:.0f}-{new_end:.0f} s.")
        segs["interictal"] = (interictal_start, new_end)

    if offset + postictal_sec > duration:
        print(f"[WARNING] postictal clipped by end of file: "
              f"{segs['postictal'][1] - segs['postictal'][0]:.0f} s available of "
              f"{postictal_sec:.0f} s requested.")
    return segs


# =============================================================
# FEATURE EXTRACTION
# =============================================================

def process_file(edf_path, onset, offset, win_sec, overlap, feature_set,
                 preictal_sec, postictal_sec, interictal_start, interictal_sec):
    feat_names = FEATURE_SETS[feature_set]
    step_sec = win_sec * (1 - overlap)

    print("=" * 70)
    print(f"CHANNEL ANALYSIS: {os.path.basename(edf_path)}")
    print("=" * 70)
    print(f"  window = {win_sec:g} s, hop = {step_sec:g} s (overlap {overlap:.0%})")
    print(f"  features ({len(feat_names)}): {feat_names}")

    data, ch_names, fs = load_edf_channels(edf_path, CHANNELS)
    n_ch, n_samples = data.shape
    duration = n_samples / fs
    print(f"  loaded {n_ch} channels, {n_samples} samples @ {fs:g} Hz "
          f"({duration:.1f} s)")

    # Same causal chain as the training pipeline.
    print("  filtering: causal Butterworth 0.5-80 Hz + 60 Hz notch "
          "(preprocess_chbmit.causal_filter)")
    filtered = causal_filter(data, fs)

    segments = get_segments(onset, offset, duration, preictal_sec, postictal_sec,
                            interictal_start, interictal_sec)
    print("\n  Segments:")
    for name in SEGMENT_ORDER:
        t0, t1 = segments[name]
        print(f"    {name:<11}: {t0:7.1f}s - {t1:7.1f}s  ({(t1 - t0) / 60:.2f} min)")

    rows = []
    for seg_name in SEGMENT_ORDER:
        t0, t1 = segments[seg_name]
        s0, s1 = int(round(t0 * fs)), min(int(round(t1 * fs)), n_samples)
        if (s1 - s0) < int(round(win_sec * fs)):
            print(f"  [WARNING] segment '{seg_name}' shorter than one window; skipped.")
            continue

        # Same slicing code the pipeline uses -> identical window/hop definitions.
        windows, w_times = segment_windows(
            filtered[:, s0:s1], sfreq=fs, window_sec=win_sec, overlap=overlap)
        w_times = w_times + t0
        print(f"\n  {seg_name}: {len(windows)} windows x {n_ch} channels")

        for wi in range(len(windows)):
            for ci, ch in enumerate(ch_names):
                vals = extract_window_features(
                    windows[wi, ci][None, :], sfreq=fs, feature_set=feature_set)
                row = {
                    "segment": seg_name,
                    "time_s": float(w_times[wi]),                  # window START
                    "time_rel_onset_s": float(w_times[wi] - onset),
                    "channel": ch,
                }
                row.update(dict(zip(feat_names, vals.tolist())))
                rows.append(row)
            if (wi + 1) % 100 == 0 or wi + 1 == len(windows):
                print(f"    {wi + 1}/{len(windows)} windows", end="\r")
        print()

    df = pd.DataFrame(rows)
    print(f"\n  Feature extraction complete: {len(df):,} rows, "
          f"{df['channel'].nunique()} channels, {len(feat_names)} features")
    return df, segments, feat_names


# =============================================================
# PLOTTING
# =============================================================

def plot_feature_evolution(df, feature, outpath, title_stem, win_tag):
    """One figure per feature; segments concatenated on a sequential x axis
    (avoids the big empty gap between interictal and preictal)."""
    fig, ax = plt.subplots(figsize=(15, 6))
    df = df.copy()
    df["segment"] = pd.Categorical(df["segment"], categories=SEGMENT_ORDER, ordered=True)
    df = df.sort_values(["segment", "time_s"])

    uniq = (df[["segment", "time_s"]].drop_duplicates()
            .sort_values(["segment", "time_s"]).reset_index(drop=True))
    uniq["seq_idx"] = np.arange(len(uniq))
    df = df.merge(uniq, on=["segment", "time_s"], how="left")

    bounds = uniq.groupby("segment", observed=True)["seq_idx"].agg(["min", "max"])
    for seg in SEGMENT_ORDER:
        if seg not in bounds.index:
            continue
        lo, hi = bounds.loc[seg, "min"], bounds.loc[seg, "max"]
        ax.axvspan(lo - 0.5, hi + 0.5, color=SEGMENT_COLORS[seg], alpha=0.12, lw=0)
        ax.text((lo + hi) / 2, 1.02, seg, transform=ax.get_xaxis_transform(),
                ha="center", va="bottom", fontsize=9,
                color=SEGMENT_COLORS[seg], fontweight="bold")

    for ch in dict.fromkeys(df["channel"].tolist()):
        sub = df[df["channel"] == ch].sort_values("seq_idx")
        ax.plot(sub["seq_idx"], sub[feature], label=ch, linewidth=0.8, alpha=0.75)

    ax.set_title(f"{feature} - evolution across interictal / preictal / ictal / "
                 f"postictal\n{title_stem}  ({win_tag} windows)", pad=24)
    ax.set_xlabel("Window index (sequential, segments concatenated)")
    ax.set_ylabel(feature)
    ax.legend(loc="upper right", fontsize=6, ncol=3)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(outpath, dpi=130)
    plt.close(fig)


# =============================================================
# EXCEL OUTPUT
# =============================================================

def write_excel(df, feat_names, plot_paths, outpath):
    print("\nCreating Excel workbook...")

    summary = (df.groupby(["segment", "channel"], observed=True)[feat_names]
                 .agg(["mean", "std"]))
    summary.columns = [f"{f}_{stat}" for f, stat in summary.columns]
    summary = summary.reset_index()
    summary["segment"] = pd.Categorical(summary["segment"], categories=SEGMENT_ORDER,
                                        ordered=True)
    summary = summary.sort_values(["segment", "channel"])

    with pd.ExcelWriter(outpath, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Features_Long", index=False)
        summary.to_excel(writer, sheet_name="Summary_Stats", index=False)
        for feature in feat_names:
            pivot = df.pivot_table(index=["segment", "time_s"], columns="channel",
                                   values=feature, observed=True).reset_index()
            pivot["segment"] = pd.Categorical(pivot["segment"], categories=SEGMENT_ORDER,
                                              ordered=True)
            pivot = pivot.sort_values(["segment", "time_s"])
            pivot.to_excel(writer, sheet_name=feature[:31], index=False)

    from openpyxl import load_workbook
    from openpyxl.drawing.image import Image as XLImage

    wb = load_workbook(outpath)
    for feature in feat_names:
        sheet = feature[:31]
        if sheet in wb.sheetnames and feature in plot_paths:
            img = XLImage(plot_paths[feature])
            img.anchor = "L2"
            wb[sheet].add_image(img)
    wb.save(outpath)
    print(f"Excel workbook saved: {outpath}")


# =============================================================
# MAIN
# =============================================================

def main():
    ap = argparse.ArgumentParser(
        description="Per-channel feature evolution for one CHB-MIT EDF "
                    "(shares signal chain + timing config with the training pipeline).")
    ap.add_argument("--edf", required=True, help="Path to the .edf file")
    ap.add_argument("--summary", default=None,
                    help="CHB-MIT *-summary.txt; seizure onset/offset are read from it "
                         "(the file must contain exactly the seizure to analyse)")
    ap.add_argument("--seizure_start", type=float, default=None,
                    help="Seizure onset (s). Used when --summary is not given.")
    ap.add_argument("--seizure_end", type=float, default=None,
                    help="Seizure offset (s). Used when --summary is not given.")
    ap.add_argument("--outdir", default="./output")
    ap.add_argument("--win_sec", type=float, default=WINDOW_SEC,
                    help=f"Window length in s (default {WINDOW_SEC:g}, = pipeline)")
    ap.add_argument("--overlap", type=float, default=DEFAULT_OVERLAP,
                    help=f"Window overlap fraction (default {DEFAULT_OVERLAP}, = pipeline)")
    ap.add_argument("--feature_set", default=DEFAULT_FEATURE_SET,
                    choices=list(FEATURE_SETS.keys()),
                    help=f"Pipeline feature set (default {DEFAULT_FEATURE_SET})")
    ap.add_argument("--preictal_min", type=float, default=PREICTAL_SEC / 60,
                    help=f"Preictal minutes (default {PREICTAL_SEC/60:g}, = pipeline)")
    ap.add_argument("--postictal_min", type=float, default=POSTICTAL_SEC / 60,
                    help=f"Postictal minutes (default {POSTICTAL_SEC/60:g}, = pipeline)")
    ap.add_argument("--interictal_start", type=float, default=60.0)
    ap.add_argument("--interictal_min", type=float, default=10.0)
    args = ap.parse_args()

    # ---- seizure times ---------------------------------------------------
    if args.summary:
        szs = parse_seizure_summary(args.summary, os.path.basename(args.edf))
        if not szs:
            ap.error(f"No seizure listed for {os.path.basename(args.edf)} in {args.summary}")
        if len(szs) > 1:
            print(f"[WARNING] {len(szs)} seizures in this file; analysing the first "
                  f"({szs[0][0]:.0f}-{szs[0][1]:.0f} s).")
        onset, offset = szs[0]
    elif args.seizure_start is not None and args.seizure_end is not None:
        onset, offset = args.seizure_start, args.seizure_end
    else:
        ap.error("Give either --summary or both --seizure_start and --seizure_end.")

    stem = os.path.splitext(os.path.basename(args.edf))[0]
    win_tag = f"{args.win_sec:g}s"
    os.makedirs(args.outdir, exist_ok=True)
    plot_dir = os.path.join(args.outdir, f"plots_{win_tag}")
    os.makedirs(plot_dir, exist_ok=True)

    df, segments, feat_names = process_file(
        args.edf, onset, offset, args.win_sec, args.overlap, args.feature_set,
        args.preictal_min * 60, args.postictal_min * 60,
        args.interictal_start, args.interictal_min * 60,
    )

    print("\nGenerating feature plots...")
    plot_paths = {}
    for feature in feat_names:
        out = os.path.join(plot_dir, f"{feature}.png")
        plot_feature_evolution(df, feature, out, stem, win_tag)
        plot_paths[feature] = out
        print(f"  {out}")

    xlsx_path = os.path.join(args.outdir, f"{stem}_features_{win_tag}.xlsx")
    write_excel(df, feat_names, plot_paths, xlsx_path)

    print("\nDONE")
    print(f"  workbook : {xlsx_path}")
    print(f"  plots    : {plot_dir}")
    print(f"  next     : python heatmap_gen.py \"{xlsx_path}\"")


    
if __name__ == "__main__":
    main()