"""
CHB-MIT EEG Preprocessing + Feature Extraction Pipeline for an edge-deployed TCN.

Pipeline stages:
    1. Load a single .edf recording with MNE, restricted to the chosen bipolar channels.
    2. Filter. Default = CAUSAL chain that can run sample-by-sample on the Pi:
       4th-order Butterworth band-pass 0.5-80 Hz + 60 Hz IIR notch (Q=30),
       applied with sosfilt (forward only, no filtfilt). The legacy zero-phase FIR
       0.5-45 Hz is still available via filter_mode='fir_zero_phase'.
    3. Channel-wise Z-score normalization with fixed per-patient calibration
       (mean/std returned for reuse at inference).
    4. Segment into overlapping windows (default 4 s window, 2 s hop = 50 % overlap).
    5. Per window, per channel, compute the per-channel features of the chosen
       FEATURE_SET (Hjorth, ZCR, band-power ratios, Higuchi FD, kurtosis ...),
       flattened across channels into one feature vector per window.
    6. Label each window as Interictal / Preictal / Ictal / Postictal using the
       seizure onset/offset timestamps parsed from the CHB-MIT summary file.
       Two label schemes:
         'fuzzy' (default, from the seniors' notebook): soft 4-vector targets,
             preictal = 20 min before onset with a confidence ramp, a 1-minute
             "ambiguous" zone right before onset ([0, .4, .6, 0]), postictal = 10 min.
         'hard': the original one-hot labels (durations set by preictal_sec/postictal_sec).

Output 'windows' array shape: (n_windows, n_features) -- one feature vector per
window (NOT raw samples). See FEATURE_NAMES / get_feature_names() for column order.

Usage:
    python preprocess_chbmit.py --edf chb01_03.edf --summary chb01-summary.txt --out chb01_03_features.npz

Labeling conventions:
    - A window is labeled by its CENTER timestamp.
    - Ictal = onset..offset inclusive, per the summary file. Ictal always wins.
    - If a recording has no seizures, every window is Interictal.
    - Preictal wins over postictal when two seizures are close together.
    - 'fuzzy' hard label (= argmax of the soft label) is Preictal only for windows
      ~10 min .. 1 min before onset (confidence > 0.5), and the 1-min ambiguous
      zone has argmax = Ictal (0.6). This is exactly what the seniors' evaluation used.
"""

import argparse
import re
import numpy as np
import mne
from scipy.signal import welch, butter, iirnotch, tf2sos, sosfilt, sosfilt_zi
from scipy.stats import kurtosis as scipy_kurtosis

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
# Channel set configurations
# a = original bilateral frontal + midline (default)
# b = temporal/fronto-temporal channels identified as seizure-sensitive
#     from chb08_11 heatmap analysis (preictal + ictal change)
CHANNEL_SETS = {
    'a': ['FP1-F7', 'F7-T7', 'FP2-F8', 'F8-T8', 'FZ-CZ'],
    'b': ['FP1-F7', 'F8-T8', 'FT10-T8', 'T8-P8-0', 'T7-FT9'],
    'c': ['FT10-T8', 'T7-FT9', 'T8-P8-0', 'T7-P7', 'F8-T8', 'P8-O2', 'FP1-F7', 'F4-C4'],
    # d: channels picked by channel_analysis_multi.py (top8_diverse) in >= 3 of 5 fold-safe CHB08 folds
    #    (2026-11-30). Evidence is weak (no channel beat the timing-matched null); test against c, don't assume.
    'd': ['T8-P8-0', 'FT10-T8', 'P3-O1', 'P7-O1', 'C4-P4', 'F4-C4', 'P4-O2', 'P8-O2'],
    # 2026-12-08: top 8 by channel_task_scores.csv both_score (EXPLORATORY, all seizures -> optimistic).
    'chb08top': ['P3-O1', 'P4-O2', 'FT10-T8', 'C4-P4', 'P7-O1', 'T8-P8-0', 'F4-C4', 'T7-FT9'],
    'chb10top': ['F3-C3', 'C3-P3', 'FZ-CZ', 'FP1-F3', 'F4-C4', 'CZ-PZ', 'FT10-T8', 'T7-P7'],
    'common0810': ['P3-O1', 'F3-C3', 'FT10-T8', 'F4-C4', 'P4-O2', 'C3-P3', 'FZ-CZ', 'FP1-F3'],  # mean of both patients
}
DEFAULT_CHANNEL_SET = 'c'   # 8 ch, ADS1299 (decision D1)
CHANNELS = CHANNEL_SETS[DEFAULT_CHANNEL_SET]  # backward-compatible default
TARGET_SFREQ = 256          # Hz, per CHB-MIT native sampling rate
BANDPASS_LOW = 0.5          # Hz
BANDPASS_HIGH = 45.0        # Hz
WINDOW_SEC = 4.0            # seconds per window (frozen: 4 s window, 2 s hop)
DEFAULT_OVERLAP = 0.5       # 50% overlap between consecutive windows
PREICTAL_SEC = 20 * 60      # seconds before onset labeled Preictal (seniors: 20 min)
POSTICTAL_SEC = 10 * 60     # seconds after offset labeled Postictal (seniors: 10 min)
AMBIG_SEC = 60              # 'fuzzy' scheme: last N s before onset = ambiguous [0, .4, .6, 0]
MIN_PREICTAL_CONF = 0.2     # 'fuzzy' scheme: floor of the preictal confidence ramp

# --- Filter chain -----------------------------------------------------------
# 'causal_iir'      : Butterworth band-pass + 60 Hz notch, forward-only (matches hardware).
# 'fir_zero_phase'  : legacy MNE FIR 0.5-45 Hz, zero-phase (non-causal, offline only).
DEFAULT_FILTER_MODE = 'causal_iir'
FILTER_MODES = ('causal_iir', 'fir_zero_phase')
CAUSAL_BANDPASS = (0.5, 80.0)   # Hz
CAUSAL_ORDER = 4
NOTCH_FREQ = 60.0               # Hz (CHB-MIT was recorded in the US)
NOTCH_Q = 30.0

# --- Label schemes ------------------------------------------------------------
DEFAULT_LABEL_SCHEME = 'fuzzy'
LABEL_SCHEMES = ('fuzzy', 'hard')

THETA_BAND = (4.0, 8.0)     # Hz
ALPHA_BAND = (8.0, 13.0)    # Hz
BETA_BAND  = (13.0, 30.0)   # Hz
GAMMA_BAND = (30.0, 45.0)   # Hz (capped at our 45 Hz bandpass filter)

# ---------------------------------------------------------------------------
# Feature set configurations
# ---------------------------------------------------------------------------
# Each set defines which per-channel features to extract.
# A = original baseline (5 features)
# B = original 5 + Higuchi FD + Gamma/Beta + Theta/Beta (8 features)
#     Guided by SHAP / feature importance analysis for preictal prediction.
# C = 5 features: Activity + Mobility + Gamma/Beta + Theta/Beta + Higuchi FD
#     Drops Complexity, ZCR, Theta/Alpha — focuses on most discriminative features.
# D = 6 features: Hjorth + ZCR + kurtosis + line length (legacy)
FEATURE_SETS = {
    'A': ['hjorth_activity', 'hjorth_mobility', 'hjorth_complexity',
          'zero_crossing_rate', 'theta_alpha_ratio'],
    'B': ['hjorth_activity', 'hjorth_mobility', 'hjorth_complexity',
          'zero_crossing_rate', 'theta_alpha_ratio',
          'higuchi_fd', 'gamma_beta_ratio', 'theta_beta_ratio'],
    'C': ['hjorth_activity', 'hjorth_mobility',
          'gamma_beta_ratio', 'theta_beta_ratio', 'higuchi_fd'],
    'D': ['hjorth_activity', 'hjorth_mobility', 'hjorth_complexity',
          'zero_crossing_rate', 'kurtosis', 'line_length'],
    'E': ['hjorth_activity', 'hjorth_mobility', 'hjorth_complexity',
          'higuchi_fd', 'gamma_beta_ratio', 'theta_beta_ratio',
          'beta_alpha_ratio'],
    'F': ['hjorth_activity', 'hjorth_mobility', 'hjorth_complexity',
          'zero_crossing_rate', 'theta_alpha_ratio', 'higuchi_fd',
          'gamma_beta_ratio', 'theta_beta_ratio', 'beta_alpha_ratio', 
          'kurtosis'],
}

DEFAULT_FEATURE_SET = 'F'

# Per-channel feature order; flattened as [ch0_f0..ch0_fN, ch1_f0..ch1_fN, ...]
PER_CHANNEL_FEATURES = FEATURE_SETS[DEFAULT_FEATURE_SET]
FEATURE_NAMES = [f'{ch}_{feat}' for ch in CHANNELS for feat in PER_CHANNEL_FEATURES]


def get_channels(channel_set: str = DEFAULT_CHANNEL_SET) -> list:
    """Return the channel list for a given channel set key."""
    if channel_set not in CHANNEL_SETS:
        raise ValueError(f"Unknown channel_set '{channel_set}'. "
                         f"Available: {list(CHANNEL_SETS.keys())}")
    return CHANNEL_SETS[channel_set]


def get_feature_names(feature_set: str = DEFAULT_FEATURE_SET,
                      channels: list = None):
    """Return the ordered list of feature column names for a given feature set."""
    feats = FEATURE_SETS[feature_set]
    chs = channels if channels is not None else CHANNELS
    return [f'{ch}_{feat}' for ch in chs for feat in feats]


def get_n_features(feature_set: str = DEFAULT_FEATURE_SET,
                   channels: list = None) -> int:
    """Return the total number of features (per_channel_features * n_channels)."""
    chs = channels if channels is not None else CHANNELS
    return len(FEATURE_SETS[feature_set]) * len(chs)

LABEL_MAP = {'Interictal': 0, 'Preictal': 1, 'Ictal': 2, 'Postictal': 3}
ID_TO_LABEL = {v: k for k, v in LABEL_MAP.items()}


# ---------------------------------------------------------------------------
# 1. Summary file parsing
# ---------------------------------------------------------------------------
def parse_seizure_summary(summary_path, edf_filename):
    """
    Parse a CHB-MIT '-summary.txt' file and return the seizure intervals
    (in seconds, relative to the start of the recording) for a single .edf file.

    Handles both the single-seizure format:
        Seizure Start Time: 2996 seconds
        Seizure End Time: 3036 seconds
    and the multi-seizure format:
        Seizure 1 Start Time: 2996 seconds
        Seizure 1 End Time: 3036 seconds
        Seizure 2 Start Time: 4000 seconds
        Seizure 2 End Time: 4050 seconds

    Returns
    -------
    list[tuple[float, float]]: (onset_sec, offset_sec) pairs, sorted by onset.
    """
    with open(summary_path, 'r') as f:
        text = f.read()

    # Split into per-file blocks anchored on "File Name:" lines.
    blocks = re.split(r'(?=File Name:\s*\S+)', text)
    target_block = None
    for block in blocks:
        m = re.search(r'File Name:\s*(\S+)', block)
        if m and m.group(1).strip() == edf_filename:
            target_block = block
            break

    if target_block is None:
        raise ValueError(
            f"'{edf_filename}' not found in summary file '{summary_path}'."
        )

    starts = re.findall(r'Seizure(?:\s+\d+)?\s+Start Time:\s*(\d+)\s*seconds', target_block)
    ends = re.findall(r'Seizure(?:\s+\d+)?\s+End Time:\s*(\d+)\s*seconds', target_block)

    if len(starts) != len(ends):
        raise ValueError(
            f"Mismatched seizure start/end count for '{edf_filename}' "
            f"({len(starts)} starts vs {len(ends)} ends)."
        )

    seizures = sorted(
        [(float(s), float(e)) for s, e in zip(starts, ends)],
        key=lambda x: x[0],
    )
    return seizures


# ---------------------------------------------------------------------------
# 1b. Cross-file context (global timeline)
# ---------------------------------------------------------------------------
def parse_file_clock_times(summary_path):
    """
    {edf_filename: (start_s, end_s)} on ONE continuous patient clock, from the summary's
    'File Start Time: hh:mm:ss' / 'File End Time: hh:mm:ss' lines. Handles day wrap-around and
    hours >= 24. Files without these lines are skipped. Gaps between files are real gaps.
    """
    with open(summary_path, 'r') as f:
        text = f.read()
    items = []
    for block in re.split(r'(?=File Name:\s*\S+)', text):
        m = re.search(r'File Name:\s*(\S+)', block)
        st = re.search(r'File Start Time:\s*(\d+):(\d+):(\d+)', block)
        en = re.search(r'File End Time:\s*(\d+):(\d+):(\d+)', block)
        if not (m and st and en):
            continue
        s = int(st.group(1)) * 3600 + int(st.group(2)) * 60 + int(st.group(3))
        e = int(en.group(1)) * 3600 + int(en.group(2)) * 60 + int(en.group(3))
        items.append((m.group(1), s, e))
    out, day, prev = {}, 0, None
    for name, s, e in items:
        dur = e - s if e >= s else e - s + 86400          # file crossing midnight
        if prev is not None:
            while s + day < prev:
                day += 86400
        start = s + day
        out[name] = (float(start), float(start + dur))
        prev = start
    return out


def neighbor_seizures(summary_path, edf_filename, horizon_sec=3600.0):
    """
    Seizures that belong to OTHER files, expressed in seconds from the start of `edf_filename`
    (may be negative or beyond the file length), kept only if their pre/post zones (reach =
    horizon_sec) can touch this file. Returns [] if the clock times are not available.
    """
    clock = parse_file_clock_times(summary_path)
    if edf_filename not in clock:
        return []
    f0, f1 = clock[edf_filename]
    dur = f1 - f0
    out = []
    for other, (o0, _) in clock.items():
        if other == edf_filename:
            continue
        try:
            szs = parse_seizure_summary(summary_path, other)
        except ValueError:
            continue
        for on, off in szs:
            ron, roff = o0 + on - f0, o0 + off - f0
            if roff + horizon_sec >= 0 and ron - horizon_sec <= dur:
                out.append((ron, roff))
    return sorted(out)


def effective_seizures(summary_path, edf_filename, horizon_sec=3600.0):
    """Own seizures + neighbouring files' seizures on this file's clock. Feeding this to make_labels
    labels a postictal period that spills into the next file, and the pre-onset period at the end of the
    previous file, instead of calling them Interictal (the per-file labelling bug)."""
    own = parse_seizure_summary(summary_path, edf_filename)
    return sorted(own + neighbor_seizures(summary_path, edf_filename, horizon_sec))


# ---------------------------------------------------------------------------
# 2. Load + channel selection
# ---------------------------------------------------------------------------
def load_edf(edf_path, channels=CHANNELS):
    """Load an .edf file with MNE and restrict to the requested channel set."""
    raw = mne.io.read_raw_edf(edf_path, preload=True, verbose='ERROR')

    missing = [ch for ch in channels if ch not in raw.ch_names]
    if missing:
        raise ValueError(
            f"Channels {missing} not found in {edf_path}. "
            f"Available channels: {raw.ch_names}"
        )

    raw.pick(channels)
    raw.reorder_channels(channels)
    return raw


# ---------------------------------------------------------------------------
# 3. Band-pass filter
# ---------------------------------------------------------------------------
def bandpass_filter(raw, l_freq=BANDPASS_LOW, h_freq=BANDPASS_HIGH):
    """Apply a zero-phase FIR band-pass filter in place and return `raw`."""
    raw.filter(l_freq=l_freq, h_freq=h_freq, method='fir', phase='zero',
               fir_design='firwin', verbose='ERROR')
    return raw


def design_causal_filters(fs):
    """
    Second-order-sections for the causal chain: Butterworth band-pass
    (CAUSAL_BANDPASS, order CAUSAL_ORDER) and a 60 Hz IIR notch.
    SOS form is used because an order-4 band-pass with a 0.5 Hz edge at
    fs=256 is numerically fragile in plain (b, a) form.
    """
    sos_bp = butter(CAUSAL_ORDER, list(CAUSAL_BANDPASS), btype='band', fs=fs,
                    output='sos')
    b_n, a_n = iirnotch(NOTCH_FREQ, NOTCH_Q, fs=fs)
    sos_n = tf2sos(b_n, a_n)
    return sos_bp, sos_n


def _sosfilt_causal(sos, x):
    """Forward-only SOS filter along the last axis. The filter state is initialised
    to the steady state for a constant input equal to the first sample, so a DC
    offset does not ring through the first few seconds of every file."""
    zi = sosfilt_zi(sos)[:, None, :] * x[:, 0][None, :, None]   # (n_sec, n_ch, 2)
    y, _ = sosfilt(sos, x, axis=-1, zi=zi)
    return y


def causal_filter(data, fs):
    """
    Causal (forward-only) filter chain: band-pass 0.5-80 Hz then 60 Hz notch.
    data : (n_channels, n_samples).  Returns float64 array of the same shape.
    Output at sample t depends only on samples <= t, so the same chain can run
    streaming on the Pi.
    """
    x = np.asarray(data, dtype=np.float64)
    sos_bp, sos_n = design_causal_filters(fs)
    x = _sosfilt_causal(sos_bp, x)
    x = _sosfilt_causal(sos_n, x)
    return x


def filter_data(raw, mode=DEFAULT_FILTER_MODE):
    """
    Filter an (already loaded / resampled) MNE Raw and return the filtered
    (n_channels, n_samples) array in volts.
    mode = 'causal_iir' (default) | 'fir_zero_phase' (legacy).
    """
    if mode == 'causal_iir':
        return causal_filter(raw.get_data(), raw.info['sfreq'])
    if mode == 'fir_zero_phase':
        bandpass_filter(raw)
        return raw.get_data()
    raise ValueError(f"Unknown filter_mode '{mode}'. Choose from {FILTER_MODES}.")


# ---------------------------------------------------------------------------
# 4. Channel-wise Z-score normalization
# ---------------------------------------------------------------------------
def zscore_normalize(data):
    """
    Channel-wise Z-score normalization, fit AND applied on the same data.

    NOTE: This computes mean/std from whatever `data` you pass in. If you
    call this per-file on a recording that happens to contain a seizure,
    the seizure's high amplitude/variance biases the mean/std used to
    normalize every window in that file -- including the Preictal windows
    right before it. For multi-file, per-patient processing, prefer
    `compute_patient_calibration()` + `zscore_apply()` instead, which fit
    fixed mean/std from interictal-only segments across all of a patient's
    recordings (matching the hardware calibration spec: fixed per-patient
    constants derived from seizure-free segments, applied uniformly).

    Parameters
    ----------
    data : np.ndarray, shape (n_channels, n_samples)

    Returns
    -------
    normalized : np.ndarray, shape (n_channels, n_samples)
    mean       : np.ndarray, shape (n_channels,)
    std        : np.ndarray, shape (n_channels,)
    """
    mean = data.mean(axis=1, keepdims=True)
    std = data.std(axis=1, keepdims=True)
    std_safe = np.where(std == 0, 1.0, std)  # guard against flat/dead channels
    normalized = (data - mean) / std_safe
    return normalized, mean.flatten(), std.flatten()


def zscore_apply(data, mean, std):
    """
    Channel-wise Z-score normalization using FIXED, externally-supplied
    mean/std (e.g. from compute_patient_calibration()), rather than
    computing them from `data` itself.

    Parameters
    ----------
    data : np.ndarray, shape (n_channels, n_samples)
    mean : np.ndarray, shape (n_channels,)
    std  : np.ndarray, shape (n_channels,)

    Returns
    -------
    normalized : np.ndarray, shape (n_channels, n_samples)
    """
    mean = np.asarray(mean).reshape(-1, 1)
    std = np.asarray(std).reshape(-1, 1)
    std_safe = np.where(std == 0, 1.0, std)
    return (data - mean) / std_safe


# ---------------------------------------------------------------------------
# 4.5 Fixed per-patient calibration (from interictal segments only)
# ---------------------------------------------------------------------------
def _load_filtered_data(edf_path, channels=CHANNELS, filter_mode=DEFAULT_FILTER_MODE):
    """Load + resample + filter an .edf, returning (n_channels, n_samples)
    data in volts, PRE-normalization, plus the sampling rate. The filter chain
    MUST be the same one used when the windows are processed, otherwise the
    calibration mean/std describe a different signal than the one they normalize."""
    raw = load_edf(edf_path, channels=channels)
    sfreq = raw.info['sfreq']
    if sfreq != TARGET_SFREQ:
        raw.resample(TARGET_SFREQ, verbose='ERROR')
    return filter_data(raw, filter_mode), TARGET_SFREQ


def collect_interictal_samples(edf_path, summary_path, edf_filename=None,
                                channels=CHANNELS, preictal_sec=PREICTAL_SEC,
                                postictal_sec=POSTICTAL_SEC,
                                filter_mode=DEFAULT_FILTER_MODE):
    """
    Load ONE .edf file (filtered, NOT normalized) and return only the
    sample columns that fall in that file's Interictal periods -- i.e.
    excluding every seizure's Preictal/Ictal/Postictal window. If the file
    has no seizures, the entire recording is returned.

    Returns
    -------
    np.ndarray, shape (n_channels, n_interictal_samples) -- may have 0
    columns if the whole file falls inside pre/ictal/postictal windows.
    """
    if edf_filename is None:
        edf_filename = edf_path.split('/')[-1]

    data, sfreq = _load_filtered_data(edf_path, channels=channels, filter_mode=filter_mode)
    n_channels, n_samples = data.shape

    seizures = parse_seizure_summary(summary_path, edf_filename)
    if not seizures:
        return data

    sample_times = np.arange(n_samples) / sfreq
    is_interictal = np.ones(n_samples, dtype=bool)
    for onset, offset in seizures:
        preictal_start = onset - preictal_sec
        postictal_end = offset + postictal_sec
        in_event_window = (sample_times >= preictal_start) & (sample_times <= postictal_end)
        is_interictal &= ~in_event_window

    return data[:, is_interictal]


def compute_patient_calibration(edf_summary_pairs, channels=CHANNELS,
                                 preictal_sec=PREICTAL_SEC, postictal_sec=POSTICTAL_SEC,
                                 trim_pct=0.05, filter_mode=DEFAULT_FILTER_MODE):
    """
    Compute FIXED per-patient Z-score calibration constants from seizure-free
    (Interictal-only) segments pooled across ALL of a patient's recordings --
    per the hardware calibration spec (Block B, Phase 1): sort values, trim
    `trim_pct` from each tail to reject artifacts, then take the trimmed
    mean/std. These constants should then be reused (via zscore_apply) for
    EVERY recording of that patient, seizure or not.

    Parameters
    ----------
    edf_summary_pairs : list[(edf_path, summary_path, edf_filename_or_None)]
        Every .edf belonging to ONE patient, paired with its summary file.
    trim_pct : float
        Fraction trimmed from each tail before computing mean/std (default
        0.05 = trim 5% off each end, matching the hardware calibration doc).

    Returns
    -------
    mean : np.ndarray, shape (n_channels,)
    std  : np.ndarray, shape (n_channels,)
    n_interictal_samples : int -- total samples the calibration was fit on
        (useful to sanity-check you didn't calibrate off almost nothing)
    """
    chunks = []
    for edf_path, summary_path, edf_filename in edf_summary_pairs:
        chunk = collect_interictal_samples(
            edf_path, summary_path, edf_filename=edf_filename,
            channels=channels, preictal_sec=preictal_sec, postictal_sec=postictal_sec,
            filter_mode=filter_mode,
        )
        if chunk.shape[1] > 0:
            chunks.append(chunk)

    if not chunks:
        raise ValueError(
            "No interictal samples found across the given recordings -- "
            "cannot compute a patient calibration. Check preictal/postictal "
            "window sizes and seizure timestamps."
        )

    pooled = np.concatenate(chunks, axis=1)  # (n_channels, total_interictal_samples)
    n_channels = pooled.shape[0]

    mean = np.zeros(n_channels, dtype=np.float64)
    std = np.zeros(n_channels, dtype=np.float64)
    for ch in range(n_channels):
        vals = np.sort(pooled[ch])
        n = len(vals)
        k = int(n * trim_pct)
        trimmed = vals[k: n - k] if n - 2 * k > 0 else vals
        mean[ch] = trimmed.mean()
        std[ch] = trimmed.std()

    return mean, std, pooled.shape[1]


# ---------------------------------------------------------------------------
# 5. Windowing
# ---------------------------------------------------------------------------
def segment_windows(data, sfreq=TARGET_SFREQ, window_sec=WINDOW_SEC, overlap=DEFAULT_OVERLAP):
    """
    Segment (n_channels, n_samples) data into overlapping fixed-length windows.

    Returns
    -------
    windows      : np.ndarray, shape (n_windows, n_channels, window_len)
    window_times : np.ndarray, shape (n_windows,) -- start time of each window, in seconds
    """
    window_len = int(round(window_sec * sfreq))
    step = int(round(window_len * (1 - overlap)))
    step = max(step, 1)

    n_channels, n_samples = data.shape
    starts = np.arange(0, n_samples - window_len + 1, step)

    windows = np.stack([data[:, s:s + window_len] for s in starts], axis=0)
    window_times = starts / sfreq
    return windows, window_times


# ---------------------------------------------------------------------------
# 5.5 Per-window feature extraction
# ---------------------------------------------------------------------------
def _hjorth_params(sig):
    """Hjorth Activity (variance), Mobility, and Complexity for a 1D signal."""
    activity = np.var(sig)
    d1 = np.diff(sig)
    d2 = np.diff(d1)
    var_d1 = np.var(d1)
    var_d2 = np.var(d2)

    mobility = np.sqrt(var_d1 / activity) if activity > 0 else 0.0
    mobility_d1 = np.sqrt(var_d2 / var_d1) if var_d1 > 0 else 0.0
    complexity = (mobility_d1 / mobility) if mobility > 0 else 0.0
    return activity, mobility, complexity


def _zero_crossing_rate(sig):
    """Fraction of adjacent-sample sign changes in the signal."""
    signs = np.sign(sig)
    signs[signs == 0] = 1  # treat exact zeros as positive to avoid spurious crossings
    crossings = np.sum(np.abs(np.diff(signs)) > 0)
    return crossings / len(sig)


def _theta_alpha_ratio(sig, sfreq, theta_band=THETA_BAND, alpha_band=ALPHA_BAND):
    """Ratio of Theta (4-8 Hz) to Alpha (8-13 Hz) band power, via Welch's PSD."""
    nperseg = min(len(sig), 256)
    freqs, psd = welch(sig, fs=sfreq, nperseg=nperseg)

    theta_mask = (freqs >= theta_band[0]) & (freqs < theta_band[1])
    alpha_mask = (freqs >= alpha_band[0]) & (freqs < alpha_band[1])

    theta_power = np.sum(psd[theta_mask])
    alpha_power = np.sum(psd[alpha_mask])
    return theta_power / alpha_power if alpha_power > 0 else 0.0


def _line_length(sig):
    """Normalized sum of absolute first differences (amplitude-frequency proxy).
    Higher values indicate rapid amplitude changes -- characteristic of seizure
    onset and epileptiform discharges."""
    return np.sum(np.abs(np.diff(sig))) / len(sig)


def _kurtosis(sig):
    """Excess kurtosis (Fisher definition: normal distribution = 0).
    Positive kurtosis indicates heavy tails / sharp peaks -- typical of
    epileptiform spikes and transient waveforms."""
    return float(scipy_kurtosis(sig, fisher=True, bias=False))


def _higuchi_fd(sig, k_max=6):
    """
    Higuchi Fractal Dimension of a 1D signal.

    Measures the complexity / self-similarity of the waveform. Higher FD
    indicates more complex, irregular signals -- preictal EEG tends to show
    increased fractal dimension as cortical dynamics destabilize before seizure.

    Parameters
    ----------
    sig : 1D array
    k_max : int, default 6
        Maximum interval (lag) for the algorithm. k_max=6 is standard for
        EEG at 256 Hz with 1-second windows.
    """
    N = len(sig)
    L = np.zeros(k_max)

    for k in range(1, k_max + 1):
        Lk_sum = 0.0
        valid_m = 0
        for m in range(1, k + 1):
            # Sub-sampled series: sig[m-1], sig[m-1+k], sig[m-1+2k], ...
            idx = np.arange(m - 1, N, k)
            if len(idx) < 2:
                continue
            n_seg = len(idx) - 1
            # Normalized length for this (m, k)
            Lmk = np.sum(np.abs(np.diff(sig[idx]))) * (N - 1) / (n_seg * k)
            Lk_sum += Lmk
            valid_m += 1
        L[k - 1] = Lk_sum / k if valid_m > 0 else 0.0

    # FD = slope of log(L(k)) vs log(1/k)
    valid_mask = L > 0
    if valid_mask.sum() < 2:
        return 0.0

    ks = np.arange(1, k_max + 1, dtype=float)[valid_mask]
    Ls = L[valid_mask]

    x = np.log(1.0 / ks)
    y = np.log(Ls)

    # Least-squares slope
    n = len(x)
    slope = (n * np.dot(x, y) - x.sum() * y.sum()) / \
            (n * np.dot(x, x) - x.sum() ** 2)
    return float(slope)


def _band_power_ratio(sig, sfreq, band_num, band_den):
    """Generic ratio of power in band_num to power in band_den, via Welch PSD."""
    nperseg = min(len(sig), 256)
    freqs, psd = welch(sig, fs=sfreq, nperseg=nperseg)

    num_mask = (freqs >= band_num[0]) & (freqs < band_num[1])
    den_mask = (freqs >= band_den[0]) & (freqs < band_den[1])

    num_power = np.sum(psd[num_mask])
    den_power = np.sum(psd[den_mask])
    return num_power / den_power if den_power > 0 else 0.0


def _gamma_beta_ratio(sig, sfreq):
    """Ratio of Gamma (30-45 Hz) to Beta (13-30 Hz) band power.
    Elevated gamma/beta suggests increased high-frequency cortical activity,
    often seen in preictal and ictal states."""
    return _band_power_ratio(sig, sfreq, GAMMA_BAND, BETA_BAND)


def _theta_beta_ratio(sig, sfreq):
    """Ratio of Theta (4-8 Hz) to Beta (13-30 Hz) band power.
    Higher theta/beta indicates slowing of dominant frequencies -- associated
    with preictal state transitions."""
    return _band_power_ratio(sig, sfreq, THETA_BAND, BETA_BAND)


def _beta_alpha_ratio(sig, sfreq):
    """Ratio of Beta (13-30 Hz) to Alpha (8-13 Hz) band power.
    Elevated beta/alpha indicates increased cortical arousal and desynchronization
    -- often observed during preictal state transitions as the brain shifts from
    resting (alpha-dominant) to pre-seizure (beta-dominant) dynamics."""
    return _band_power_ratio(sig, sfreq, BETA_BAND, ALPHA_BAND)


# Dispatch table mapping feature name -> extraction function.
# Functions that need sfreq accept it as a keyword argument.
_FEATURE_EXTRACTORS = {
    'hjorth_activity':    lambda sig, sfreq: _hjorth_params(sig)[0],
    'hjorth_mobility':    lambda sig, sfreq: _hjorth_params(sig)[1],
    'hjorth_complexity':  lambda sig, sfreq: _hjorth_params(sig)[2],
    'zero_crossing_rate': lambda sig, sfreq: _zero_crossing_rate(sig),
    'theta_alpha_ratio':  lambda sig, sfreq: _theta_alpha_ratio(sig, sfreq),
    'kurtosis':           lambda sig, sfreq: _kurtosis(sig),
    'line_length':        lambda sig, sfreq: _line_length(sig),
    'higuchi_fd':         lambda sig, sfreq: _higuchi_fd(sig),
    'gamma_beta_ratio':   lambda sig, sfreq: _gamma_beta_ratio(sig, sfreq),
    'theta_beta_ratio':   lambda sig, sfreq: _theta_beta_ratio(sig, sfreq),
    'beta_alpha_ratio':   lambda sig, sfreq: _beta_alpha_ratio(sig, sfreq),
}


def extract_window_features(window, sfreq=TARGET_SFREQ,
                            feature_set=DEFAULT_FEATURE_SET):
    """
    Compute per-channel features for one window and flatten across channels.

    Parameters
    ----------
    window : np.ndarray, shape (n_channels, window_len)
    feature_set : str, one of 'A', 'B', 'C', 'D'

    Returns
    -------
    np.ndarray, shape (n_channels * n_features_per_channel,)
    """
    feat_names = FEATURE_SETS[feature_set]
    feats = []
    for ch_idx in range(window.shape[0]):
        sig = window[ch_idx]
        # Compute Hjorth params once (shared across activity/mobility/complexity)
        hjorth = None
        for fname in feat_names:
            if fname.startswith('hjorth_') and hjorth is None:
                hjorth = _hjorth_params(sig)
            if fname == 'hjorth_activity':
                feats.append(hjorth[0])
            elif fname == 'hjorth_mobility':
                feats.append(hjorth[1])
            elif fname == 'hjorth_complexity':
                feats.append(hjorth[2])
            else:
                feats.append(_FEATURE_EXTRACTORS[fname](sig, sfreq))
    return np.array(feats, dtype=np.float32)


def extract_features(windows, sfreq=TARGET_SFREQ,
                     feature_set=DEFAULT_FEATURE_SET):
    """
    Vectorize extract_window_features() over a batch of windows.

    Parameters
    ----------
    windows : np.ndarray, shape (n_windows, n_channels, window_len)
    feature_set : str, one of 'A', 'B', 'C', 'D'

    Returns
    -------
    np.ndarray, shape (n_windows, n_channels * n_features_per_channel)
    """
    return np.stack(
        [extract_window_features(w, sfreq=sfreq, feature_set=feature_set)
         for w in windows],
        axis=0,
    )


# ---------------------------------------------------------------------------
# 6. Labeling
# ---------------------------------------------------------------------------
def label_windows(window_times, window_sec, seizures,
                   preictal_sec=PREICTAL_SEC, postictal_sec=POSTICTAL_SEC):
    """
    Assign one of {Interictal, Preictal, Ictal, Postictal} to each window,
    based on the window's center timestamp.

    Parameters
    ----------
    window_times : np.ndarray  -- start time (sec) of each window
    window_sec   : float       -- window duration in seconds
    seizures     : list[(onset_sec, offset_sec)]

    Returns
    -------
    labels     : np.ndarray[str], shape (n_windows,)
    label_ids  : np.ndarray[int], shape (n_windows,)  -- via LABEL_MAP
    """
    centers = window_times + window_sec / 2.0
    labels = np.full(centers.shape, 'Interictal', dtype=object)

    for onset, offset in seizures:
        preictal_start = onset - preictal_sec
        postictal_end = offset + postictal_sec

        is_preictal = (centers >= preictal_start) & (centers < onset)
        is_ictal = (centers >= onset) & (centers <= offset)
        is_postictal = (centers > offset) & (centers <= postictal_end)

        # Ictal takes priority over any conflicting pre/postictal assignment
        # from a neighboring seizure (back-to-back seizure case).
        labels[is_preictal & (labels != 'Ictal')] = 'Preictal'
        labels[is_postictal & (labels != 'Ictal')] = 'Postictal'
        labels[is_ictal] = 'Ictal'

    label_ids = np.array([LABEL_MAP[l] for l in labels])
    return labels, label_ids


def label_windows_fuzzy(window_times, window_sec, seizures,
                        preictal_sec=PREICTAL_SEC, postictal_sec=POSTICTAL_SEC,
                        ambig_sec=AMBIG_SEC, min_preictal_conf=MIN_PREICTAL_CONF):
    """
    Soft [Interictal, Preictal, Ictal, Postictal] targets -- vectorised port of
    the seniors' `GlobalTimeline.get_label` (final_tcn_code_seniors.py), applied
    per file, using each window's CENTER time.

        ictal                   [0, 0, 1, 0]
        0 < dist <= ambig_sec   [0, .4, .6, 0]    (dist = onset - t)
        ambig_sec < dist <= preictal_sec:
                                conf = max(min_preictal_conf, 1 - dist/preictal_sec)
                                [1-conf, conf, 0, 0]
        offset < t <= offset + postictal_sec
                                [0, 0, 0, 1]
        else                    [1, 0, 0, 0]

    Overlaps (several seizures): ictal > ambiguous > preictal ramp (measured to the
    NEXT onset) > postictal > interictal.

    Returns
    -------
    soft      : (n_windows, 4) float32, rows sum to 1
    label_ids : (n_windows,) int  -- argmax of soft (the seniors' evaluation used this)
    """
    centers = np.asarray(window_times, dtype=np.float64) + window_sec / 2.0
    n = len(centers)
    soft = np.zeros((n, 4), dtype=np.float32)
    soft[:, 0] = 1.0

    is_post = np.zeros(n, dtype=bool)
    is_ictal = np.zeros(n, dtype=bool)
    dist_next = np.full(n, np.inf)
    for onset, offset in seizures:
        is_post |= (centers > offset) & (centers <= offset + postictal_sec)
        is_ictal |= (centers >= onset) & (centers <= offset)
        d = onset - centers
        in_pre = (d > 0) & (d <= preictal_sec)
        dist_next = np.where(in_pre, np.minimum(dist_next, d), dist_next)

    is_pre = np.isfinite(dist_next)
    soft[is_post] = (0.0, 0.0, 0.0, 1.0)

    conf = np.maximum(min_preictal_conf, 1.0 - dist_next[is_pre] / preictal_sec)
    soft[is_pre, 0] = 1.0 - conf
    soft[is_pre, 1] = conf
    soft[is_pre, 2] = 0.0
    soft[is_pre, 3] = 0.0

    is_ambig = is_pre & (dist_next <= ambig_sec)
    soft[is_ambig] = (0.0, 0.4, 0.6, 0.0)

    soft[is_ictal] = (0.0, 0.0, 1.0, 0.0)

    return soft, soft.argmax(axis=1).astype(np.int64)


def make_labels(window_times, window_sec, seizures, scheme=DEFAULT_LABEL_SCHEME,
                preictal_sec=PREICTAL_SEC, postictal_sec=POSTICTAL_SEC,
                ambig_sec=AMBIG_SEC):
    """
    Single entry point used by every pipeline. Always returns (soft, label_ids):
    for scheme='hard' `soft` is just the one-hot of the hard label, so downstream
    code can treat both schemes identically.
    """
    if scheme == 'fuzzy':
        return label_windows_fuzzy(window_times, window_sec, seizures,
                                   preictal_sec=preictal_sec,
                                   postictal_sec=postictal_sec,
                                   ambig_sec=ambig_sec)
    if scheme == 'hard':
        _, label_ids = label_windows(window_times, window_sec, seizures,
                                     preictal_sec=preictal_sec,
                                     postictal_sec=postictal_sec)
        soft = np.eye(4, dtype=np.float32)[label_ids]
        return soft, label_ids.astype(np.int64)
    raise ValueError(f"Unknown label_scheme '{scheme}'. Choose from {LABEL_SCHEMES}.")


# ---------------------------------------------------------------------------
# 7. Full pipeline
# ---------------------------------------------------------------------------
def preprocess_recording(edf_path, summary_path, edf_filename=None,
                          channels=CHANNELS, overlap=DEFAULT_OVERLAP,
                          preictal_sec=PREICTAL_SEC, postictal_sec=POSTICTAL_SEC,
                          feature_set=DEFAULT_FEATURE_SET,
                          calibration_mean=None, calibration_std=None,
                          window_sec=WINDOW_SEC, filter_mode=DEFAULT_FILTER_MODE,
                          label_scheme=DEFAULT_LABEL_SCHEME, ambig_sec=AMBIG_SEC):
    """
    Run the full pipeline on a single .edf recording.

    Parameters
    ----------
    calibration_mean, calibration_std : np.ndarray, shape (n_channels,), optional
        Fixed per-patient calibration constants from
        compute_patient_calibration(), fit on interictal-only segments
        pooled across the patient's recordings. If provided, both must be
        given together and normalization uses zscore_apply() with these
        fixed values (recommended -- matches the hardware calibration spec).
        If omitted, falls back to the OLD per-file behavior: mean/std are
        computed from this file alone via zscore_normalize(), which biases
        the calibration if this particular file contains a seizure. This
        fallback exists for standalone single-file CLI use only; multi-file
        pipelines (build_train_test.py) should always pass calibration
        constants explicitly.

    Returns a dict with windows, integer + string labels, soft labels (one-hot when
    label_scheme='hard'), normalization stats, and metadata -- ready to hand to a
    TCN training loop.
    """
    if (calibration_mean is None) != (calibration_std is None):
        raise ValueError("Provide both calibration_mean and calibration_std, or neither.")

    if edf_filename is None:
        edf_filename = edf_path.split('/')[-1]

    raw = load_edf(edf_path, channels=channels)

    sfreq = raw.info['sfreq']
    if sfreq != TARGET_SFREQ:
        raw.resample(TARGET_SFREQ, verbose='ERROR')

    data = filter_data(raw, filter_mode)  # (n_channels, n_samples), volts

    if calibration_mean is not None:
        ch_mean, ch_std = np.asarray(calibration_mean), np.asarray(calibration_std)
        data = zscore_apply(data, ch_mean, ch_std)
    else:
        print(f"  [preprocess_recording] WARNING: no calibration_mean/std passed for "
              f"{edf_filename} -- falling back to per-file z-score (biased if this "
              f"file contains a seizure). Pass fixed per-patient calibration instead.")
        data, ch_mean, ch_std = zscore_normalize(data)

    raw_windows, window_times = segment_windows(data, sfreq=TARGET_SFREQ,
                                                window_sec=window_sec, overlap=overlap)
    n_feats = get_n_features(feature_set, channels=channels)
    features = extract_features(raw_windows, sfreq=TARGET_SFREQ,
                                feature_set=feature_set)  # (n_windows, n_feats)

    seizures = parse_seizure_summary(summary_path, edf_filename)
    soft_labels, label_ids = make_labels(
        window_times, window_sec, seizures, scheme=label_scheme,
        preictal_sec=preictal_sec, postictal_sec=postictal_sec, ambig_sec=ambig_sec,
    )
    labels = np.array([ID_TO_LABEL[i] for i in label_ids], dtype=object)

    feat_names = get_feature_names(feature_set, channels=channels)
    return {
        'windows': features.astype(np.float32),        # (n_windows, n_feats) -- feature vectors, NOT raw samples
        'labels': labels,                                # string labels
        'label_ids': label_ids,                           # int labels per LABEL_MAP (argmax of soft_labels)
        'soft_labels': soft_labels,                        # (n_windows, 4) float32 targets
        'window_times': window_times,                      # start time (s) of each window
        'channel_mean': ch_mean,                            # (n_channels,) pre-normalization mean
        'channel_std': ch_std,                               # (n_channels,) pre-normalization std
        'channels': channels,
        'feature_names': feat_names,                          # column order for the feature vector
        'feature_set': feature_set,                           # which feature set was used
        'filter_mode': filter_mode,
        'label_scheme': label_scheme,
        'window_sec': window_sec,
        'seizures': seizures,
        'label_map': LABEL_MAP,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Preprocess a CHB-MIT .edf recording for TCN input.")
    parser.add_argument('--edf', required=True, help="Path to the .edf file")
    parser.add_argument('--summary', required=True, help="Path to the CHB-MIT *-summary.txt file")
    parser.add_argument('--out', required=True, help="Output .npz path")
    parser.add_argument('--overlap', type=float, default=DEFAULT_OVERLAP,
                         help="Fractional overlap between consecutive windows (default 0.5)")
    parser.add_argument('--preictal-min', type=float, default=PREICTAL_SEC / 60,
                         help="Minutes before onset labeled Preictal (default 30)")
    parser.add_argument('--postictal-min', type=float, default=POSTICTAL_SEC / 60,
                         help="Minutes after offset labeled Postictal (default 30)")
    parser.add_argument('--feature_set', type=str, default=DEFAULT_FEATURE_SET,
                         choices=list(FEATURE_SETS.keys()),
                         help="Feature set to extract: A (baseline 5), B (swap ZCR+θ/α "
                              "for K+LL), C (6: +θ/α+K+LL), D (6: +ZCR+K+LL). Default: A")
    parser.add_argument('--channel_set', type=str, default=DEFAULT_CHANNEL_SET,
                         choices=list(CHANNEL_SETS.keys()),
                         help="Channel set: a (original bilateral frontal+midline), "
                              "b (temporal/seizure-sensitive). Default: a")
    parser.add_argument('--window_sec', type=float, default=WINDOW_SEC,
                         help="Window length in seconds (default 4.0; hop = window*(1-overlap))")
    parser.add_argument('--filter_mode', type=str, default=DEFAULT_FILTER_MODE,
                         choices=list(FILTER_MODES),
                         help="'causal_iir' (default): Butterworth 0.5-80 Hz + 60 Hz notch, "
                              "forward-only. 'fir_zero_phase': legacy MNE FIR 0.5-45 Hz.")
    parser.add_argument('--label_scheme', type=str, default=DEFAULT_LABEL_SCHEME,
                         choices=list(LABEL_SCHEMES),
                         help="'fuzzy' (default, seniors' soft labels) or 'hard' (one-hot).")
    args = parser.parse_args()

    channels = get_channels(args.channel_set)
    print(f"Channel set: {args.channel_set} -> {channels}")
    print(f"Feature set: {args.feature_set} "
          f"({len(FEATURE_SETS[args.feature_set])} features/channel, "
          f"{get_n_features(args.feature_set, channels=channels)} total)")

    result = preprocess_recording(
        args.edf, args.summary,
        channels=channels,
        overlap=args.overlap,
        preictal_sec=args.preictal_min * 60,
        postictal_sec=args.postictal_min * 60,
        feature_set=args.feature_set,
        window_sec=args.window_sec,
        filter_mode=args.filter_mode,
        label_scheme=args.label_scheme,
    )

    np.savez_compressed(
        args.out,
        windows=result['windows'],
        label_ids=result['label_ids'],
        soft_labels=result['soft_labels'],
        labels=result['labels'],
        window_times=result['window_times'],
        channel_mean=result['channel_mean'],
        channel_std=result['channel_std'],
        channels=np.array(result['channels']),
        feature_names=np.array(result['feature_names']),
    )

    unique, counts = np.unique(result['labels'], return_counts=True)
    print(f"Saved {result['windows'].shape[0]} windows of shape {result['windows'].shape[1:]} to {args.out}")
    print("Label distribution:", dict(zip(unique, counts)))


if __name__ == '__main__':
    main()