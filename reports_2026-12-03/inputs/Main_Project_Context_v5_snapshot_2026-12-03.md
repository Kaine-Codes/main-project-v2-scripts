# EEG Seizure Classification — MASTER CONTEXT (v5)

**Last updated:** 2026-12-01 (night) · v5 adds the results of exp_022–039 (CHB08 baselines, channel-set d, standard-conv ablation, 50-epoch reference, full CHB10 run), the deductions drawn from them (§6.6–6.10), decisions made by experiment (§2.6), the CHB10/download tooling, and an updated plan (§7).
**Supersedes v4** (and v2/v3). Everything from v4 is kept; superseded statements are marked, not deleted. The file in the project may still be named `Main_Project_Context_v2.md`/`_v4.md`; replace it with this one.
**Discard v2, v3 and v4 everywhere they were shared.**
**Audience:** the owner and every AI assistant on this project (Claude, Argon, GPT 6 Luna, …).

## How to use this file (assistants: read first)
1. **§2 is the source of truth.** LOCKED = never change without the owner's explicit instruction. PROPOSED = not approved yet: offer as an option, don't silently build on it.
2. **Evidence tags:** [verified] = read in code or reproduced by running it · [owner] = reported by the owner, results not visible to assistants · [inferred] = reconstructed, double-check · [Claude analysis] = a calculation or interpretation, not tested by an experiment.
3. **Standing instruction from the owner (2026-11-26): do NOT recommend loss-weight tuning or architecture tuning as the next step.**
4. **Read §6.3 (corrections to common misreadings) before interpreting any result.**
5. **Execution (owner, updated 2026-12-01): the owner runs every experiment manually** (Antigravity is no longer used) and pastes or uploads the result files; Claude writes code and gives exact commands. Claude cannot run anything on the real data. Never present a number as measured unless the owner pasted the output.
6. The owner wants to understand every step ("I've been doing things blindly"): explain *why*, go step by step, name the file/function you touch, never refactor silently, and log changes in §16.
7. **Stale text warning:** several help strings/docstrings in the code are out of date (e.g. `pipeline_patient.py --window_sec` help says "default 1.0" but the real default is 4.0; `eeg_tcn.py`'s header still talks about 25 features). **Trust code defaults and §5, not help strings.**

---

## 0. TL;DR (2026-12-01)
- **Goal:** real-time 4-state EEG classifier (0 Interictal, 1 Preictal, 2 Ictal, 3 Postictal) on **ADS1299 (8-ch) + Raspberry Pi 5 (16 GB)**. Deadline ≈ **10 weeks** (≈ mid-Feb 2027). **Hardware not ordered yet.**
- **Chosen model (frozen 2026-12-01, before CHB10 was run; raw normalization dropped 2026-12-02, D8):** causal TCN, depthwise-separable convs, 23,940 params, **channel set c** (8 ch), feature set F (10/ch → 80 inputs), 4 s/2 s windows, 120-window (4-min) sequences, decision every 8 s, soft labels 20/10 min, `inter_ratio 1`, 50 epochs, seeds 42/123/2026. **Reporting rule (pre-declared): primary = fixed threshold 0.5, secondary = val@1; threshold sweeps are diagnostic only.**
- **Headline results (strict SOP 20 min, LOSO × 3 seeds, raw scores):**
  - **CHB08** (5 seizures, exp_030): **0.80 @ 0.78 FA/h** at thr 0.5 (4.0/5 per seed, lead ≈ 16 min); val@1 0.53 @ 0.73.
  - **CHB10** (7 seizures, exp_038): **0.81 @ 0.91 FA/h** at thr 0.5 (5.7/7 per seed, lead ≈ 15 min); val@1 **0.76 @ 0.84**.
  - ⇒ consistent ≈ 0.8 strict sensitivity at < 1 FA/h on two patients; ≈ 3× the chance hit rate for that FA rate. FA/h ≈ 0.8–0.9 still means ≈ 20 false alarms/day — not clinically deployable as an alarm; fine as a research/demo result.
- **Key deductions (§6.10):** channel set c kept (set d no better); depthwise convs kept (standard conv no better on either patient); one-window LR/RF match the TCN on CHB08 (3 training seizures) but the TCN is best on CHB10 (≈ 6 training seizures) at validation-chosen thresholds and at low FA/h; validation-chosen thresholds are the weakest link; naive 4-min summary features for LR/RF are not a reliable win; one "hard" seizure per patient (chb08_11, chb10_12) is detected ictally but never warned.
- **Next (proposed, §7):** freeze the model; make the signal chain deployment-consistent (250 Hz, 50 Hz notch) and re-run the frozen config on CHB08 + CHB10 once; build the Pi streaming/replay path; cheap evaluation-only extras (SOP-30 re-score, alarm-duration/`persist_n` analysis). Owner has another topic to raise next.
- **Locked:** 4 s windows · 250 Hz (device) · ≤ 8 channels · Pi 5 16 GB. **Execution:** the owner runs everything manually (or via Claude Code in the scripts folder); assistants write code and commands.

### 0.1 Previous TL;DR (v4, 2026-11-30) — kept for history
- **Goal:** real-time 4-state EEG classifier (0 Interictal, 1 Preictal, 2 Ictal, 3 Postictal) on **ADS1299 (8-ch) + Raspberry Pi 5 (16 GB)**. Deadline ≈ **11 weeks** (≈ mid-Feb 2027). **Hardware not ordered yet** (college funding delay).
- **Code state:** the "frozen config" is implemented — 4 s / 2 s windows, causal Butterworth 0.5–80 Hz + 60 Hz notch, fuzzy soft labels (20 min pre / 10 min post, cross-file), per-patient raw z-score + feature RobustScaler, ≈ 22–24 k-parameter causal TCN (LayerNorm, last-timestep readout), **strict event-level evaluation**, **leave-one-seizure-out (LOSO) × 3 seeds**.
- **Configuration actually used by exp_019–021 [verified from `chb08_config.json` + READMEs]:** data dir `4s_windows_v4`, **channel set c (8 channels)**, **feature set F (10/ch) → 80 inputs**, causal_iir filter, fuzzy labels, cross-file labels on, seq_len 120 / stride 4, RobustScaler, soft targets, no class weights, `recalibrated_per_fold=False`, seeds 42/123/2026. **19 EDFs** were used (not 20; `chb08_14` is absent), 5 folds.
- **Results (CHB08 LOSO, thr 0.5, strict, 20-min window) [owner/READMEs]:** exp_019 (balanced to the Preictal count) **0.73 ± 0.12** (3.7/5) at **0.82 FA/h**, lead ≈ 16 min; exp_020 (`inter_ratio 5`) 0.33 @ 0.62 FA/h; exp_021 (`inter_ratio 0` = keep ALL interictal) 0.07 @ 0.38 FA/h. **Nothing tried beat exp_019.** exp_019 used 60 epochs, 020/021 used 50 (a confound, §6.2).
- **Working hypothesis (unproven):** the bottleneck is **only 3 training seizures per fold**, not the amount of normal EEG.
- **Approved plan (owner, 2026-11-27):** (1) multi-recording **channel analysis first** (exploratory + fold-safe) and re-settle the channel set → (2) LR/RF baselines under the same LOSO → remaining experiments (CHB10 frozen config, SOP-30 re-score, channel-set ablation) → Pi-side code in parallel. Scripts for (1) and (2) are written but **not yet run**. See §7.
- **Locked:** 4 s windows · 250 Hz (device) · ≤ 8 channels · Pi 5 16 GB.

---

## 1. Project at a glance
| | |
|---|---|
| **Goal** | Funded hardware project: real-time 4-state EEG classification (early *preictal* warning is the interesting part) plus a dashboard. |
| **Hardware (not ordered)** | TI **ADS1299EEGFE-PDK** (8-channel 24-bit EEG front-end kit): https://www.digikey.in/en/products/detail/texas-instruments/ADS1299EEGFEPDK/3661882 · **Raspberry Pi 5, 16 GB**: https://robu.in/product/raspberry-pi-5-model-16gbram/ . A custom IC is a far-future idea — **out of scope**. |
| **Time** | ≈ 11 weeks left. A full semester passed with nothing ordered; the guide keeps citing "college finance" holds. |
| **Team** | Two sub-teams (Pi / ADS1299). They can do little without the board, so most work falls on the owner; the other teammate helps but communicates little. The faculty member ("miss") did the SHAP analysis and told the owner she had it working across multiple patients. |
| **Main worry** | The ADS1299 is unfamiliar and will take time to learn; no board means no hands-on practice. |
| **How experiments run** | Manually by the owner (since 2026-12-01; Antigravity dropped). Claude writes code + exact commands; results come back as pasted/uploaded files. |
| **Not now** | Dashboard (the seniors built a React one) and deployment polish — "once the model works". |

---

## 2. Decisions register

### 2.1 LOCKED (owner-confirmed)
| ID | Decision | Notes |
|---|---|---|
| L1 | **4 s windows, 50 % overlap (2 s hop)** | "WE HAVE TO USE 4S WINDOWS". Implemented. |
| L2 | **250 Hz on the device** | ADS1299 data rates are 250 / 500 / 1k / 2k / 4k / 8k / 16k SPS — no 256 Hz. Confirmed by the owner. **Not yet in code** (`TARGET_SFREQ = 256`). |
| L3 | **≤ 8 EEG channels** | ADS1299 = 8 differential inputs; the binding hardware constraint. |
| L4 | **4 classes** 0 Interictal / 1 Preictal / 2 Ictal / 3 Postictal | Project spec. |
| L5 | **Pi 5 16 GB ⇒ compute/RAM is not a binding limit on feature count.** | Budget = finish feature extraction for each 2 s hop before the next hop arrives. Limit features for overfitting reasons (tiny seizure data), not Pi load. |
| L6 | **Do not recommend loss-weight or architecture tuning as the next step.** | Owner's standing instruction, 2026-11-26. |

### 2.2 Already implemented in code (the "frozen config") [verified]
4 s/2 s windows · causal IIR filter chain · fuzzy soft labels 20/10 with cross-file labelling · per-patient raw z-score **and** feature RobustScaler (LOSO default) · event-level evaluation with strict rules · LOSO × 3 seeds · ensemble / prior-correction / re-score (`--only_eval`) tooling · unit tests for the alarm rules. Details: §5.

### 2.3 Still to do from the signal-chain agenda (not yet in code)
250 Hz resampling (`TARGET_SFREQ`), 50 Hz notch (`NOTCH_FREQ = 60.0` now; India = 50 Hz), and streaming parity on the Pi: windows must be built from a ring buffer of *continuously filtered* samples (training filters whole files with continuous state).

### 2.4 APPROVED PLAN — owner, 2026-11-27 (supersedes the 2026-11-26 proposal)
**Status 2026-12-01:** 1 channel analysis ✓ (§11.2) · 2 LR/RF baselines ✓ CHB08 + CHB10 · 3 channel-set ablation ✓ (set d vs c, §6.7) · 4 CHB10 ✓ (§6.8) · 5 SOP-30 ✗ not run · 6 open · 7 TCN audit ✓; extra: standard-conv ablation ✓ (both patients), 50-epoch exp_019 rerun ✓ (exp_030).
Order given by the owner: **channel analysis first → re-settle the best channels → then the other experiments**; baselines written alongside.
1. **Multi-recording channel analysis** (`channel_analysis_multi.py`): all 5 CHB08 seizure files + the seizure-free files, per-file effect sizes, timing-matched null, redundancy, candidate 8-channel sets; **exploratory mode (hypotheses only) and fold-safe mode (training files only)**. Details §11.
2. **LR / RF baselines** (`baseline_logistic_regression.py`, `baseline_random_forest.py`): per-window, same LOSO/balancing/evaluator (§5.7). Run on the CURRENT channel set c first; re-run (cheap) on whichever channel set wins step 1.
3. **Channel-set ablation with the TCN** (change only the channel set; same folds/seeds/features). Needs data regenerated per candidate set (§7.1 #4).
4. **CHB10** with a frozen configuration chosen before looking at CHB10 test results (7 seizures; patient-specific, never pooled with CHB08).
5. **SOP-30 secondary re-score** of saved predictions (`run_loso.py --only_eval --sop_min 30`, labelled secondary; it also widens exclusion zones, so FA/h drops mechanically).
6. Stretch: pretrain on other patients → fine-tune. Pi-side code in parallel (§7.3).
7. **Task C (TCN maths audit) — DONE 2026-11-30**, see `TCN_MATH_AUDIT.md`: no bugs; causality, padding/chomp, RF (127, measured = formula), LayerNorm axis, residuals all verified by `test_tcn_math.py`. DSC saves only ~2.8x (24 k vs ~52 k params, bounded by K = 3, not by C_in as the docstring says); a standard-conv ablation is the controlled test if wanted. Evaluation decides every 8 s (seq_stride 4), so smooth_k 3 = 24 s; the device must match this.
Standing rules unchanged: no loss-weight/architecture tuning as a first response (L6); never choose thresholds/models/channels using test results; per-seizure results always kept.

### 2.5 Status of earlier (v2) proposals
Event-level metric ✓ done · labels 20/10 ✓ done · multi-seed + LOSO protocol ✓ done · readout = last timestep ✓ default · causal filter ✓ done · scope = patient-specific, CHB08 + CHB10 ✓ consistent with §2.4 · normalization 4-way ablation ✗ not run (both z-score and RobustScaler are active in LOSO) · feature set E vs F ✗ not run · channel-set comparison ✗ planned (§2.4 #4) · 250 Hz / 50 Hz / ring buffer ✗ (§2.3).

### 2.6 DECIDED BY EXPERIMENT (2026-12-01, owner-approved by running the plan)
| ID | Decision | Evidence |
|---|---|---|
| D1 | **Channel set c** stays (FT10-T8, T7-FT9, T8-P8-0, T7-P7, F8-T8, P8-O2, FP1-F7, F4-C4). Set d stays in code for reference only. | Channel analysis: nothing beats the null (§11.2); TCN set d 0.67 @ 1.04 vs c 0.80 @ 0.78 (§6.7). |
| D2 | **Depthwise-separable convolution** stays (default `--conv depthwise`). | Standard conv not better on CHB08 (0.73 vs 0.80) or CHB10 (0.62 vs 0.81 at thr 0.5; val@1 0.67 vs 0.76), with 2.2× the parameters. |
| D3 | **Frozen model = exp_030 configuration** (§0). 50 epochs is the reference; exp_019 (60 epochs) is superseded by exp_030. | 4/15 exp_019 checkpoints came from epochs 51–60; exp_030 reproduces exp_019 (0.80 @ 0.78 vs 0.73 @ 0.82). |
| D4 | **Reporting rule:** primary = fixed threshold 0.5; secondary = val@1; sweeps diagnostic only; per-seizure results always shown. | Declared before CHB10 was run. |
| D5 | **`inter_ratio 1`** (balanced to the Preictal count) stays. | exp_019–021: more interictal shifts scores down without improving sensitivity at matched FA/h. |
| D6 | **No synthetic EEG for training.** Synthetic signals only for code tests and the Pi replay harness. | A preictal signature that the channel analysis could not detect cannot be synthesised; copies of 3 training seizures add no independent variability. |
| D7 | **Experiments run manually by the owner** (Antigravity dropped); Claude Code may be used in the scripts folder for execution only (no code edits). | Owner, 2026-12-01. |
| D8 | **No raw-signal normalization** (`--raw_normalization none`); features are scaled only by the per-fold RobustScaler (as the seniors did, as the teacher advised). New references: **exp_040 (CHB08, `4s_windows_v4_noraw`)**, **exp_041 (CHB10, `4s_windows_chb10_noraw`)**. | Same seizures hit with the same leads on both patients; CHB08 0.80 @ 0.86 vs 0.80 @ 0.78; CHB10 0.86 @ 0.89 vs 0.81 @ 0.91; only ZCR inputs differ (by 1–2 crossings per window). Removes calibration leak (issue 4) and the device calibration step. |
| D9 | **Filter = option (a): causal 4th-order Butterworth band-pass 0.5–80 Hz + IIR notch at the mains frequency where the EEG was recorded** — 60 Hz for CHB-MIT training data, 50 Hz on the device (India). Owner choice, 2026-12-02. | Same chain as the seniors' code (0.5–80 Hz + 60 Hz notch). Each notch removes the local mains; harmonics (100/120 Hz) are above the 80 Hz band edge. The notch removes a ≈ 2 Hz slice inside the gamma band (at 60 Hz in training, 50 Hz on the device) — negligible. Remaining signal-chain change: 256 → 250 Hz resampling (L2). |


---

## 3. Hardware & deployment notes
- **ADS1299** [claim — verify in datasheet]: 8 channels, 24-bit, PGA gain up to 24, data rates 250 SPS … 16 kSPS, BIAS drive, SRB reference pins, lead-off detection. SPI frame = 24-bit status + 8 × 24-bit samples = 27 bytes. LSB = 2·VREF / Gain / 2²⁴ ≈ 22 nV at VREF 4.5 V, gain 24. Lead-off detection is the hardware answer to bad electrodes (the seniors' "focal rescue" is a software analogue).
- **Bipolar wiring:** each input is a differential pair, so each channel can be wired as a bipolar electrode pair (mimics CHB-MIT's bipolar montage). Electrodes shared by several channels (e.g. T8 in FT10-T8, T8-P8, F8-T8) must be wired to several inputs. 8 bipolar pairs is the practical route.
- **Mains:** 50 Hz (India) vs the 60 Hz notch used by seniors and by our code.
- **Pi 5 16 GB:** far more than needed (model ≈ 22 k parameters, buffers ≪ 1 GB). Time feature extraction on the Pi once (Higuchi loops may need numba/vectorisation).
- **Validation without seizure patients:** (a) *signal chain* — live EEG from a healthy volunteer (eyes-closed alpha 8–13 Hz, blinks, 50 Hz check); (b) *algorithm* — replay CHB-MIT through the **identical** on-device code path, ideally formatted as ADS1299 frames.
- **Safety:** battery/isolated supply for body-connected equipment — check the PDK documentation and ask the guide before any volunteer is connected.
- **Verify before the order is final (O3):** how the PDK delivers data to the Pi (its MMB0 motherboard + GUI/USB path vs direct SPI to the front-end board).
- **Export bundle needed for the device:** weights + architecture (already stored in the checkpoint) + per-channel calibration μ/σ + RobustScaler parameters (`feature_scaler.pkl`) + channel/feature names + alarm thresholds/smoothing + fs/window parameters. Today these live in separate files (`.pth`, `feature_scaler.pkl`, `{pid}_config.json`, exp `config.json`).

---

## 4. Data, labels, splits
- **CHB-MIT Scalp EEG** (pediatric, 256 Hz, mostly 23-channel bipolar EDF; seizure start/end in `*-summary.txt`, seconds from file start). CHB08 files ≈ 1 h; CHB10 files are longer (seizure times up to ≈ 6900 s ⇒ ≈ 2 h) [inferred]; files are not always contiguous. Montages vary across patients (the loader **hard-fails** on a missing channel name). Some EDFs hold **two channels both named T8-P8** (ch 15 and 23); MNE renames them `T8-P8-0` / `T8-P8-1`, so `T8-P8-0` only exists in such files.
- **Labels (default `fuzzy`, ported from the seniors) [verified]:** ictal [0,0,1,0]; last 60 s before onset [0,.4,.6,0]; preictal ramp over the 20 min before onset: conf = max(0.2, 1 − dist/1200) → [1−conf, conf, 0, 0]; postictal 10 min [0,0,0,1]; else interictal. Window-centre rule; ictal has priority. **Hard label = argmax of the soft label**, so hard *Preictal* ≈ 10 → 1 min before onset and the last 60 s count as hard *Ictal*. **Cross-file labelling is on** (pre/post zones that spill into neighbouring files are labelled via the summary's file clock times; `--no_cross_file_labels` disables).
- **Hard label (argmax of the soft label) — used for balancing counts, sequence class and window metrics [verified 2026-12-01]:** Preictal only **10 min → 1 min before onset** (conf > 0.5); **20 → 10 min before onset is argmax Interictal** (conf ≤ 0.5; the floor 0.2 applies 20 → 16 min); the **last 60 s is argmax Ictal** (0.6); Ictal = annotated onset → offset; Postictal = 10 min after offset. Hence ≈ 67 hard-Preictal sequences per seizure (9 min / 8 s). The event metric is separate: a hit is any alarm edge in the full 20 min before onset (SOP 20, SPH 0). Ictal annotations are exact while the 20-min preictal ramp is an assumption — one reason ictal is recognised far better than preictal (channel analysis: ictal effects 3–5× larger).
- **Sequences:** `seq_len` 120 windows (4 min of context); `seq_stride` 4 ⇒ one decision every 8 s; the label of a sequence = state of its **last** window.
- **Training balance (per fold/seed, TRAIN only):** Interictal and Postictal undersampled to `ratio × (hard Preictal count)` (`--inter_ratio`, `--post_ratio`, default 1.0). Val/test are never undersampled.
- **CHB08:** 5 seizures. The earlier note said 20 EDFs (02–05, 10–24, 29), but **the configs and `folds_19/20/21.json` show 19 EDFs: 02–05, 10–13, 15–24, 29 — `chb08_14` is not in the data used** (not in the dataset folder, or removed; unconfirmed). Seizure files — 02 (2670–2841 s), 05 (2856–3046), 11 (2988–3122), 13 (2417–2577), 21 (2083–2347). Data dir used by exp_019–021: **`4s_windows_v4`** (earlier work used `4s_windows_v2`). **Update 2026-12-01:** `chb08_14` was indeed missing; the owner has downloaded it, but it is **excluded** (`pipeline_patient.py --exclude_files chb08_14.edf`) from every CHB08 comparison so far, to keep the 19-file builds comparable.
- **LOSO folds (CHB08) [verified in `run_loso.py`]:** 5 folds, one per seizure file. Fold *i*: TEST = seizure file *i* + the *i*-th chronological chunk of non-seizure files; VAL = seizure file *i+1* (cyclic) + the next chunk (checkpoint choice and threshold choice); TRAIN = everything else ⇒ **3 training seizures per fold**.
- **CHB10:** 7 seizures — 12 (6313–6348 s), 20 (6888–6958), 27 (2382–2447), 30 (3021–3079), 31 (3801–3877), 38 (4618–4707), 89 (1383–1437) ⇒ LOSO would give 7 folds with ≈ 5 training seizures each.  **Run 2026-12-01 (exp_033–039):** 7 folds, ≈ 6 training seizures per fold, test exposure 44.7 h per seed. Seizures are ≥ 2 h apart (no clusters). The first download had missing/corrupt EDFs (header bytes 0xFF); the whole CHB-MIT database (24 patients, ≈ 42.6 GB) was then downloaded and SHA-256-verified with `download_chbmit.py` [owner].
- **Seniors' splits (reference):** CHB08 train 02–05, val 10–11, test 12–24 + 29; CHB10 train 12–20, val 27–28, test 30, 31, 38, 89, 01–04.
- **Phase-1 setup (old, archived) [inferred]:** hard labels with 30/30 min windows, `seq_stride 1`, single chronological split (val and test each held one seizure). Superseded by LOSO.

---

## 5. Current codebase [verified 2026-11-27 against files synced 2026-11-26]

### 5.1 Files
| File | Role |
|---|---|
| `preprocess_chbmit.py` | Library: EDF load (MNE), causal filters, calibration, windowing, per-channel features, labels (fuzzy/hard), cross-file seizure context (`effective_seizures`, `neighbor_seizures`, `parse_file_clock_times`). |
| `pipeline_patient.py` | Single-patient pipeline: chronological 70/15/15 EDF split (+ seizure guarantee) → calibration on TRAIN interictal only → filter → z-score → windows → features → labels → sequences → `{pid}_train/val/test.npz` + `_train_balanced.npz` + `{pid}_config.json`; runs `sanity_checks`. |
| `eeg_tcn.py` | Model (`EEG_TCN`), datasets, training, evaluation, per-run folders `results/exp_NNN/`. |
| `evaluate_events.py` (v2) | Event-level alarm logic and metrics (§5.4); CLI to score saved predictions. |
| `run_loso.py` (v2) | LOSO cross-validation, ≥ 3 seeds, ensemble/prior variants, validation-chosen thresholds, re-scoring (§5.5). |
| `test_events.py` | 13 unit tests of the alarm rules (`python test_events.py`). |
| `sanity_checks.py` | Label validity, no EDF in two partitions, calibration source, soft-label consistency, NaN/Inf, std ≠ 0. |

**Also present in the project files (2026-11-27):** `dynamic_weights.py` (so `--class_weighting dynamic` works), the old single-file `channel_analysis.py` (already timing-consistent with the pipeline: 4 s/2 s windows, causal filter, 20/10 min) and `heatmap_gen.py` (reads that workbook) — both now **superseded** by `channel_analysis_multi.py` and left unchanged. **Not in the project:** `temppy.py`, `performance_record.xlsx`, old cross-patient scripts.

**New in v4 (written 2026-11-27, tested only on synthetic data, not yet run on CHB-MIT):**
| File | Role |
|---|---|
| `channel_analysis_multi.py` | Multi-recording channel analysis, exploratory + fold-safe; caches per-file features; writes CSV/JSON/plots/report (§11). |
| `baseline_common.py` | Shared LOSO baseline protocol: loads the `.npz`, takes `X[:, -1, :]`, reuses `run_loso.load_all/make_part/balance_idx`, writes predictions in the layout `run_loso.py --only_eval` reads, then calls it. |
| `baseline_logistic_regression.py` | Per-window multinomial LR (L2, lbfgs, RobustScaler on balanced train, C by validation macro-F1 if a grid is given). |
| `baseline_random_forest.py` | Per-window RF (300 trees, depth 8, leaf 5, sqrt features, no tuning); impurity + validation-permutation importances. |
| `ANTIGRAVITY_INSTRUCTIONS.md` | Old run guide (Antigravity no longer used); its commands are still valid but superseded by the run order in §16 (2026-12-01). |
| `check_best_epochs.py` | Read-only: reports each fold/seed's best_epoch (did exp_019's epochs 51–60 matter?). |
| `test_tcn_math.py` | Read-only numerical checks of the TCN maths (8 tests). |
| `TCN_MATH_AUDIT.md` | Task C report. |

**New / changed in v5 (2026-11-30 → 12-01):**
| File | Role / change |
|---|---|
| `eeg_tcn.py`, `run_loso.py` | **`--conv {depthwise,standard}`** (default depthwise; verified bit-identical to the old code for the same seed; standard = full causal Conv1d, 52,212 params, RF 127). Conv type saved in checkpoint/README. |
| `preprocess_chbmit.py` | **Channel set `d`** = T8-P8-0, FT10-T8, P3-O1, P7-O1, C4-P4, F4-C4, P4-O2, P8-O2 (reference only, lost to c). |
| `pipeline_patient.py` | **`--exclude_files`** (reproduce the 19-file CHB08 build); fixed the stale "N total features" print. |
| `baseline_common.py` | Baselines train on **soft labels by default** (`--hard_targets` for argmax); **`--context summary`** = last/mean/std/slope of each feature over the 4-min sequence (320 inputs). |
| `compare_data_configs.py` | Read-only: two `{pid}_config.json` builds differ only in the channel set? |
| `check_patient.py` | Read-only pre-flight on a patient folder: unreadable EDFs, missing channels, seizure clusters, the LOSO folds; optional `--sha256sums` verification. |
| `download_chbmit.py` | Downloads/repairs the whole CHB-MIT database from PhysioNet with SHA-256 verification, resume and retries (stdlib only). |
| `test_tcn_math.py` | Now 9 checks (adds the standard-conv test). |

### 5.2 Frozen-config defaults [verified]
| Setting | Value |
|---|---|
| Sampling rate | `TARGET_SFREQ = 256` (CHB-MIT native; device will be 250 — **not yet changed**) |
| Window / hop | 4 s / 2 s |
| Filter | causal 4th-order Butterworth band-pass **0.5–80 Hz** (SOS) + **60 Hz** IIR notch (Q = 30), forward-only, filter state initialised to steady state for the first sample; legacy `fir_zero_phase` (0.5–45 Hz) selectable |
| Raw normalization | fixed per-patient z-score; μ/σ = 5 %-trimmed, interictal-only (each seizure's pre/post zones excluded), **TRAIN files only**; `--raw_normalization none` available |
| Channel sets | **a** (default): FP1-F7, F7-T7, FP2-F8, F8-T8, FZ-CZ · **b**: FP1-F7, F8-T8, FT10-T8, T8-P8-0, T7-FT9 · **c** (8 ch): FT10-T8, T7-FT9, T8-P8-0, T7-P7, F8-T8, P8-O2, FP1-F7, F4-C4 (provenance undocumented) |
| Feature sets | A–F; **default F** (10/ch): Hjorth activity/mobility/complexity, ZCR, theta/alpha, Higuchi FD (k_max 6), gamma/beta, theta/beta, beta/alpha, kurtosis · **E** (7/ch): Hjorth ×3, HFD, gamma/beta, theta/beta, beta/alpha. Model input = n_channels × n_features (e.g. 5×10 = 50, 8×10 = 80). Welch `nperseg = min(len, 256)`; bands θ 4–8, α 8–13, β 13–30, γ 30–45 Hz |
| Sequences | seq_len 120, seq_stride 4 |
| Feature scaling | `run_loso.py` default **`robust`** (RobustScaler fit on the balanced training set, applied to val/test, saved as `feature_scaler.pkl`); standalone `eeg_tcn.py` default `none` |
| Targets / loss | soft labels, cross-entropy against the probability vectors (LOSO default); **no class weights** (`--class_weighting none`) |
| Optimiser | Adam lr 1e-3, weight decay 1e-4, batch 64, 40 epochs (LOSO default; `eeg_tcn.py` 50), **early stopping off**, no LR scheduler; checkpoint = best validation **4-class window-level macro-F1** |

### 5.3 Model `EEG_TCN` [verified]
6 residual blocks, channels 32-32-48-48-64-64, dilations 1-2-4-8-16-32, kernel 3, **one depthwise-separable causal conv per block**, per-timestep **LayerNorm** over channels, ReLU, dropout 0.2, 1×1 residual projection, **last-timestep readout**, Linear → 4 logits (softmax only at inference). Receptive field = 1 + 2·Σdilations = **127 ≈ seq_len 120**. **≈ 22–24 k parameters** (hand-computed: 21.9 k for 5 ch × 10 feat; 23.9 k for 8 ch × 10 feat). Options available but not default: `--readout gap`, `--norm none`, 2 convs/block, self-attention, focal/custom/inverse-frequency weights, seizure oversampling. Each run writes `config.json`, `metrics.json`, `confusion_matrix.json`, `README.txt`, `predictions_val.npz`, `predictions_test.npz` (per-sequence probabilities) and the checkpoint, which stores weights **plus** the full architecture.

### 5.4 Event-level evaluation (`evaluate_events.py`) [verified]
- Alert score = P(Preictal) + P(Ictal) (Interictal + Postictal = "normal"); causal mean over `smooth_k` = 3 decisions; hysteresis: ON ≥ thr (default 0.5), OFF < thr − 0.1; optional persistence `--persist_n` (consecutive decisions above thr; default 1 = off). Decision cadence = 8 s; decision time = end of the sequence's last window.
- **Alarm = rising edge**; ON at the first decision of a file is *not* an alarm. **Strict hit** = ≥ 1 alarm edge in [onset − SOP, onset − SPH) with SOP = 20 min (`--sop_min`), SPH = 0 (`--sph_min`); lead = onset − first such edge. An alarm that started *before* the window and persists into it is reported separately ("early-persisting"), never as a hit.
- **False alarm** = edge outside every exclusion zone [onset − SOP, offset + 10 min]; edges < 10 min after the previous false-alarm edge are one episode; FA/h denominator excludes the zones; seizures of neighbouring files exclude their zones too ("ctx_zone").
- Ictal detection is a secondary outcome. Thresholds for `val@0.25 / val@0.5 / val@1` rows are chosen on **validation predictions only**; the fixed-threshold sweep 0.1–0.9 is diagnostic (do not pick the best test row). `--prior_correct` = logit adjustment. **`--only_eval` re-scores saved predictions with new alarm settings — free, no retraining.** Every alarm edge is logged (time, kind, FA-counted?, `run_end_s`, distance to nearest seizure).

### 5.5 LOSO protocol (`run_loso.py`) [verified]
Folds as in §4. Seeds default 42, 123, 2026. Per fold/seed it balances the training set, trains `EEG_TCN`, saves predictions, then evaluates variants **raw**, **ens** (probability average over seeds), **prior** (prior-corrected). It pools the 5 test seizures per seed and reports mean ± SD over seeds. Outputs in `results/exp_NNN_loso_<patient>/`: `folds.json`, per-fold folders, `loso_summary*.csv`, `loso_events*.json`, `README*.txt`. **Known caveat:** the calibration μ/σ inside the .npz files was fit on the original train files (some are test files in a fold); `--recalibrate` regenerates features per fold with a training-only calibration (slow). The effect is expected to be small but is unproven.

### 5.6 Commands (from the code's own usage text; check flags)
```
python pipeline_patient.py --patient_dir "CHB DATASET/chb08" --output_dir 4s_windows_v2 --seq_stride 4 --seed 42
python run_loso.py --data_dir 4s_windows_v2 --patient chb08 --summary "CHB DATASET/chb08/chb08-summary.txt" --seeds 42 123 2026 --epochs 50
python run_loso.py ... --only_eval --out_dir results/exp_019_loso_chb08 --smooth_k 5      # re-score only; also --persist_n N, --sop_min 30
python test_events.py
```

**Windows note (2026-12-01):** when output is redirected to a log file, Python on Windows uses cp1252 and `eeg_tcn.py` crashes on its box-drawing prints (`UnicodeEncodeError`). Run as **`python -X utf8 -u ...`** whenever output goes to a file (no code or flag change).


---

### 5.7 Baseline protocol (new) [verified by running on synthetic data only]
Input = last window of each stored sequence (80 features); label = that window's SOFT label by default (weighted duplicates; `--hard_targets` for argmax), matching the TCN; balancing = `run_loso.balance_idx` (default `inter_ratio 1`, `post_ratio 1` = exp_019 behaviour); seeds 42/123/2026; folds = `--folds_json results/exp_019_loso_chb08/folds.json`. Scoring is **not re-implemented**: predictions go to `results/exp_NNN_{lr|rf}_chb08/fold*/seed*/predictions_{val,test}.npz` and `run_loso.py --only_eval` is called, so alarm score, smoothing, hysteresis, strict hit rule, refractory period, exclusion zones and validation-chosen thresholds are identical to the TCN's. Remaining difference: 4 s of context vs 4 min. `--context summary` gives LR/RF the same 120-window sequence compressed to last/mean/std/slope per feature (320 inputs) — run it as a separate experiment: plain vs summary = value of context; summary vs TCN = value of the TCN beyond simple summaries. Interpretation rules: LR/RF ≥ TCN ⇒ features already carry the signal (TCN adds nothing / overfits); TCN > LR/RF consistently ⇒ temporal context may matter (not proof the architecture is optimal); both poor ⇒ look at features, labels, channels, patient variability.

## 6. Results to date

### 6.1 Phase 1 (archived: single chronological split, window-level metrics)
CHB08 test macro-F1 over seeds/configs (old Exp7–14) ≈ **0.69 ± 0.05** (range 0.605–0.768); CHB15 ≈ 0.31 (not working; cause never found). Those runs used older settings [inferred: hard labels 30/30 min, `seq_stride 1`] and one seizure each in val and test. Their only lasting lesson: **seed-to-seed SD ≈ 0.05 swamps most config differences**, which is why the protocol is now LOSO × 3 seeds with event-level metrics. Do not use phase-1 numbers as evidence for design choices.

### 6.2 LOSO on CHB08 — exp_019–021 [numbers from the README files; configuration verified]
Common to all three: data `4s_windows_v4`, channel set c, feature set F (80 inputs), robust feature scaling, soft targets, `class_weighting none`, smooth_k 3, persist_n 1, SOP 20 min, SPH 0, ctx zones on, cross-file labels on, `recalibrated_per_fold=False`, 5 folds × seeds 42/123/2026.
| Run | Epochs | Train balancing (per `README`/`folds.json`) | thr 0.5: strict sens | FA/h | lead (min) | val@0.25 | val@0.5 | val@1 |
|---|---|---|---|---|---|---|---|---|
| **exp_019** | **60** | no `inter_ratio` field ⇒ older code: Interictal & Postictal capped to the Preictal count (= ratio 1) | **0.73 ± 0.12** (3.7/5) | **0.82 ± 0.10** | 15.9 | 0.13 @ 0.27 | 0.27 @ 0.38 | 0.47 @ 0.64 |
| exp_020 | 50 | `inter_ratio 5.0`, `post_ratio 1.0` | 0.33 ± 0.12 (1.7/5) | 0.62 ± 0.04 | 11.3 | 0.13 @ 0.13 | 0.20 @ 0.31 | 0.40 @ 0.53 |
| exp_021 | 50 | `inter_ratio 0.0` (**= keep ALL interictal, not zero**), `post_ratio 1.0` | 0.07 ± 0.12 (0.3/5) | 0.38 ± 0.04 | 1.1 | 0.07 @ 0.16 | 0.13 @ 0.29 | 0.20 @ 0.47 |
(sens @ FA/h in the val@ columns; ensembles at thr 0.5: 019 0.60 @ 0.80, 020 0.20 @ 0.33, 021 0.00 @ 0.33. exp_018 is still not described.)
**Owner's extra details [owner, handoff]:** exp_019 fixed-threshold sweep: thr 0.3 → 0.87 sens @ 1.09 FA/h; 0.5 → 0.73 @ 0.82; 0.6 → 0.67 @ 0.62. exp_019 per-seizure hits at thr 0.5 (of 3 seeds): chb08_05 3, _13 3, _02 2, _21 2, _11 1. At matched FA/h exp_020 is worse than 019 (0.6 FA/h: 0.67 vs 0.33; 0.8: 0.73 vs 0.47; 1.1: 0.80 vs 0.60). exp_021 sweep: sens 0.13 (thr 0.1, FA 0.58, +2.3 early-persisting), 0.47 (0.2, FA 0.86), 0.47 (0.3, FA 0.60), 0.20 (0.4), 0.07 (0.5), 0 for ≥ 0.6 — **non-monotonic**; thr-0.5 hits: only chb08_13 in 1/3 seeds; val-chosen rows hit mostly chb08_05. False alarms recur at the same times across seeds (chb08_10 ≈ 30–32 and 43 min, chb08_24 ≈ 40–42 min, chb08_29 ≈ 37–39 min, plus chb08_20/_13) ⇒ file-specific, not seed noise (cause unknown: sleep/drowsiness, artefact, patient state — hypotheses).
**Tried, no improvement:** causal smoothing, seed ensemble, prior correction, cross-file labels, 5× more interictal data, all interictal data.
**Confounds to keep in mind:** (i) 60 vs 50 epochs (checkpoint = best validation macro-F1, so probably minor, but it is a difference); (ii) `inter_ratio` also changes what the RobustScaler is fitted on; (iii) 021 is the most imbalanced setting, so lower alert scores / fewer alarms are a prior shift, not necessarily worse discrimination; (iv) 5 seizures: ±1–2 hits is not evidence.

### 6.3 CORRECTIONS to common misreadings [owner, 2026-11-26]
1. **The model detects the seizure itself well; the weak part is EARLY warning.** Missed seizures never trigger an alarm inside the 20-min window — it is *not* mainly "late".
2. **False alarms come from normal EEG scored as Preictal**, not from Postictal confusion (Postictal never triggers an alarm).
3. **False-alarm episodes are mostly SHORT** (≈ 80 % under 1 min, median 0.4 min) — not ≈ 5 min.
4. **More interictal data lowers FA only the way raising the threshold does;** it did not improve the sensitivity-vs-FA trade-off.
5. **`--inter_ratio 0` means ALL interictal sequences are kept** (code comment + `balance_idx`: ratio 0 ⇒ no subsampling), so exp_021 is the *most* imbalanced run; it is not a 'no interictal' run. [verified in code]

### 6.4 Working hypothesis [owner, unproven]
The bottleneck is **only 3 training seizures per fold**, not the amount of normal EEG. Support so far: 5× more interictal data didn't help. Still open: the preictal signal in these channels/features/labels may simply be inconsistent across seizures; channel/feature limits; alarm-logic effects.
**Update 2026-12-01:** CHB10 (≈ 6 training seizures/fold) is the first evidence in favour: there the TCN beat the one-window baselines and its validation-chosen thresholds transferred much better than on CHB08 (§6.10 #4). Still only two patients; a within-patient learning curve (§6.5g) would be the direct test.

### 6.5 Interpretation notes [Claude analysis — computed or reasoned, **not** experimentally tested]
- **a. Chance level.** An alarm generator with the same false-alarm rate hits a 20-min window with probability 1 − exp(−FA/h × 20/60): **0.24** at 0.82 FA/h (0.19 at 0.62; with SOP 30 min: 0.34 / 0.27); slightly higher if suppressed duplicate edges are counted. Baseline 3.7/5 ≈ 3× chance: P(≥ 4/5 | chance) ≈ 0.013, P(≥ 3/5) ≈ 0.09 — above chance, but weak evidence with 5 seizures. exp_020's ≈ 1.7/5 is statistically indistinguishable from chance (P(≥ 2/5) ≈ 0.24).
- **b. One operating point cannot resolve differences.** 95 % Clopper–Pearson CIs: 4/5 → 0.28–0.99; 2/5 → 0.05–0.85. The FA/h figures rest on only ≈ 12–16 false alarms (Poisson SD ≈ 4). Compare whole sensitivity-vs-FA/h curves (FROC, from the threshold sweep) with a chance curve and bootstrap CIs over seizures/files.
- **c. Early-warning puzzle.** The soft-label ramp keeps the *target* P(Preictal) below 0.5 until ≈ 10 min before onset (conf = 1 − dist/1200), so a label-following alarm at thr 0.5 would come ≲ 10 min ahead. Observed hit lead ≈ 16 min is *earlier* than that — check per-seizure leads in `loso_events.json` and whether early hits look like chance alarms or a real early cue.
- **d. Short false alarms.** Median 0.4 min ≈ 3 decisions (8 s each). `--persist_n` (not in the tried-list) targets exactly this; first compare alarm-episode **durations of hits vs false alarms** — if hits are long and FAs short, persistence is a free re-score (choose N on validation only). Also inspect the raw EEG around each counted FA (artefact? file start? sleep?).
- **e. Checkpoint selection** = best validation 4-class window macro-F1 on a val split with one seizure: noisy and not aligned with early warning. A known confound, *not* a tuning recommendation.
- **f. "All 23 channels = upper bound" is not guaranteed** in the small-data regime: 23 × 10 = 230 inputs with 3 training seizures can overfit and score *lower*. A channel-aggregated variant (fixed input size, seniors-style) is a fairer "all channels" comparator.
- **h. Score calibration (021).** Sensitivity vs threshold is non-monotonic (0.47 at 0.2–0.3 → 0.07 at 0.5 → 0 ≥ 0.6) and val-chosen thresholds land on 0.6–0.9 where the test sensitivity collapses ⇒ the alert-score distribution shifts between validation and test folds; threshold transfer is fragile. Early-persisting alarms at thr 0.1 (≈ 2.3) are **not** hits.
- **g. Direct test of the hypothesis (learning curve):** within CHB08 train on 1, 2, 3 of each fold's 3 training seizures (all combinations); on CHB10 up to 5. Sensitivity at fixed FA/h rising with seizure count ⇒ data-limited; flat ⇒ signal/label/feature-limited.

---

### 6.6 exp_019 epoch confound check (2026-11-30) [owner output of `check_best_epochs.py`]
4/15 exp_019 checkpoints came from epochs > 50 (fold0 seeds 2026/42 → 58/51; fold4 seeds 123/2026 → 53/59) ⇒ the 60-vs-50 confound was real for folds 0 and 4 ⇒ rerun as exp_030 (50 epochs), which is now the CHB08 reference.

### 6.7 CHB08 — baselines, channel set d, standard conv, 50-epoch reference (exp_022–032) [owner files; Claude analysis]
All: data `4s_windows_v4` (set c) or `4s_windows_v4_d` (set d, same 19 files), 5 folds × 3 seeds, raw scores, strict SOP 20. "Best ≤ 0.8" = best fixed-threshold sweep point with FA/h ≤ 0.8 (diagnostic: chosen by looking at test results).
| run | thr 0.5 sens @ FA/h | best ≤ 0.8 FA/h | val@0.5 | val@1 |
|---|---|---|---|---|
| **TCN c (exp_030, reference)** | **0.80 @ 0.78** | 0.80 | 0.33 @ 0.38 | 0.53 @ 0.73 |
| TCN d (exp_031) | 0.67 @ 1.04 | 0.53 | 0.33 @ 0.38 | 0.47 @ 0.75 |
| TCN standard conv c (exp_032) | 0.73 @ 0.71 | 0.73 | 0.27 @ 0.40 | 0.40 @ 0.53 |
| LR c, one window (exp_022) | 0.80 @ 1.29 | 0.80 | 0.40 @ 0.78 | 0.47 @ 1.15 |
| RF c, one window (exp_023) | 1.00 @ 0.95 | 0.60 | 0.20 @ 0.20 | **0.73 @ 0.67** |
| LR c + 4-min summary (exp_024) | 0.27 @ 0.86 | 0.27 | 0.20 @ 0.53 | 0.27 @ 0.71 |
| RF c + 4-min summary (exp_025) | 0.13 @ 0.62 | 0.80 (single lucky point) | 0.00 @ 0.13 | 0.13 @ 0.49 |
| LR d (exp_026) / RF d (exp_027) | 0.93 @ 1.09 / 0.93 @ 1.00 | 0.73 / 0.27 | 0.53 / 0.13 | 0.53 / 0.33 |
| LR d ctx (exp_028) / RF d ctx (exp_029) | 0.40 @ 0.73 / 0.13 @ 0.55 | 0.47 / 0.20 | 0.20 / 0.00 | 0.20 / 0.27 |
Per seizure at thr 0.5 (hits of 3 seeds): TCN c 02:2 05:3 11:1 13:3 21:3 · TCN d 02:3 05:3 11:1 13:3 21:0 · TCN std 02:3 05:3 11:0 13:3 21:2. False alarms (3 seeds): c 35, d 47, std 32; concentrated in chb08_24/29/10 as before. RF scores are very sharp (sens 1.00 at 0.5, 0.60 at 0.6, 0 at 0.7). Training runs write `README.txt`/`loso_summary.csv`/`loso_events.json`; the `_eval_k3` tag exists only for `--only_eval` re-scores (the baselines).

### 6.8 CHB10 — frozen configuration (exp_033–039, 2026-12-01) [owner files; Claude analysis]
Data `4s_windows_chb10` (set c, feature set F, 80 inputs), 7 folds × 3 seeds, raw scores, strict SOP 20, test exposure 44.7 h/seed. exp_037 = failed first R5 attempt (UnicodeEncodeError), not used.
| run | thr 0.5 sens @ FA/h | best ≤ 0.6 | best ≤ 0.8 | val@0.5 | val@1 |
|---|---|---|---|---|---|
| LR one window (exp_033) | 1.00 @ 1.16 | 0.29 | 0.29 | 0.29 @ 0.54 | 0.67 @ 0.98 |
| RF one window (exp_034) | 0.76 @ 0.79 | 0.14 | 0.76 | 0.00 @ 0.34 | 0.29 @ 0.65 |
| LR + 4-min summary (exp_035) | 0.81 @ 0.99 | 0.43 | 0.57 | 0.33 @ 0.60 | 0.62 @ 0.84 |
| RF + 4-min summary (exp_036) | 0.14 @ 0.19 | 0.14 | 0.14 | 0.00 @ 0.27 | 0.10 @ 0.51 |
| **TCN depthwise (exp_038, frozen model)** | **0.81 @ 0.91** | **0.62** | **0.76** | **0.48 @ 0.62** | **0.76 @ 0.84** |
| TCN standard conv (exp_039) | 0.62 @ 0.85 | 0.43 | 0.67 | 0.48 @ 0.65 | 0.67 @ 0.82 |
TCN sweep (exp_038): 0.2 → 0.81 @ 1.23 · 0.4 → 0.86 @ 1.04 · 0.5 → 0.81 @ 0.91 · 0.6 → 0.76 @ 0.79 · 0.7 → 0.62 @ 0.57 · 0.8 → 0.38 @ 0.31 — smooth and monotone (unlike RF/LR). 3-class window macro-F1 ≈ 0.50 (both TCNs).
Per seizure at thr 0.5 (hits of 3 seeds, mean lead): **TCN** 12:**0/3** · 20:3/3 (19 m) · 27:3/3 (11 m) · 30:2/3 (14 m) · 31:3/3 (13 m) · 38:3/3 (19 m) · 89:3/3 (12 m) · **TCN std** 12:0 · 20:3 · 27:3 · 30:1 · 31:3 · 38:1 (+2 early-persisting) · 89:2. Every seizure is detected ictally by every seed. False alarms are spread over many files (TCN, 3 seeds, top: chb10_08 15, _19 11, _20 9, _31 9; total 122). LR + summary: 4/21 fits did not converge (max_iter 2000) — minor.
**Missed seizures in detail (thr 0.5):** chb10_12 (35 s long, the shortest) — no alarm before onset in any seed; alarm 17–25 s after onset (detected as a seizure, never warned); 0/3 at thresholds 0.3–0.6 too. chb08_11 (exp_030) — seed 42 warned 17.5 min ahead (plus two alarms 21.2 and 20.3 min before onset, just outside the 20-min window and therefore counted as false alarms); seeds 123/2026 no alarm before onset, alarm 22–30 s after onset. None of these are late warnings; the model only reacts once the seizure starts. Lead ≈ 15 min is the mean over hits; the window (cap) is 20 min.

### 6.8.1 Raw normalization dropped (exp_040 / exp_041, 2026-12-02) [owner files; Claude analysis]
Identical to exp_030 / exp_038 except `--raw_normalization none` (rebuilt data dirs `4s_windows_v4_noraw`, `4s_windows_chb10_noraw`). `compare_raw_normalization.py`: after the RobustScaler only zero-crossing rate differs (CHB08 34 % of values, CHB10 10 %, by 1–2 crossings per 1,024-sample window; up to 0.2–0.5 robust units because ZCR's IQR is only a few crossings; the script's "differ noticeably" verdict is over-sensitive for ZCR); everything else identical to float precision.
| | thr 0.5 | best ≤ 0.8 FA/h (sweep) | val@0.5 | val@1 | FAs (3 seeds) | 3-class F1 |
|---|---|---|---|---|---|---|
| CHB08 with z-score (exp_030) | 0.80 @ 0.78 | 0.80 | 0.33 @ 0.38 | 0.53 @ 0.73 | 35 | 0.558 |
| **CHB08 no raw norm (exp_040)** | **0.80 @ 0.86** | 0.67 | 0.33 @ 0.49 | 0.47 @ 0.89 | 39 | 0.558 |
| CHB10 with z-score (exp_038) | 0.81 @ 0.91 | 0.76 | 0.48 @ 0.62 | 0.76 @ 0.84 | 122 | 0.498 |
| **CHB10 no raw norm (exp_041)** | **0.86 @ 0.89** | 0.81 | 0.48 @ 0.66 | 0.76 @ 0.77 | 120 | 0.501 |
Per seizure (thr 0.5, hits of 3): identical on CHB08 (02:2 05:3 11:1 13:3 21:3, same leads); CHB10 identical except chb10_30 2/3 → 3/3; chb10_12 still 0/3. **Verdict: equivalent within noise ⇒ D8 adopted.**
Files not collected: R5/R6 `loso_summary.csv` (rebuilt from `loso_events.json`), baseline per-seizure events, `chb10_config.json`, the Claude Code folds-consistency check and the `check_patient.py` output.

### 6.9 Chance level for the headline numbers [Claude analysis]
A random alarm generator with the same FA rate hits a 20-min window with probability 1 − exp(−FA/h × 1/3): 0.23 at 0.78 FA/h (CHB08) and 0.26 at 0.91 FA/h (CHB10). Observed 0.80 / 0.81 ⇒ ≈ 3× chance on both patients. Uncertainty is still large: 4/5 → 95 % CI 0.28–0.99; 17/21 seed-seizure hits on CHB10 are not 21 independent events (7 seizures).
**Published reference point [web, 2026-12-01]:** Truong et al. (arXiv 1707.01976, CNN on STFT, CHB-MIT, leave-one-seizure-out per patient) report **81.2 % sensitivity at 0.16 FPR/h** with SOP 30 min, SPH 5 min and interictal data restricted to ≥ 4 h away from any seizure. Our sensitivity (≈ 0.8) is in that range; our FA/h (0.78–0.91) is ≈ 5× higher, but the protocols differ: their longer SOP and their exclusion of all data within 4 h of seizures both lower FA/h, while we score on (almost) all recorded EEG with SOP 20. The seniors' 0.05 / 0.43 FA/h used a lenient 60-min overlap metric (§8) and is not comparable.

### 6.10 DEDUCTIONS (cross-experiment, as of 2026-12-01) [Claude analysis of owner results]
Strength: **strong** = consistent on both patients; **moderate** = one patient or ≈ 1–2 seizures; **weak** = suggestive only.
1. **The frozen TCN is a consistent early-warning detector on two patients:** ≈ 0.8 strict sensitivity at < 1 FA/h at a threshold fixed in advance, ≈ 15-min mean lead. *(strong for "works on 2 patients"; not a claim about other patients)*
2. **Channel choice is not the main lever.** No channel's preictal effect beat the timing-matched null; set d (best of the analysis) did not beat c in the TCN. Keep c. *(strong for CHB08; CHB10 channel analysis not run)*
3. **Depthwise-separable convs do not limit the model.** Standard conv was equal or worse on both patients with 2.2× the parameters. Use this in the report to justify the lightweight design. *(strong)*
4. **The 4-min temporal context only paid off when there were more training seizures.** CHB08 (3 training seizures/fold): one-window LR/RF matched the TCN (RF best at val@1). CHB10 (≈ 6): the TCN beat every baseline at validation-chosen thresholds (val@1 0.76 vs ≤ 0.67) and at low FA (≤ 0.6 FA/h: 0.62 vs ≤ 0.43). Consistent with the owner's hypothesis that the number of training seizures is the bottleneck. *(moderate: two patients, differences ≈ 1–2 seizures; patient differences are a confound)*
5. **Threshold transfer is the weakest link.** Fixed 0.5 beat validation-chosen thresholds in almost every run; the validation fold has 1 seizure. The TCN's scores are the best behaved (smooth monotone sweep; val@1 improved from 0.53 on CHB08 to 0.76 on CHB10); RF's sharp scores make its val-chosen thresholds collapse (CHB10 val@1 0.29). *(strong)*
6. **RF's CHB08 advantage did not replicate** (CHB10 val@1 0.29 vs TCN 0.76) ⇒ the TCN is the right single model to carry forward; one-window LR remains a useful, simple reference. *(moderate)*
7. **Naive 4-min summary features (mean/std/slope) are not a reliable improvement:** hurt LR/RF on CHB08, helped LR but crushed RF on CHB10 (RF train F1 ≈ 0.92 vs val ≈ 0.3–0.6 ⇒ memorises slow per-recording state). *(strong for "not reliable")*
8. **More interictal data is not the fix** (exp_020/021): it shifts the score distribution down (prior shift) without improving sensitivity at matched FA/h. *(moderate, CHB08 only)*
9. **Each patient has a seizure the model never warns about** (chb08_11, chb10_12) although it detects them ictally ⇒ preictal patterns differ between a patient's seizures; per-seizure results must always be reported. *(strong as an observation)*
10. **False alarms:** CHB08's are file-specific and repeat across seeds (chb08_10/24/29); CHB10's are spread over many files. ≈ 0.8–0.9 FA/h ≈ 20/day is the main practical limitation. *(observation)*
11. **Sensitivity/specificity bookkeeping:** never report sensitivity without FA/h; strict hits and early-persisting alarms stay separate; window macro-F1 (≈ 0.50–0.56) is diagnostic only. *(standing rule)*
---

## 7. Next steps

### 7.0 PROPOSED next steps (2026-12-01, not yet approved; owner has another topic to raise first)
0. ~~Normalization check~~ **done 2026-12-02 → D8 (no raw normalization) adopted; references are now exp_040 / exp_041.**
1. **Freeze** the exp_030/038 configuration (D3) — no more model experiments unless a question needs one.
2. **Deployment-consistent signal chain:** implement 250 Hz resampling + 50 Hz notch (L2, §2.3) in one shared DSP module, rebuild CHB08 + CHB10 data, and re-run the frozen TCN once per patient to confirm the numbers survive the change. Required before claiming the device reproduces the results.
   **Mains decided (D9, option a):** keep 0.5–80 Hz + 60 Hz notch for CHB-MIT training data, 50 Hz notch on the device. The rebuild therefore changes only 256 → 250 Hz resampling (needs a `--target_sfreq` option in `pipeline_patient.py`; not built yet).
3. **Pi streaming + replay harness** (§7.3): ring buffer of filtered samples → 4 s windows every 2 s → features → scaler → TCN on the last 120 windows **every 8 s** (or smooth over 12 decisions at a 2 s rate) → alarm logic; replay EDFs through it and compare with offline predictions.
4. **Cheap evaluation-only extras:** SOP-30 secondary re-score; hits-vs-false-alarm duration and `--persist_n` re-score (choose N on validation); per-seizure lead table.
5. Optional: nested threshold selection (try on RF first); within-patient learning curve on CHB10 (direct test of the hypothesis).

### 7.0.1 Status of §7.1 items (2026-12-01)
1 ✓ done · 2 ✓ done (both patients) · 3 ✓ done · 4 ✓ done (set d vs c only; per-fold fold-safe sets not built) · 5 not run · 6 open.

### 7.1 Plan items — notes and status (approved order in §2.4)
1. **Channel analysis** — script written (`channel_analysis_multi.py`); run first. Fold-safe sets are built per fold from that fold's TRAIN files; the held-out test seizure and the validation seizure are never used for ranking.
2. **LR/RF baselines** — scripts written (§5.7). Result files to bring back: `loso_summary_eval_k3.csv`, `README_eval_k3.txt`, `loso_events_eval_k3.json`, `fits.csv`, `feature_importance_*.csv`.
3. **CHB10** — run `pipeline_patient.py` first; check channel names exist (loader hard-fails); files ≈ 2 h; 7 folds × ≈ 5 training seizures. Freeze the config before looking at CHB10 test results.
4. **Channel-set ablation** — **needs new support (not built):** `pipeline_patient.py` builds features for ONE channel set from `CHANNEL_SETS`; each candidate needs a new set entry + a regenerated data dir, and fold-safe per-fold sets would need per-fold features (`run_loso.regenerate_fold` already regenerates per fold). Proposed cheaper design (unapproved): extract all 23 channels once (230 features) and select feature columns per fold/set at training time. Change only the channel set; everything else fixed.
5. **SOP 30** — `python run_loso.py --data_dir 4s_windows_v4 --patient chb08 --summary "CHB DATASET/chb08/chb08-summary.txt" --out_dir results/exp_019_loso_chb08 --only_eval --sop_min 30` (writes `*_eval_k3_sop30.*`). Secondary only; report the exposure change.
6. **Pretrain→fine-tune** (stretch); the target patient's test seizure must never appear in pretraining.

### 7.2 Cheap diagnostics not on the list (Claude suggestions, unapproved)
Learning-curve test (§6.5g) · hits-vs-FA alarm-duration comparison and `--persist_n` re-score (§6.5d) · FROC with chance curve and bootstrap CIs (§6.5b) · per-seizure lead check (§6.5c). All are evaluation/analysis steps; none is loss-weight or architecture tuning.

### 7.3 Pi-side build list (can start before the board exists)
Shared DSP module (resample to 250 Hz → causal band-pass → 50 Hz notch) used by *both* training and device · streaming engine: filter only the 2 s of new samples per hop, keep a ring buffer of filtered samples, assemble 4 s windows, extract features, scale, run the TCN on the last 120 windows, apply smoothing/hysteresis · replay harness (CHB-MIT → ADS1299-style frames → same code path) · timing on the Pi · export bundle (§3) · ADS1299 datasheet study · settle O3.

### 7.4 Owner's learning plan (condensed)
Tier 1 (before touching code): sampling/aliasing, causal vs zero-phase filters, Welch PSD and bands, what each feature measures and its invariances, leakage/imbalance/macro-F1 vs event-level metrics, seed variance, causal/dilated convs and receptive field. Tier 2 (during experiments): feature scaling, seizure-prediction evaluation (horizon/occurrence period, surrogate predictor), EEG artefacts, montages. Tier 3 (hardware): ADS1299 datasheet, electrodes/impedance/safety, Pi SPI and real-time buffering.

---

## 8. The seniors' project (reference only)
Files: `final_tcn_code_seniors.py` (Colab export), `Joyal_Major_Project_Final_Report_No_ppt.pdf`.
- **Two stages.** Stage 1: SVM/QSVM on 1 s windows pooled across patients, *preictal vs ictal only*, 56 descriptors, accuracy ≈ 0.90 / 0.91 ("patient-independent"). Stage 2: TCN, **patient-specific**, 19 features, 4 classes, event-level. Only stage 2 matters here. The owner's notes list the 56-descriptor set as if it were the TCN input; the TCN code uses 19 features, **channel-aggregated** over 18 channels (weighted by a "focal rescue" correlation rule).
- **Their reported results [claim]:** CHB08 5/5 seizures warned, avg lead 1086 s, ictal latency 10.4 s, FPR 0.05/h; CHB10 7/7, lead 1359 s, latency 4.6 s, FPR 0.43/h.
- **Report ≠ code:** report says 0.5–40 Hz, notch, ICA, 23 channels; code = causal Butterworth 0.5–80 Hz + 60 Hz notch, no ICA, 18 channels.
- **Their lead times are optimistic [verified from tables]:** CHB10 seizures 6/7 show "warnings" at exactly 238 s (the first moment a 120-window buffer can output; an alarm "on" from start-up), CHB08 seizure 1 at 278 s; leads of 40 and 73 min exceed their own 20-min window. Their metric counts any PREICTAL episode overlapping the 60 min before onset. Thresholds were tuned on train+val predictions; thresholds/loss weights differ between their scripts. ⇒ **Copy the design, not the numbers.**
- **Their streaming engine likely mishandles filter state** (stateful `lfilter` on overlapping 4 s windows carrying state from 2 s later) — verify before copying; our design (§7.3) avoids it.
- **"Quantum" features** = linear algebra on the normalised channel covariance ρ = cov/trace (von Neumann entropy; entropy of the top-left 8×8 block; ‖ρ_t − ρ_{t−1}‖²). Low SHAP rank; trivial to compute; not used by us.

| Aspect | Seniors | Ours (current code) |
|---|---|---|
| Channels | 18-ch montage | sets a/b (5 ch), c (8 ch) |
| Model input | 19 channel-aggregated features | per-channel features, n_ch × n_feat |
| Window / hop / seq | 4 s / 2 s / 120 | **same** |
| Filter | causal Butterworth 0.5–80 + 60 Hz notch | **same** (device needs 250 Hz / 50 Hz) |
| Scaling | RobustScaler on features | RobustScaler on features — **same since D8 (2026-12-02)**; until then also a raw per-patient z-score |
| Labels | soft, 20/10, global timeline | **same scheme**; cross-file via file clock times |
| Model | 6 × 2 Conv1D(64), LayerNorm, last step, ≈ 145 k params (hand-computed) | 6 × 1 depthwise-separable conv, LayerNorm, last step, ≈ 22–24 k |
| Loss / training | KL × class weights, preictal/ictal duplicated ×4, 20 epochs | CE vs soft labels, no weights, undersampling, 40–50 epochs, no early stop |
| Decisions | smoothing + thresholds + sticky state machine | alert = P(pre)+P(ictal), smoothing k=3, hysteresis |
| Evaluation | event-level, lenient | event-level, **strict**, LOSO × 3 seeds |

**Already adopted:** causal filters, RobustScaler, soft labels, global-timeline labels, last-timestep readout, LayerNorm, event-level evaluation. **Not adopted:** channel-aggregated features, preictal/ictal duplication, correlation-cluster ablation, LSTM/CNN/RF benchmark (§7.1 #1 is in that spirit).

---

## 9. SHAP analysis (faculty, on the seniors' 19-feature TCN)
**Global ranking (mean |SHAP|, all states):** 1 HFD k=6 · 2 Hjorth activity · 3 Hjorth mobility · 4 Gamma/Beta · 5 HFD k=50 · 6 Theta/Beta · 7 Energy change · 8 Beta/Alpha · 9 Entanglement entropy · 10 Von Neumann entropy · 11 Delta/Beta · 12 QFI · 13 Hjorth complexity · 14 Theta/Delta · 15 Wigner skewness · 16 Delta/Alpha · 17 Rel. delta · 18 Rel. theta · 19 Alpha/Theta. **Preictal-specific top 10:** HFD k=6, Gamma/Beta, activity, mobility, HFD k=50, Theta/Beta, Beta/Alpha, Delta/Beta, complexity, Energy change.
**Caveats:** SHAP shows what *that model* used, not what is necessary; correlated features share credit (mobility, HFD, gamma/beta all describe "roughness") — pick one per cluster; it was computed on channel-aggregated features of another pipeline, so it doesn't transfer one-to-one to per-channel features; which patient/seizures is unknown [claim].
**Coverage:** feature set **E** covers every top feature except HFD k=50 (fine at 1000+ samples) and energy change (|E_t − E_{t−1}| of channel-weighted total band power; a TCN may learn it from activity).

---

## 10. Normalization: raw z-score vs feature RobustScaler
They act at different stages, so it is not either/or. **Both are active now** (pipeline z-score; LOSO default RobustScaler).
| | Raw-signal z-score | Feature RobustScaler |
|---|---|---|
| Stage | before feature extraction | after feature extraction |
| Formula | (x − μ_ch)/σ_ch, fixed per patient (5 %-trimmed, interictal, TRAIN only) | (f − median)/IQR per feature column, fit on training sequences |
| Effect | rescales only amplitude-dependent features | rescales every feature; robust to heavy tails |
| Device | one-time baseline "calibration" per channel | store median/IQR per feature × channel |

**Verified numerically:** after x → x/σ, Hjorth mobility/complexity, Higuchi FD, kurtosis, theta/alpha, gamma/beta, theta/beta, beta/alpha are **unchanged**; Hjorth activity scales by exactly 1/σ²; ZCR moves ≈ 2 % only if a DC offset of 5 % of σ remains (≈ 0 after the 0.5 Hz high-pass). ⇒ raw z-score does **not** corrupt the features; without it, raw-volt activity ≈ 1e-9, so some scaling is mandatory. The 4-way ablation {none, z, robust, both} has **not** been run.

**Update 2026-12-01 (teacher's advice to drop the raw normalization) [Claude analysis + synthetic test]:**
- Order in `pipeline_patient.py`: causal filter → z-score (x − μ)/σ with FIXED per-patient constants → features. It is one linear rescale per channel, not a per-file or per-window normalization (those really do distort the data; v1 used per-file z-scoring and it was dropped in v2).
- With the feature RobustScaler after it, the z-score is (almost) a no-op: 8/10 features are unchanged by it; Hjorth activity is multiplied by 1/σ², which the RobustScaler undoes exactly; only **zero-crossing rate** changes slightly, because subtracting μ makes it count crossings of a small offset instead of zero (CHB08 |μ|/σ ≤ 0.015). Synthetic test (`compare_raw_normalization.py`): ≈ 1 % of ZCR values differ, by ≤ 4 crossings per 1,024-sample window; everything else identical (to float precision).
- The seniors scaled features only (RobustScaler; no raw-signal z-score) [per §8 notes].
- **Proposal: switch to `--raw_normalization none`.** Benefits: matches the seniors and the teacher, removes calibration leak (issue 4), removes the device calibration step (only the RobustScaler medians/IQRs are needed), ZCR measured around true zero. Must be confirmed once: rebuild CHB08 + CHB10 with `none`, run `compare_raw_normalization.py`, re-run the frozen TCN on both, compare with exp_030 / exp_038 per seizure.

---

## 11. Channel selection
- **Problem:** ADS1299 gives 8 inputs; CHB-MIT EDFs have 23 bipolar channels: 1 FP1-F7 · 2 F7-T7 · 3 T7-P7 · 4 P7-O1 · 5 FP1-F3 · 6 F3-C3 · 7 C3-P3 · 8 P3-O1 · 9 FP2-F4 · 10 F4-C4 · 11 C4-P4 · 12 P4-O2 · 13 FP2-F8 · 14 F8-T8 · 15 T8-P8 (`T8-P8-0`) · 16 P8-O2 · 17 FZ-CZ · 18 CZ-PZ · 19 P7-T7 · 20 T7-FT9 · 21 FT9-FT10 · 22 FT10-T8 · 23 T8-P8 (`T8-P8-1`).
- **What the (now archived) analysis did [verified in code]:** one file, **chb08_05** (a train seizure; onset 2856 s), 23 channels, zero-phase Butterworth 0.5–45 Hz in µV, **no z-score**; 4 s windows; 8 features/channel (Hjorth ×3, ZCR, **alpha/theta** — the model uses theta/alpha —, HFD, gamma/beta, theta/beta); interictal = 60–660 s of the same file, **preictal = last 10 min only**; ranking = per-channel **median % change vs interictal**, channels ranked by mean |% change|.
- **Owner's table (chb08_05):** mobility & ZCR → T8-P8-0, FT10-T8, T7-P7; HFD → T7-FT9, T7-P7, T8-P8-0; alpha/theta → FP1-F7, FP2-F8; theta/beta → T7-FT9, FT10-T8, P7-O1; gamma/beta → T7-FT9, F8-T8; complexity → FT10-T8, T7-FT9, FP2-F8; activity → T8-P8-0, T7-FT9. The table is **not** produced by the two scripts (owner to supply the rule).
- **Candidate set 8-A** = the 8 distinct channels in the table, by appearances: T7-FT9 (7/8 features), FT10-T8 (7), T8-P8-0 (5), T7-P7 (5), F8-T8 / FP1-F7 / FP2-F8 / P7-O1 (3 each); needs 11 scalp electrodes. Code set **c** shares 6 of them (it has P8-O2 and F4-C4 instead of FP2-F8 and P7-O1).
- **Why it is a hypothesis, not a decision:** one seizure of one patient (CHB08 has 3 train seizures); 1 s vs 4 s windows reportedly ranked differently; preictal = last 10 min vs 20-min labels, baseline from the same file's first minutes (drift confounded, no null); |% change of a median| ignores variance and is dominated by volatile features — effect sizes (AUC/Cohen's d) would be better; features covered ≠ final features; FP1-F7/FP2-F8 are artefact-prone (blinks, frontalis EMG) and temporal channels pick up jaw EMG, so high-frequency features may reflect muscle rather than neural change; fixed headset vs per-patient sets (O2).
- **z-score is not involved** in that analysis (no z-score in the script, and it couldn't change % changes anyway).
- **Procedure going forward:** effect sizes with a null on *all* training seizures at 4 s with label-matched preictal length → shortlist → train each candidate with identical settings (≥ 3 seeds, LOSO) → compare event-level metrics. Choose on validation seizures only, never test seizures.

### 11.1 `channel_analysis_multi.py` (new, replaces the single-file approach)
- **Data:** all seizure files + seizure-free files (default: all eligible, ≥ 80 % usable time after excluding neighbouring-file zones); file universe = union of the files in `--folds_json` (⇒ the 19 files the experiments used). Features computed once for all 23 canonical channels (T8-P8-0/-1 kept distinct), cached per file; coverage / duplicates / extras reported per file.
- **Segments:** whole-window rule (a window must lie entirely inside its segment); preictal 20 min, postictal 10 min, interictal = outside every zone incl. neighbouring files; straddling/ctx/first-30-s windows excluded and counted. (Training labels use window-centre soft labels — a known difference.)
- **Statistics:** per recording × channel × feature × contrast (pre/ictal/post vs interictal): Cliff's delta (rank-based, scale-invariant) + robust d; aggregate over seizure files (mean, SD, sign agreement, consistency). **No p-values** (autocorrelated windows). **Timing-matched null:** pseudo-events at the same onset/offset in seizure-free files; score uses excess over the null.
- **Ranking:** `score_top` = mean of the 3 best per-feature scores of a channel (excess × sign agreement); consistency = sign agreement + |δ| ≥ 0.33 + above null p95.
- **Candidates (≤ 8):** top8_effect, top8_consistency, top8_diverse (|r| ≥ 0.75 skipped, greedy), plus current sets a/b/c; each with n distinct electrodes, mean/max pairwise |r|, coverage.
- **Modes:** `exploratory` (all seizures — hypothesis generation, leakage if evaluated on the same seizures) and `fold_safe` (per fold from TRAIN files only; selection frequency; descriptive held-out transfer check vs an all-channel reference).
- **Self-test:** on synthetic EDFs with 3 injected informative channels it ranked exactly those first (5/5 seizure-file agreement, nothing above the null elsewhere). **Not yet run on real CHB-MIT.**

### 11.2 Results on CHB08 (owner run, 2026-11-30, `channel_analysis_out/chb08_v1`) [owner report; Claude analysis]
- 5 seizure files + 14 seizure-free files (chb08_14 not used); all 23 channels present in every file.
- **No channel × feature preictal-vs-interictal effect exceeds the timing-matched null p95** (`n_features_exceeding_null = 0` for all 23 channels). Best `score_top` 0.093 (P3-O1). Ictal effects are 3–5× larger (0.30–0.46) ⇒ the features see seizures, not clearly the 20 min before them.
- chb08_05 changes on almost every channel and dominates the averages. T8-P8-0 ≡ T8-P8-1 and T7-P7 ≡ P7-T7 (|r| = 1, duplicated signals: never select both).
- Most consistent channels: parieto-occipital P3-O1 (same sign 5/5 seizures), P4-O2 (4/5), via roughness features (ZCR, Hjorth) — could equally reflect drowsiness/alertness.
- Fold-safe: training-derived sets transfer slightly better than the all-channel reference in most folds; effects small. Set c score 0.020.
- Candidate tested: **set d** (channels chosen by `top8_diverse` in ≥ 3/5 folds; mildly leaky because frequencies pool all folds) → lost to c in the TCN (§6.7). CHB10 channel analysis not run.


---

## 12. Verified code issues (current)
| # | Where | Issue |
|---|---|---|
| 1 | `preprocess_chbmit.py::_higuchi_fd` | Returns **D − 1** (missing one 1/k factor) [re-verified on disk: white noise 0.994 vs 1.994, sine 0.050 vs 1.050]. The seniors' code and the old analysis script return D. Harmless for the network (constant offset) but values aren't comparable across scripts. |
| 2 | `TARGET_SFREQ`, `NOTCH_FREQ` | 256 Hz / 60 Hz in code vs 250 Hz / 50 Hz on the device (§2.3). |
| 3 | `eeg_tcn.py` | `--class_weighting dynamic` needs `dynamic_weights.py`; **the file is present in the project files (2026-11-27)** — resolved if it is also in the repo. |
| 4 | LOSO calibration | μ/σ in the .npz were fit on original train files (some are fold-test files); `--recalibrate` fixes it exactly (slow). |
| 5 | channel loader | Hard-fails on missing channel names; `T8-P8-0/1` exist only in EDFs with the duplicate channel. |
| 6 | docs drift | Stale help strings/docstrings (`--window_sec` "default 1.0", 25-feature talk in `eeg_tcn.py`, "patched eeg_tcn.py") mislead readers — this is how v2 went wrong. |
| 8 | data | **`chb08_14` is not among the files used** (19 EDFs in all folds); earlier notes say 20. Confirm whether it is missing from the dataset folder. | **Resolved 2026-12-01:** it was missing; now downloaded, still excluded via `--exclude_files` for comparability.
| 9 | exp_019 vs 020/021 | epochs 60 vs 50 (confound); 019 predates `--inter_ratio` (README has no such field). |
| 10 | handoff text | The handoff quotes an older `balance_idx` (no ratios) and a '4 blocks, RF 61' TCN; the code on disk has `--inter_ratio/--post_ratio` and a 6-block, RF-127 TCN. Trust the code. |
| 11 | `pipeline_patient.py` copies | Two copies were uploaded earlier (one without `cross_file_labels`/`makedirs` fix); use the newer one. |
| 7 | old artefacts | Old `.npz`/`.pth`/`results/exp_*` from other configs must not be mixed with LOSO runs. |
| 12 | Windows logs | `UnicodeEncodeError` (cp1252) when `eeg_tcn.py` output is redirected to a file ⇒ run with `python -X utf8`. Could be patched later with `sys.stdout.reconfigure(encoding='utf-8')`; not done (no silent code changes). |
| 13 | data download | First CHB10 download had corrupt/incomplete EDFs (`Bad EDF file`, header 0xFF). Resolved by a full SHA-256-verified download (`download_chbmit.py`). Run `check_patient.py` before every new patient. |

---

## 13. Repo layout (as of 2026-11-27)
**Project files:** the scripts in §5.1 (incl. `dynamic_weights.py`, `channel_analysis.py`, `heatmap_gen.py`, `sanity_checks.py`, `test_events.py`) + `chb08_config.json`, `README_19/20/21.txt`, `folds_19/20/21.json`; new in v4: `channel_analysis_multi.py`, `baseline_*.py`, `ANTIGRAVITY_INSTRUCTIONS.md`. Convention: archive = move + commit; never delete. Output folders: `results/exp_NNN_*` (shared counter), `channel_analysis_out/<run>/`. Planned: `dsp.py`, `features.py`, FROC/learning-curve report script.

**Update 2026-12-01:** new scripts `compare_data_configs.py`, `check_patient.py`, `download_chbmit.py`; data dirs `4s_windows_v4` (CHB08 set c), `4s_windows_v4_d` (CHB08 set d), `4s_windows_chb10` (CHB10 set c); `CHB DATASET/` now holds all 24 patients + `SHA256SUMS.txt`; results exp_022–039 (exp_037 = failed attempt); CHB10 bundle in `results/chb10_bundle/`; logs in `logs_chb10/`.


## 14. Parked ideas
Self-attention (`--use_attention`) · focal loss · seizure oversampling · leave-one-patient-out · INT8/ONNX export · streaming inference with cached conv state · channel-level permutation importance · lead-off/bad-electrode detection · per-patient channel selection · dashboard.

## 15. Open questions / unverified
- **What was exp_018?** (not described.) **Why is `chb08_14` absent?**
- Provenance of channel set **c** (now known to be the set used by exp_019–021, but not how it was chosen) and of the owner's "primary/secondary" channel table.
- What the guide meant by "works with multiple patient files" (the report says the stage-1 SVM is patient-independent; the TCN is patient-specific). Which patient/seizures the faculty SHAP analysis used.
- Contents of `results/` beyond the three READMEs/folds (predictions not visible to assistants); whether CHB10 has been run; why CHB15 failed.
- How the PDK feeds the Pi (O3); electrical-safety requirements; Pi software stack (Python/numba/torch on ARM64).
- Does the real-data run of `channel_analysis_multi.py` / the baselines work end to end? (written and tested on synthetic data only.)
*Resolved in v4:* channel set / feature set / data dir / epochs / seeds / recalibration for exp_019–021 (§0, §6.2).

**Added 2026-12-01:** Why are chb08_11 and chb10_12 never warned (look at their pre-onset EEG/feature trajectories)? What drives CHB10's spread-out false alarms? Do the results survive the 250 Hz / 50 Hz chain? Does a third patient behave like CHB10? *Resolved:* chb08_14 was missing (now downloaded, still excluded for comparability); exp_019 epoch confound (yes for 4/15 checkpoints → exp_030); set d vs c; standard vs depthwise.


## 16. Changelog
- **2026-12-02 (c, laptop / Claude Code, owner-approved edit).** `run_loso.py`: a fold whose training set has 0 hard-Preictal sequences is now SKIPPED with a `[warn]` line instead of stopping the whole run (`balance_idx` SystemExit). Cause: chb11 fold 1 trains only on chb11_82, onset 298 s into a file preceded by a 17 h gap ⇒ no recorded preictal (the earliest 4-min sequence ends at ~240 s, already inside the last-60-s Ictal zone or past the 10→1 min Preictal zone). Only triggers where the run used to crash. The LOSO header still prints the total fold count. Same skip added to `threshold_analysis.load_run` (a fold folder with no `fold_config.json` and no predictions is skipped with a `[warn]`), else the end-of-run analysis and `--collect` fail on chb11. chb12: chb12_27/28/29 lack all set-c channels ⇒ excluded (27 of 40 seizures, 10 folds).
- **2026-12-02 (b).** D9: filter option (a) chosen by the owner (notch at the recording's mains frequency; same as the seniors' code). Seniors' comparison table: scaling now the same. §7.0 step 2 updated.
- **2026-12-02.** exp_040 / exp_041 (no raw normalization) equivalent to exp_030 / exp_038 ⇒ **D8: raw normalization dropped**; new references exp_040 (CHB08) and exp_041 (CHB10). §6.8.1 table. §7.0 step 2: 60 Hz vs 50 Hz mains design question.
- **2026-12-01 (night).** §10: analysis of dropping the raw z-score (near no-op after RobustScaler; only ZCR shifts slightly) + proposal to switch to `none`; new `compare_raw_normalization.py`. §6.8: missed-seizure detail (chb10_12, chb08_11 detected 17–30 s after onset, never warned). §7.0 step 0.
- **2026-12-01 (late).** §4: exact hard-label timing (Preictal = 10 → 1 min before onset). §6.9: published reference point (Truong et al.: 81.2 % @ 0.16 FPR/h, SOP 30/SPH 5, interictal ≥ 4 h from seizures).
- **2026-12-01 — v5.** Added §0 new TL;DR (old kept as §0.1), §2.6 decisions-by-experiment (D1–D7), §6.6–6.10 (epoch check, CHB08 exp_022–032 table, CHB10 exp_033–039 table + per-seizure, chance level, 11 cross-experiment deductions), §7.0 proposed next steps, §11.2 channel-analysis results, issues 12–13, new files (`check_patient.py`, `download_chbmit.py`, `compare_data_configs.py`, `--conv`, `--exclude_files`, set d, soft-label/context baselines). CHB10 confirms the frozen TCN: 0.81 @ 0.91 FA/h at thr 0.5, val@1 0.76 @ 0.84; best model on CHB10. Nothing from v4 deleted.
- **2026-12-01 (CHB10 plan, declared BEFORE any CHB10 result).** Frozen configs = exp_030 TCN (set c, depthwise, 50 epochs, inter_ratio 1, seeds 42/123/2026, smooth_k 3, SOP 20) and exp_022/023 LR/RF (one 4 s window, soft labels). Pre-declared reporting rule: **primary = fixed threshold 0.5, secondary = val@1**; fixed-threshold sweeps are diagnostic only. CHB10 runs (same order as CHB08 minus set d, which was CHB08-specific and lost): LR c, RF c, LR c ctx, RF c ctx, TCN c, TCN standard conv c. No seizure is dropped after seeing results. Added `check_patient.py` (EDF header pre-flight: missing channels, seizure clusters, LOSO folds). Threshold improvement idea for later (not built): nested threshold selection from out-of-fold predictions on the training seizures (try on RF first; cheap). Synthetic EEG for training: decided against (cannot synthesise a preictal signature that the channel analysis could not even detect); synthetic signals stay for code/replay-harness tests.
- **2026-12-01 (results, exp_022–032; CHB08 LOSO, 5 folds × 3 seeds, raw strict SOP20).** Owner ran: LR/RF on set c (022/023), with 4-min context (024/025), on set d (026/027), set d + context (028/029); TCN 50 ep set c (030), set d (031), standard conv set c (032). Training runs write `README.txt`/`loso_summary.csv`/`loso_events.json` (no `_eval_k3` tag; the tag is only added by `--only_eval`).
  | run | thr 0.5 sens @ FA/h | best sens with FA ≤ 0.8 (sweep, diagnostic) | val@0.5 | val@1 |
  |---|---|---|---|---|
  | TCN c (030, new reference) | 0.80 @ 0.78 | 0.80 @ 0.78 | 0.33 @ 0.38 | 0.53 @ 0.73 |
  | TCN d (031) | 0.67 @ 1.04 | 0.53 @ 0.73 | 0.33 @ 0.38 | 0.47 @ 0.75 |
  | TCN standard conv c (032) | 0.73 @ 0.71 | 0.73 @ 0.71 | 0.27 @ 0.40 | 0.40 @ 0.53 |
  | LR c (022) | 0.80 @ 1.29 | 0.80 @ 0.80 | 0.40 @ 0.78 | 0.47 @ 1.15 |
  | RF c (023) | 1.00 @ 0.95 | 0.60 @ 0.44 | 0.20 @ 0.20 | 0.73 @ 0.67 |
  | LR / RF c + context (024/025) | 0.27 @ 0.86 / 0.13 @ 0.62 | 0.27 / 0.80 (single point) | 0.20 / 0.00 | 0.27 / 0.13 |
  | LR / RF d (026/027) | 0.93 @ 1.09 / 0.93 @ 1.00 | 0.73 / 0.27 | 0.53 / 0.13 | 0.53 / 0.33 |
  Per seizure at thr 0.5 (hits of 3): TCN c 02:2 05:3 11:1 13:3 21:3; TCN d 02:3 05:3 11:1 13:3 21:0; TCN std 02:3 05:3 11:0 13:3 21:2. FAs (3 seeds): c 35, d 47, std 32; concentrated in chb08_24/29/10 as before.
  **Conclusions (5 seizures: ±1 seizure = noise):** (1) channel set d is not better than c (loses chb08_21, more FAs) ⇒ **keep set c**; (2) standard conv ≈ depthwise ⇒ DSC is not a bottleneck, keep depthwise; (3) one-window LR/RF match the TCN (RF best on val@1) ⇒ no evidence yet that the TCN's 4-min context adds information with the current features; (4) naive 4-min summaries hurt LR/RF (higher val window F1, lower event sensitivity, shorter leads) — likely overfitting slow per-file state; (5) the 50-epoch TCN reproduces exp_019 (0.80 @ 0.78 vs 0.73 @ 0.82) ⇒ exp_030 is the reference; (6) **biggest gap in every run is fixed-0.5 vs validation-chosen thresholds** (validation fold has one seizure) ⇒ threshold selection is the weakest link; (7) chb08_11 is hard for every model. Proposed: freeze TCN-c (030 config) AND RF-c (023 config) plus the threshold rules BEFORE running CHB10.
- **2026-12-01.** Added **channel set d** = `T8-P8-0, FT10-T8, P3-O1, P7-O1, C4-P4, F4-C4, P4-O2, P8-O2` to `preprocess_chbmit.CHANNEL_SETS` (channels picked by `top8_diverse` in ≥ 3/5 fold-safe folds; mildly leaky because the selection frequency pools all folds; evidence weak, nothing beat the null). Added `pipeline_patient.py --exclude_files` so the set-d build `4s_windows_v4_d` uses the same 19 files as `4s_windows_v4` (chb08_14 now downloaded but excluded for comparability); fixed the stale 'N total features' print. Added `compare_data_configs.py` (checks two builds differ only in channels). **Plan:** run baselines and the 50-epoch TCN reference on BOTH c (`4s_windows_v4`) and d (`4s_windows_v4_d`) — c-vs-d at matched settings is the channel ablation; standard-conv TCN on c. Owner now runs everything manually.
- **2026-11-30 (late).** Owner ran tests, `check_best_epochs.py` and the full channel analysis (`channel_analysis_out/chb08_v1`, 5 seizure + 14 normal files, chb08_14 excluded via folds_json). **Best-epoch check: 4/15 exp_019 checkpoints come from epochs 51–60** (fold0 seeds 2026/42 → 58/51; fold4 seeds 123/2026 → 53/59) ⇒ the 60-vs-50 confound is real for folds 0 and 4; exp_019 rerun at 50 epochs approved. **Channel analysis headline: no channel × feature has a mean pre-vs-interictal effect above the timing-matched null p95 (n_features_exceeding_null = 0 for all 23 channels); max score_top 0.093 (P3-O1); ictal effects are much larger (0.30–0.46).** chb08_05 shows a strong change on almost every channel (dominates means). T8-P8-0 ≡ T8-P8-1 and T7-P7 ≡ P7-T7 (|r| = 1, duplicate signals). Parieto-occipital P3-O1 (5/5 seizures same sign) and P4-O2 (4/5) are the most consistent; current set c scores 0.020. Added `--conv {depthwise,standard}` to `eeg_tcn.py`/`run_loso.py` (default depthwise, verified bit-identical to the old code; standard = 52,212 params, causal, RF 127; conv type saved in checkpoint/README).
- **2026-11-30.** Task C audit done (`TCN_MATH_AUDIT.md`, `test_tcn_math.py`): no bugs, 23,940 params for 80 inputs. Baselines now default to soft labels; added `--context summary`. Added `check_best_epochs.py` for the 60-vs-50-epoch question (checkpoint = best val macro-F1, no early stopping, so extra epochs only matter if a best epoch is > 50). Decided not to rerun exp_021 (same seeds would reproduce it); rerun exp_019 at 50 epochs only if the checker shows late best epochs.
- **2026-11-27 — v4.** Verified exp_019–021 configuration from `chb08_config.json`, `README_19/20/21.txt`, `folds_*.json` (channel set c, feature set F, 80 inputs, `4s_windows_v4`, 19 EDFs, 60 vs 50 epochs, `inter_ratio 0` = all interictal). Recorded the approved order (channel analysis first), the Antigravity-only execution rule, handoff content (exp_021 sweep, per-seizure hits, false-alarm recurrence, Task C audit pending). Added `channel_analysis_multi.py`, `baseline_common.py`, `baseline_logistic_regression.py`, `baseline_random_forest.py`, `ANTIGRAVITY_INSTRUCTIONS.md` (tested on synthetic data only). Corrected: `dynamic_weights.py`/`channel_analysis.py`/`heatmap_gen.py` ARE in the project files.
- **2026-11-27 — v3.** Full re-audit against the files synced 2026-11-26. **Corrected v2's description of the code** (window 4 s not 1 s; causal filter + notch not zero-phase FIR; fuzzy 20/10 cross-file labels not hard 30/30; RobustScaler test-set bug was already fixed; last-timestep + LayerNorm defaults, ≈ 22 k parameters, RF 127; event-level evaluation, LOSO and tests exist; `pipeline_patient` none-normalization crash doesn't exist; checkpoints are self-describing). Added the owner's 2026-11-26 results, corrections and hypothesis, and the owner's L6 standing instruction. Condensed the reference sections. Kept and re-verified: Higuchi FD D−1, z-score invariance numerics.
- **v2 (2026-11-16) — superseded; contained the errors above.**