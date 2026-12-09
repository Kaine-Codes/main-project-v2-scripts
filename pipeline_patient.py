"""
pipeline_patient.py
===================
Unified single-patient experiment pipeline.

Replaces the old workflow:  split_patient.py -> undersample_interictal.py
with a scientifically rigorous pipeline that:

  1. Lists all EDFs for one patient.
  2. Splits them chronologically into TRAIN / VAL / TEST (default 70/15/15).
  3. Guarantees at least one seizure-containing EDF in VAL and TEST.
  4. Computes calibration μ/σ from TRAINING interictal segments ONLY.
  5. Processes each partition independently (filter -> normalize -> window ->
     features -> label -> sequences) using the SAME training calibration.
     Defaults = frozen config: causal 0.5-80 Hz band-pass + 60 Hz notch, 4 s windows
     with 2 s hop, seq_len 120, seniors' fuzzy labels (20 min pre / 1 min ambiguous /
     10 min post). Every one of these can be switched back from the CLI.
  6. Undersamples Interictal in TRAINING only.
  7. Saves .npz files + config JSON for reproducibility.
  8. Runs automated sanity checks.

Usage:
    python pipeline_patient.py --patient_dir "CHB DATASET/chb08" --seq_stride 4 --seed 42

Then train (the command is also printed at the end of the run):
    python eeg_tcn.py \\
        --train_npz chb08_train_balanced.npz \\
        --val_npz   chb08_val.npz \\
        --test_npz  chb08_test.npz \\
        --class_weighting none --soft_targets
"""

import argparse
import glob
import json
import os
import time
from dataclasses import dataclass, field, asdict
from typing import List, Tuple, Optional, Dict

import numpy as np

from preprocess_chbmit import (
    parse_seizure_summary, effective_seizures, load_edf, filter_data,
    zscore_apply, segment_windows, extract_features, make_labels,
    compute_patient_calibration,
    DEFAULT_FILTER_MODE, FILTER_MODES, DEFAULT_LABEL_SCHEME, LABEL_SCHEMES, AMBIG_SEC,
    CHANNELS, TARGET_SFREQ, WINDOW_SEC, DEFAULT_OVERLAP,
    PREICTAL_SEC, POSTICTAL_SEC, LABEL_MAP, FEATURE_NAMES,
    FEATURE_SETS, DEFAULT_FEATURE_SET, get_feature_names, get_n_features,
    CHANNEL_SETS, DEFAULT_CHANNEL_SET, get_channels,
)
from sanity_checks import run_all_data_checks, check_soft_labels

LABEL_NAMES = {0: "Interictal", 1: "Preictal", 2: "Ictal", 3: "Postictal"}


# -------------------------------------------------------------------------- #
# Configuration
# -------------------------------------------------------------------------- #

@dataclass
class PipelineConfig:
    patient_dir: str = ""
    patient_id: str = ""
    seed: int = 42

    # Windowing
    seq_len: int = 120
    seq_stride: int = 4
    window_sec: float = WINDOW_SEC
    exclude_files: List[str] = field(default_factory=list)   # EDF names to leave out (e.g. to match an older build)
    overlap: float = DEFAULT_OVERLAP

    # Labeling
    preictal_sec: float = PREICTAL_SEC
    postictal_sec: float = POSTICTAL_SEC
    ambig_sec: float = AMBIG_SEC                 # only used by label_scheme='fuzzy'
    label_scheme: str = DEFAULT_LABEL_SCHEME     # 'fuzzy' (soft, seniors) or 'hard'
    cross_file_labels: bool = True               # label pre/post-ictal periods that spill into neighbouring files

    # Signal chain
    filter_mode: str = DEFAULT_FILTER_MODE       # 'causal_iir' or 'fir_zero_phase'

    # Splitting
    train_ratio: float = 0.70
    val_ratio: float = 0.15
    test_ratio: float = 0.15

    # Undersampling
    undersample_target: Optional[int] = None  # None = match preictal count
    undersample_postictal_target: Optional[int] = None  # None = match preictal count

    # Class weighting (for reference in config, enforced in eeg_tcn.py)
    use_class_weights: bool = False

    # Output
    output_dir: str = "."

    # Feature set
    feature_set: str = DEFAULT_FEATURE_SET  # 'A', 'B', 'C', 'D', or 'E'

    # Raw EEG normalization mode: 'baseline' (patient calibration) or 'none'
    raw_normalization: str = 'baseline'

    # Channel set
    channel_set: str = DEFAULT_CHANNEL_SET  # 'c' (8 ch) by default

    @property
    def feature_stride_sec(self) -> float:
        """Compute the feature stride in seconds from window_sec and overlap."""
        return self.window_sec * (1 - self.overlap)


# -------------------------------------------------------------------------- #
# 1. EDF analysis
# -------------------------------------------------------------------------- #

def analyze_edfs(patient_dir: str, exclude_files=()) -> Tuple[List[dict], str]:
    """
    List all EDFs in a patient directory and analyze their seizure content.

    Returns
    -------
    edf_info : list[dict]   – one entry per EDF with seizure details
    summary_path : str      – path to the summary file
    """
    summary_candidates = glob.glob(os.path.join(patient_dir, '*-summary.txt'))
    if not summary_candidates:
        raise FileNotFoundError(
            f"No *-summary.txt found in {patient_dir}")
    summary_path = summary_candidates[0]

    edf_paths = sorted(glob.glob(os.path.join(patient_dir, '*.edf')))
    if exclude_files:
        excl = {os.path.basename(f) if f.endswith('.edf') else os.path.basename(f) + '.edf' for f in exclude_files}
        missing = excl - {os.path.basename(x) for x in edf_paths}
        if missing:
            raise FileNotFoundError(f"--exclude_files not found in {patient_dir}: {sorted(missing)}")
        edf_paths = [x for x in edf_paths if os.path.basename(x) not in excl]
        print(f"Excluding {len(excl)} EDF(s): {sorted(excl)}")
    if not edf_paths:
        raise FileNotFoundError(f"No .edf files found in {patient_dir}")

    edf_info = []
    for edf_path in edf_paths:
        filename = os.path.basename(edf_path)
        try:
            seizures = parse_seizure_summary(summary_path, filename)
        except ValueError:
            seizures = []

        edf_info.append({
            'path': edf_path,
            'filename': filename,
            'seizures': seizures,
            'has_seizure': len(seizures) > 0,
            'n_seizures': len(seizures),
            'total_ictal_sec': sum(e - s for s, e in seizures),
        })

    return edf_info, summary_path


# -------------------------------------------------------------------------- #
# 2. Chronological 3-way split
# -------------------------------------------------------------------------- #

def split_edfs(edf_info: List[dict], cfg: PipelineConfig
               ) -> Tuple[List[dict], List[dict], List[dict]]:
    """
    Chronological split into TRAIN / VAL / TEST with seizure guarantees.

    Strategy:
      1. Take the first ~70% as train, next ~15% as val, last ~15% as test.
      2. If val has no seizure-containing EDF, pull the last seizure-containing
         EDF from train into val (minimal chronological disruption).
      3. Same for test: if no seizure, pull from train.
    """
    n = len(edf_info)
    n_test = max(1, round(n * cfg.test_ratio))
    n_val = max(1, round(n * cfg.val_ratio))
    n_train = n - n_val - n_test

    train = list(edf_info[:n_train])
    val = list(edf_info[n_train:n_train + n_val])
    test = list(edf_info[n_train + n_val:])

    # Guarantee seizure in VAL
    if not any(e['has_seizure'] for e in val):
        seizure_idxs = [i for i, e in enumerate(train) if e['has_seizure']]
        if seizure_idxs:
            idx = seizure_idxs[-1]  # last seizure file in train
            val.insert(0, train.pop(idx))
            print("  NOTE: Moved a seizure EDF from train->val to guarantee "
                  "seizure representation.")
        else:
            print("  WARNING: No seizure EDFs available in train to move to val!")

    # Guarantee seizure in TEST
    if not any(e['has_seizure'] for e in test):
        seizure_idxs = [i for i, e in enumerate(train) if e['has_seizure']]
        if seizure_idxs:
            idx = seizure_idxs[-1]
            test.insert(0, train.pop(idx))
            print("  NOTE: Moved a seizure EDF from train->test to guarantee "
                  "seizure representation.")
        else:
            print("  WARNING: No seizure EDFs available in train to move to test!")

    return train, val, test


def print_split_info(train: List[dict], val: List[dict], test: List[dict]):
    """Print detailed info about the split."""
    for name, partition in [("TRAIN", train), ("VAL", val), ("TEST", test)]:
        n_edfs = len(partition)
        n_seizure_edfs = sum(1 for e in partition if e['has_seizure'])
        n_seizures = sum(e['n_seizures'] for e in partition)
        total_ictal = sum(e['total_ictal_sec'] for e in partition)
        files = [e['filename'] for e in partition]
        seizure_files = [e['filename'] for e in partition if e['has_seizure']]

        print(f"\n  {name} ({n_edfs} EDFs):")
        print(f"    Files: {files}")
        print(f"    Seizure files ({n_seizure_edfs}): {seizure_files}")
        print(f"    Seizures: {n_seizures}")
        print(f"    Ictal duration: {total_ictal:.0f}s "
              f"({total_ictal/60:.1f} min)")


# -------------------------------------------------------------------------- #
# 3. Calibration from training interictal data only
# -------------------------------------------------------------------------- #

def compute_training_calibration(train_edfs: List[dict], summary_path: str,
                                  cfg: PipelineConfig
                                  ) -> Tuple[np.ndarray, np.ndarray, int]:
    """
    Compute per-patient Z-score calibration from TRAINING interictal
    segments only.  Returns (mean, std, n_samples_used).
    """
    edf_summary_pairs = [
        (e['path'], summary_path, e['filename'])
        for e in train_edfs
    ]
    channels = get_channels(cfg.channel_set)
    mean, std, n_samples = compute_patient_calibration(
        edf_summary_pairs,
        channels=channels,
        preictal_sec=cfg.preictal_sec,
        postictal_sec=cfg.postictal_sec,
        filter_mode=cfg.filter_mode,
    )
    return mean, std, n_samples


# -------------------------------------------------------------------------- #
# 4. Process one partition
# -------------------------------------------------------------------------- #

def process_partition(partition_edfs: List[dict], summary_path: str,
                      cfg: PipelineConfig,
                      calib_mean: np.ndarray, calib_std: np.ndarray,
                      partition_name: str = ""
                      ) -> Tuple[Optional[np.ndarray], Optional[np.ndarray],
                                 Optional[np.ndarray], Optional[np.ndarray]]:
    """
    Process a list of EDFs into 3D sequences using fixed calibration.

    Returns (X, y, groups, y_soft)  or  (None, None, None, None) if nothing
    could be processed.

    X      : (N, seq_len, n_features) — feature sequences
    y      : (N,)                     — hard integer labels (last timestep)
    groups : (N,)                     — file index per sequence
    y_soft : (N, 4) float32           — soft targets of the last timestep
                                        (one-hot when label_scheme='hard')
    """
    all_seqs, all_labels, all_groups, all_soft = [], [], [], []

    channels = get_channels(cfg.channel_set)

    for file_idx, edf in enumerate(partition_edfs):
        edf_path = edf['path']
        filename = edf['filename']

        try:
            raw = load_edf(edf_path, channels=channels)
            sfreq = raw.info['sfreq']
            if sfreq != TARGET_SFREQ:
                raw.resample(TARGET_SFREQ, verbose='ERROR')
            data = filter_data(raw, cfg.filter_mode)  # (n_channels, n_samples)
            if calib_mean is not None and calib_std is not None:
                data = zscore_apply(data, calib_mean, calib_std)
            # else: raw_normalization == 'none', skip zscore

            windows, window_times = segment_windows(
                data, sfreq=TARGET_SFREQ,
                window_sec=cfg.window_sec, overlap=cfg.overlap,
            )
            features = extract_features(windows, sfreq=TARGET_SFREQ,
                                        feature_set=cfg.feature_set)

            seizures = parse_seizure_summary(summary_path, filename)
            if cfg.cross_file_labels:
                seizures = effective_seizures(
                    summary_path, filename,
                    horizon_sec=max(cfg.preictal_sec, cfg.postictal_sec) + 60.0)
                n_ctx = len(seizures) - len(parse_seizure_summary(summary_path, filename))
                if n_ctx:
                    print(f"    {filename}: +{n_ctx} cross-file seizure zone(s) used for labels")
            soft, label_ids = make_labels(
                window_times, cfg.window_sec, seizures,
                scheme=cfg.label_scheme,
                preictal_sec=cfg.preictal_sec,
                postictal_sec=cfg.postictal_sec,
                ambig_sec=cfg.ambig_sec,
            )

            if len(features) < cfg.seq_len:
                print(f"    SKIPPED {filename}: only {len(features)} windows, "
                      f"need seq_len={cfg.seq_len}")
                continue

            # Sliding sequences within this file. Stride-thin the *view* first so
            # only the sequences we keep are copied into memory.
            X_view = np.lib.stride_tricks.sliding_window_view(
                features, window_shape=cfg.seq_len, axis=0
            )[::cfg.seq_stride]
            X_3d = np.moveaxis(X_view, -1, 1).copy()  # (N, seq_len, n_feat_cols)
            y_seq = label_ids[cfg.seq_len - 1:][::cfg.seq_stride]   # label = last timestep
            soft_seq = soft[cfg.seq_len - 1:][::cfg.seq_stride]

            all_seqs.append(X_3d)
            all_labels.append(y_seq)
            all_soft.append(soft_seq)
            all_groups.append(np.full(len(y_seq), file_idx, dtype=np.int32))

            unique, counts = np.unique(y_seq, return_counts=True)
            dist = {LABEL_NAMES.get(u, u): int(c)
                    for u, c in zip(unique.tolist(), counts.tolist())}
            print(f"    {filename}: {len(y_seq):,} sequences -> {dist}")

        except Exception as e:
            print(f"    ERROR {filename}: {e}")
            continue

    if not all_seqs:
        return None, None, None, None

    X = np.concatenate(all_seqs, axis=0)
    y = np.concatenate(all_labels, axis=0)
    groups = np.concatenate(all_groups, axis=0)
    y_soft = np.concatenate(all_soft, axis=0).astype(np.float32)
    return X, y, groups, y_soft


# -------------------------------------------------------------------------- #
# 5. Undersampling
# -------------------------------------------------------------------------- #

def undersample_class_indices(y: np.ndarray, cls: int,
                              target: Optional[int] = None,
                              seed: int = 42,
                              name: str = "") -> np.ndarray:
    """
    Return the (shuffled) indices to KEEP after undersampling class `cls`
    down to `target` samples. Index-based so that X, y, y_soft (and anything
    else aligned with them) can all be sliced consistently.

    target=None -> match the Preictal (class 1) count.
    """
    rng = np.random.default_rng(seed)
    counts = np.bincount(y, minlength=4)

    if target is None:
        target = int(counts[1])  # match Preictal count
        print(f"  Undersample {name} target (auto): {target} "
              f"(matching Preictal count)")

    cls_idx = np.where(y == cls)[0]
    other_idx = np.where(y != cls)[0]

    if target >= len(cls_idx):
        print(f"  Target ({target}) >= {name} count "
              f"({len(cls_idx)}); no undersampling needed.")
        return np.arange(len(y))

    keep_cls = rng.choice(cls_idx, size=target, replace=False)
    keep_idx = np.concatenate([keep_cls, other_idx])
    rng.shuffle(keep_idx)
    return keep_idx


def undersample_interictal(X: np.ndarray, y: np.ndarray,
                            target: Optional[int] = None,
                            seed: int = 42
                            ) -> Tuple[np.ndarray, np.ndarray]:
    """Undersample Interictal (class 0). Kept for backward compatibility;
    run_pipeline uses undersample_class_indices() so soft labels stay aligned."""
    idx = undersample_class_indices(y, 0, target, seed, name="Interictal")
    return X[idx], y[idx]


def undersample_postictal(X: np.ndarray, y: np.ndarray,
                          target: Optional[int] = None,
                          seed: int = 42
                          ) -> Tuple[np.ndarray, np.ndarray]:
    """Undersample Postictal (class 3). Kept for backward compatibility."""
    idx = undersample_class_indices(y, 3, target, seed + 1, name="Postictal")
    return X[idx], y[idx]


# -------------------------------------------------------------------------- #
# 6. Distribution printing
# -------------------------------------------------------------------------- #

def print_distribution(y: np.ndarray, name: str = ""):
    """Print class distribution with counts and percentages."""
    counts = np.bincount(y, minlength=4)
    total = len(y)
    print(f"  {name} ({total:,} sequences):")
    for cls in range(4):
        pct = 100.0 * counts[cls] / total if total > 0 else 0
        print(f"    {LABEL_NAMES[cls]:>12s}: {counts[cls]:>8,} ({pct:5.1f}%)")


# -------------------------------------------------------------------------- #
# 7. Save
# -------------------------------------------------------------------------- #

def save_partition(X: np.ndarray, y: np.ndarray, groups: np.ndarray,
                   out_path: str,
                   feature_set: str = DEFAULT_FEATURE_SET,
                   channels: list = None,
                   soft_labels: Optional[np.ndarray] = None):
    """Save a partition to .npz with standard keys. `labels` are the hard
    integer labels; `soft_labels` (N, 4) are the training targets when the
    fuzzy label scheme is active (eeg_tcn.py --soft_targets)."""
    feat_names = get_feature_names(feature_set, channels=channels)
    extra = {}
    if soft_labels is not None:
        extra['soft_labels'] = soft_labels.astype(np.float32)
    np.savez_compressed(
        out_path,
        windows=X,
        features=X,
        labels=y,
        groups=groups,
        feature_names=np.array(feat_names),
        **extra,
    )
    print(f"  Saved {X.shape[0]:,} sequences of shape {X.shape[1:]} "
          f"-> {out_path}")


# -------------------------------------------------------------------------- #
# 8. Main pipeline
# -------------------------------------------------------------------------- #

def run_pipeline(cfg: PipelineConfig):
    """Execute the full single-patient pipeline."""

    rng = np.random.default_rng(cfg.seed)
    np.random.seed(cfg.seed)
    patient_id = cfg.patient_id or os.path.basename(cfg.patient_dir.rstrip('/\\'))

    print(f"\n{'='*60}")
    print(f"  Pipeline: {patient_id}")
    print(f"  seq_len={cfg.seq_len}  seq_stride={cfg.seq_stride}  "
          f"seed={cfg.seed}  feature_set={cfg.feature_set}")
    n_feat_total = get_n_features(cfg.feature_set, channels=get_channels(cfg.channel_set))
    n_feat_per_ch = len(FEATURE_SETS[cfg.feature_set])
    print(f"  Feature set {cfg.feature_set}: {n_feat_per_ch} features/channel, "
          f"{n_feat_total} total")
    print(f"  Features: {FEATURE_SETS[cfg.feature_set]}")
    print(f"  Window: {cfg.window_sec}s, stride: {cfg.feature_stride_sec}s, "
          f"overlap: {cfg.overlap}")
    print(f"  Sequence: seq_len={cfg.seq_len} ({cfg.seq_len * cfg.feature_stride_sec / 60:.1f} min "
          f"of context), seq_stride={cfg.seq_stride}")
    print(f"  Filter: {cfg.filter_mode}")
    if cfg.label_scheme == 'fuzzy':
        print(f"  Labels: fuzzy/soft  (preictal {cfg.preictal_sec/60:.0f} min ramp, "
              f"ambiguous last {cfg.ambig_sec:.0f}s, postictal {cfg.postictal_sec/60:.0f} min)")
    else:
        print(f"  Labels: hard one-hot  (preictal {cfg.preictal_sec/60:.0f} min, "
              f"postictal {cfg.postictal_sec/60:.0f} min)")
    print(f"  Cross-file labels: {cfg.cross_file_labels}")
    print(f"  Raw normalization: {cfg.raw_normalization}")
    print(f"{'='*60}")

    # -- 1. Analyze EDFs --------------------------------------------------
    print("\n[1/7] Analyzing EDFs ...")
    edf_info, summary_path = analyze_edfs(cfg.patient_dir, cfg.exclude_files)
    n_seizure_files = sum(1 for e in edf_info if e['has_seizure'])
    n_seizures = sum(e['n_seizures'] for e in edf_info)
    total_ictal = sum(e['total_ictal_sec'] for e in edf_info)
    print(f"  Found {len(edf_info)} EDFs "
          f"({n_seizure_files} with seizures, "
          f"{n_seizures} total seizures, "
          f"{total_ictal:.0f}s ictal)")

    # -- 2. Split ---------------------------------------------------------
    print(f"\n[2/7] Splitting EDFs ({cfg.train_ratio:.0%} / "
          f"{cfg.val_ratio:.0%} / {cfg.test_ratio:.0%}) ...")
    train_edfs, val_edfs, test_edfs = split_edfs(edf_info, cfg)
    print_split_info(train_edfs, val_edfs, test_edfs)

    train_files = [e['filename'] for e in train_edfs]
    val_files = [e['filename'] for e in val_edfs]
    test_files = [e['filename'] for e in test_edfs]

    # -- 3. Calibration ---------------------------------------------------
    calib_mean, calib_std, n_calib = None, None, 0
    if cfg.raw_normalization == 'baseline':
        print(f"\n[3/7] Computing calibration mean/std from TRAINING interictal "
              f"segments only ...")
        t0 = time.time()
        calib_mean, calib_std, n_calib = compute_training_calibration(
            train_edfs, summary_path, cfg)
        print(f"  Calibrated from {n_calib:,} interictal samples "
              f"across {len(train_edfs)} training files ({time.time()-t0:.1f}s)")
        print(f"  mean = {np.array2string(calib_mean, precision=6, separator=', ')}")
        print(f"  std = {np.array2string(calib_std, precision=6, separator=', ')}")
    elif cfg.raw_normalization == 'none':
        print(f"\n[3/7] Raw normalization: NONE (skipping patient calibration)")
        print(f"  Features will be extracted from filtered-but-unnormalized EEG.")
    else:
        raise ValueError(f"Unknown raw_normalization: {cfg.raw_normalization}")

    # -- 4. Process partitions --------------------------------------------
    results = {}
    for part_name, part_edfs in [("TRAIN", train_edfs),
                                   ("VAL", val_edfs),
                                   ("TEST", test_edfs)]:
        part_num = {"TRAIN": "4a", "VAL": "4b", "TEST": "4c"}[part_name]
        print(f"\n[{part_num}/7] Processing {part_name} "
              f"({len(part_edfs)} EDFs) ...")
        X, y, groups, y_soft = process_partition(
            part_edfs, summary_path, cfg, calib_mean, calib_std,
            partition_name=part_name,
        )
        if X is None:
            raise RuntimeError(
                f"No usable data in {part_name} partition! "
                f"Check EDF files and channel availability.")
        results[part_name] = (X, y, groups, y_soft)
        print_distribution(y, part_name)

    X_train, y_train, g_train, s_train = results["TRAIN"]
    X_val, y_val, g_val, s_val = results["VAL"]
    X_test, y_test, g_test, s_test = results["TEST"]

    # -- 5. Sanity checks ------------------------------------------------
    print(f"\n[5/7] Running sanity checks ...")
    if calib_mean is not None:
        run_all_data_checks(
            train_files=train_files,
            val_files=val_files,
            test_files=test_files,
            calib_files=train_files,  # calibration source = training files
            calib_mean=calib_mean,
            calib_std=calib_std,
            y_train=y_train,
            y_val=y_val,
            y_test=y_test,
            use_class_weights=cfg.use_class_weights,
        )
    else:
        # No calibration used — run subset of checks
        from sanity_checks import check_labels_valid, check_no_edf_overlap
        check_labels_valid(y_train, "TRAIN")
        check_labels_valid(y_val, "VAL")
        check_labels_valid(y_test, "TEST")
        check_no_edf_overlap(train_files, val_files, test_files)
        print("  Sanity checks passed (limited — no calibration to verify). ✓")
    for part_name, (_, y_p, _, s_p) in results.items():
        check_soft_labels(s_p, y_p, part_name)
    print("  Soft labels valid (rows sum to 1, argmax == hard label). ✓")

    # -- 6. Save unbalanced partitions ------------------------------------
    print(f"\n[6/7] Saving partitions ...")
    os.makedirs(cfg.output_dir, exist_ok=True)      # was missing: save crashed if the folder did not exist
    prefix = os.path.join(cfg.output_dir, patient_id)

    _ch = get_channels(cfg.channel_set)
    save_partition(X_train, y_train, g_train, f"{prefix}_train.npz",
                   feature_set=cfg.feature_set, channels=_ch, soft_labels=s_train)
    save_partition(X_val, y_val, g_val, f"{prefix}_val.npz",
                   feature_set=cfg.feature_set, channels=_ch, soft_labels=s_val)
    save_partition(X_test, y_test, g_test, f"{prefix}_test.npz",
                   feature_set=cfg.feature_set, channels=_ch, soft_labels=s_test)

    # -- 7. Undersample training (interictal + postictal) -----------------
    print(f"\n[7/7] Undersampling Interictal + Postictal in TRAINING ...")
    print_distribution(y_train, "BEFORE undersampling")

    # Undersample by INDEX so X, y and the soft labels stay aligned.
    idx = undersample_class_indices(
        y_train, 0, target=cfg.undersample_target, seed=cfg.seed, name="Interictal")
    X_bal, y_bal, s_bal = X_train[idx], y_train[idx], s_train[idx]
    print_distribution(y_bal, "AFTER Interictal undersampling")

    idx = undersample_class_indices(
        y_bal, 3, target=cfg.undersample_postictal_target, seed=cfg.seed + 1,
        name="Postictal")
    X_bal, y_bal, s_bal = X_bal[idx], y_bal[idx], s_bal[idx]
    print_distribution(y_bal, "AFTER Postictal undersampling")

    save_partition(X_bal, y_bal,
                   np.zeros(len(y_bal), dtype=np.int32),  # groups not meaningful after shuffle
                   f"{prefix}_train_balanced.npz",
                   feature_set=cfg.feature_set, channels=_ch, soft_labels=s_bal)

    # -- Save config ------------------------------------------------------
    config_dict = asdict(cfg)
    config_dict.update({
        'patient_id': patient_id,
        'train_files': train_files,
        'val_files': val_files,
        'test_files': test_files,
        'calibration_mean': calib_mean.tolist() if calib_mean is not None else None,
        'calibration_std': calib_std.tolist() if calib_std is not None else None,
        'calibration_n_samples': n_calib,
        'train_sequences': int(X_train.shape[0]),
        'val_sequences': int(X_val.shape[0]),
        'test_sequences': int(X_test.shape[0]),
        'train_balanced_sequences': int(X_bal.shape[0]),
        'train_distribution': np.bincount(y_train, minlength=4).tolist(),
        'train_balanced_distribution': np.bincount(y_bal, minlength=4).tolist(),
        'val_distribution': np.bincount(y_val, minlength=4).tolist(),
        'test_distribution': np.bincount(y_test, minlength=4).tolist(),
        'total_seizures': n_seizures,
        'total_ictal_seconds': total_ictal,
        'feature_set': cfg.feature_set,
        'features_per_channel': len(FEATURE_SETS[cfg.feature_set]),
        'total_features': get_n_features(cfg.feature_set, channels=get_channels(cfg.channel_set)),
        'feature_names': get_feature_names(cfg.feature_set, channels=get_channels(cfg.channel_set)),
    })

    config_path = f"{prefix}_config.json"
    with open(config_path, 'w') as f:
        json.dump(config_dict, f, indent=2, default=str)
    print(f"\n  Config saved -> {config_path}")

    # -- Summary ----------------------------------------------------------
    print(f"\n{'='*60}")
    print(f"  Pipeline complete for {patient_id}")
    print(f"{'='*60}")
    print(f"\n  Output files:")
    print(f"    {prefix}_train.npz          ({X_train.shape[0]:,} sequences)")
    print(f"    {prefix}_train_balanced.npz ({X_bal.shape[0]:,} sequences)")
    print(f"    {prefix}_val.npz            ({X_val.shape[0]:,} sequences)")
    print(f"    {prefix}_test.npz           ({X_test.shape[0]:,} sequences)")
    print(f"    {prefix}_config.json")
    print(f"\n  Next step — train TCN:")
    print(f"    python eeg_tcn.py \\")
    print(f"      --train_npz {prefix}_train_balanced.npz \\")
    print(f"      --val_npz   {prefix}_val.npz \\")
    print(f"      --test_npz  {prefix}_test.npz \\")
    print(f"      --class_weighting none \\")
    print(f"      --channel_sizes 32,32,48,48,64,64 --convs_per_block 1 --readout last --norm layer \\")
    print(f"      --seq_len {cfg.seq_len} \\")
    if cfg.label_scheme == 'fuzzy':
        print(f"      --soft_targets \\")
    print(f"      --in_channels {get_n_features(cfg.feature_set, channels=get_channels(cfg.channel_set))} \\")
    print(f"      --epochs 50 --lr 1e-3 --batch_size 64")
    print()


# -------------------------------------------------------------------------- #
# CLI
# -------------------------------------------------------------------------- #

def parse_args():
    p = argparse.ArgumentParser(
        description="Single-patient EEG pipeline: split -> calibrate -> "
                    "process -> undersample -> save."
    )
    p.add_argument('--patient_dir', required=True,
                   help="Patient folder, e.g. 'CHB DATASET/chb15'")
    p.add_argument('--output_dir', default='.',
                   help="Directory for output .npz and config files")
    p.add_argument('--seq_len', type=int, default=120)
    p.add_argument('--seq_stride', type=int, default=4)
    p.add_argument('--train_ratio', type=float, default=0.70)
    p.add_argument('--val_ratio', type=float, default=0.15)
    p.add_argument('--test_ratio', type=float, default=0.15)
    p.add_argument('--preictal_min', type=float, default=PREICTAL_SEC / 60,
                   help="Preictal duration in minutes (default 20)")
    p.add_argument('--postictal_min', type=float, default=POSTICTAL_SEC / 60,
                   help="Postictal duration in minutes (default 10)")
    p.add_argument('--ambig_sec', type=float, default=AMBIG_SEC,
                   help="Fuzzy scheme only: length (s) of the ambiguous zone just "
                        "before onset, labelled [0, .4, .6, 0] (default 60)")
    p.add_argument('--label_scheme', type=str, default=DEFAULT_LABEL_SCHEME,
                   choices=list(LABEL_SCHEMES),
                   help="'fuzzy' (default): seniors' soft labels. 'hard': one-hot labels.")
    p.add_argument('--no_cross_file_labels', action='store_true',
                   help="Old behaviour: label each EDF using only ITS OWN seizures (pre/post-ictal "
                        "periods that spill into the neighbouring file are labelled Interictal).")
    p.add_argument('--filter_mode', type=str, default=DEFAULT_FILTER_MODE,
                   choices=list(FILTER_MODES),
                   help="'causal_iir' (default): Butterworth 0.5-80 Hz + 60 Hz notch, "
                        "forward-only (hardware-compatible). 'fir_zero_phase': legacy "
                        "MNE FIR 0.5-45 Hz.")
    p.add_argument('--overlap', type=float, default=0.5,
                   help="Window overlap fraction (default 0.5)")
    p.add_argument('--undersample_target', type=int, default=None,
                   help="Target Interictal count after undersampling. "
                        "Default: match Preictal count.")
    p.add_argument('--undersample_postictal_target', type=int, default=None,
                   help="Target Postictal count after undersampling. "
                        "Default: match Preictal count.")
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--feature_set', type=str, default=DEFAULT_FEATURE_SET,
                   choices=list(FEATURE_SETS.keys()),
                   help="Feature set: A (baseline 5), B (8: +HFD+ratios), "
                        "C (5: compact), D (6: +kurtosis+LL), "
                        "E (7: Hjorth+HFD+ratios+beta/alpha). Default: A")
    p.add_argument('--raw_normalization', type=str, default='baseline',
                   choices=['baseline', 'none'],
                   help="'baseline' (default): patient-specific Z-score from "
                        "training interictal. 'none': skip Z-score, pass raw "
                        "filtered EEG to feature extraction.")
    p.add_argument('--window_sec', type=float, default=WINDOW_SEC,
                   help="Feature window duration in seconds (default 1.0). "
                        "Use 4.0 for 4-second window experiments.")
    p.add_argument('--channel_set', type=str, default=DEFAULT_CHANNEL_SET,
                   choices=list(CHANNEL_SETS.keys()),
                   help="Channel set: a (original), b (temporal), c (8ch, exp_019-021), "
                        "d (8ch, from channel_analysis_multi). Default: c")
    p.add_argument('--exclude_files', nargs='+', default=[],
                   help="EDF files to leave out, e.g. chb08_14.edf to reproduce the 19-file 4s_windows_v4 build")
    return p.parse_args()


def main():
    args = parse_args()

    cfg = PipelineConfig(
        patient_dir=args.patient_dir,
        output_dir=args.output_dir,
        seq_len=args.seq_len,
        seq_stride=args.seq_stride,
        train_ratio=args.train_ratio,
        val_ratio=args.val_ratio,
        test_ratio=args.test_ratio,
        preictal_sec=args.preictal_min * 60,
        postictal_sec=args.postictal_min * 60,
        ambig_sec=args.ambig_sec,
        label_scheme=args.label_scheme,
        cross_file_labels=not args.no_cross_file_labels,
        filter_mode=args.filter_mode,
        overlap=args.overlap,
        undersample_target=args.undersample_target,
        undersample_postictal_target=args.undersample_postictal_target,
        use_class_weights=False,  # Experiment 1: no class weights
        seed=args.seed,
        feature_set=args.feature_set,
        channel_set=args.channel_set,
        raw_normalization=args.raw_normalization,
        window_sec=args.window_sec,
        exclude_files=args.exclude_files,
    )

    run_pipeline(cfg)


if __name__ == '__main__':
    main()