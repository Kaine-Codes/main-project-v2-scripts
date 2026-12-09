"""
collect_channels.py  --  which channels are dominant, per patient, on one graph (one colour per patient)

Reads the output folders of channel_analysis_multi.py (one per patient, exploratory mode) and draws:
  panel 1  preictal vs interictal channel score (score_top)        -- one line per patient
  panel 2  ictal vs interictal channel score (ictal_score_top)     -- one line per patient
  panel 3  in how many patients each channel is in the top 8 (preictal and ictal)
Channels are ordered left to right by their mean ictal score over patients; channel set c (the 8 used for
training) is marked in orange on the x axis. Legend = patient: N seizures in M seizure files.

Score = how much a channel's features differ between the segment and interictal EEG, consistently over the
patient's seizures, minus what time-of-recording alone produces (timing-matched null). 0 = no effect.
Exploratory: it uses all seizures of a patient, so do not pick the training channel set from it and then
report results on the same seizures.

Usage (run channel_analysis_multi.py per patient first):
  python channel_analysis_multi.py --patient_dir ".../chb05" --outdir channel_analysis_out/chb05 --mode exploratory --n_jobs 2
  python collect_channels.py channel_analysis_out/chb05 channel_analysis_out/chb06 ... --out_dir channel_analysis_out/all_patients
Outputs: fig_channels_all_patients.png, channels_all_patients.csv, README.md
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SET_C = ["FT10-T8", "T7-FT9", "T8-P8-0", "T7-P7", "F8-T8", "P8-O2", "FP1-F7", "F4-C4"]  # preprocess_chbmit set c
TOP_N = 8


def load(d):
    rank = pd.read_csv(os.path.join(d, "channel_rankings.csv"))
    meta = json.load(open(os.path.join(d, "channel_analysis_summary.json")))
    n_sz = sum(len(v) for v in meta["seizures"].values())
    label = f"{meta['patient']}: {n_sz} seizures in {len(meta['seizure_files'])} files"
    return meta["patient"], label, rank.set_index("channel")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dirs", nargs="+", help="channel_analysis_multi.py output folders, one per patient")
    ap.add_argument("--out_dir", default="channel_analysis_out/all_patients")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)

    runs = [load(d) for d in a.dirs]
    pre = pd.DataFrame({p: r["score_top"] for p, _, r in runs})
    ict = pd.DataFrame({p: r["ictal_score_top"] for p, _, r in runs})
    order = ict.mean(axis=1).sort_values(ascending=False).index.tolist()
    pre, ict = pre.reindex(order), ict.reindex(order)
    top_pre = (pre.rank(ascending=False) <= TOP_N).sum(axis=1)
    top_ict = (ict.rank(ascending=False) <= TOP_N).sum(axis=1)

    x = np.arange(len(order))
    colors = plt.get_cmap("tab10").colors
    fig, axs = plt.subplots(3, 1, figsize=(max(12, 0.55 * len(order)), 12), sharex=True)
    for ax, M, title in ((axs[0], pre, "preictal vs interictal: channel score"),
                         (axs[1], ict, "ictal vs interictal: channel score")):
        for i, (p, label, _) in enumerate(runs):
            ax.plot(x, M[p].values, "-o", color=colors[i % len(colors)], lw=1.5, ms=4, label=label)
        ax.set_title(title, loc="left", fontsize=10)
        ax.set_ylabel("score (0 = no effect)")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7.5, frameon=False, ncol=2)
    w = 0.38
    axs[2].bar(x - w / 2, top_pre.values, w, label="preictal top 8", color="#257de0")
    axs[2].bar(x + w / 2, top_ict.values, w, label="ictal top 8", color="#f47230")
    axs[2].set_title(f"in how many of {len(runs)} patients the channel is in the top {TOP_N}", loc="left", fontsize=10)
    axs[2].set_ylabel("patients"); axs[2].set_yticks(range(len(runs) + 1)); axs[2].grid(alpha=0.3, axis="y")
    axs[2].legend(fontsize=8, frameon=False)
    axs[2].set_xticks(x)
    axs[2].set_xticklabels(order, rotation=60, ha="right", fontsize=8)
    for t in axs[2].get_xticklabels():
        if t.get_text() in SET_C:
            t.set_color("#f47230"); t.set_fontweight("bold")
    fig.suptitle("Dominant channels per patient (exploratory; orange labels = channel set c)", x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(os.path.join(a.out_dir, "fig_channels_all_patients.png"), dpi=130, facecolor="white")
    plt.close(fig)

    table = pd.concat([pre.add_prefix("pre_"), ict.add_prefix("ictal_")], axis=1)
    table["n_patients_top8_pre"], table["n_patients_top8_ictal"] = top_pre, top_ict
    table["in_set_c"] = table.index.isin(SET_C)
    table.index.name = "channel"
    table.to_csv(os.path.join(a.out_dir, "channels_all_patients.csv"))
    L = ["# Dominant channels across patients", "", "![channels](fig_channels_all_patients.png)", "",
         "Patients: " + "; ".join(label for _, label, _ in runs), "",
         f"| channel | set c | patients top {TOP_N} (preictal) | patients top {TOP_N} (ictal) |", "|---|---|---|---|"]
    for c in order:
        L.append(f"| {c} | {'yes' if c in SET_C else ''} | {top_pre[c]} | {top_ict[c]} |")
    open(os.path.join(a.out_dir, "README.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"{len(runs)} patients -> {a.out_dir}")


if __name__ == "__main__":
    main()
