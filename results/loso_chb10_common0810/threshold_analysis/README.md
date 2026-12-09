# Threshold analysis — chb10

Run: `results/loso_chb10_common0810` · folds 7 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.05 ± 0.08 | 0.3/7 | 6.0 | 0.40 ± 0.04 | 54 | 15.9 | 7.0 | 0.13 | 2,970 | 333 | 49,759 | 10,598 | 0.90 | 0.176 |
| 0.2 | 0.52 ± 0.08 | 3.7/7 | 2.0 | 1.27 ± 0.03 | 170 | 14.4 | 7.0 | 0.34 | 2,094 | 1,209 | 11,222 | 49,135 | 0.63 | 0.814 |
| 0.3 | 0.48 ± 0.08 | 3.3/7 | 1.7 | 1.10 ± 0.07 | 147 | 15.3 | 7.0 | 0.31 | 1,904 | 1,399 | 8,153 | 52,204 | 0.58 | 0.865 |
| 0.4 | 0.62 ± 0.08 | 4.3/7 | 0.7 | 0.95 ± 0.07 | 128 | 15.7 | 6.7 | 0.27 | 1,652 | 1,651 | 6,131 | 54,226 | 0.50 | 0.898 |
| **0.5** | **0.71 ± 0.00** | 5.0/7 | 0.0 | **0.72 ± 0.07** | 96 | 15.9 | 6.7 | 0.21 | 1,338 | 1,965 | 4,612 | 55,745 | 0.41 | 0.924 |
| 0.6 | 0.71 ± 0.00 | 5.0/7 | 0.0 | 0.57 ± 0.09 | 77 | 15.0 | 6.3 | 0.17 | 1,059 | 2,244 | 3,391 | 56,966 | 0.32 | 0.944 |
| 0.7 | 0.67 ± 0.08 | 4.7/7 | 0.0 | 0.48 ± 0.07 | 65 | 13.1 | 6.0 | 0.15 | 780 | 2,523 | 2,221 | 58,136 | 0.24 | 0.963 |
| 0.8 | 0.52 ± 0.16 | 3.7/7 | 0.0 | 0.28 ± 0.07 | 37 | 8.9 | 5.7 | 0.09 | 404 | 2,899 | 1,202 | 59,155 | 0.12 | 0.980 |
| 0.9 | 0.10 ± 0.08 | 0.7/7 | 0.0 | 0.13 ± 0.03 | 17 | 12.1 | 5.0 | 0.04 | 116 | 3,187 | 313 | 60,044 | 0.04 | 0.995 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb10_12 @ 6313 s | 0/3 | 1/3 (13′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb10_20 @ 6888 s | 0/3 | 3/3 (11′) | 3/3 (16′) | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (18′) | 1/3 (3′) | 0/3 |
| chb10_27 @ 2382 s | 0/3 | 3/3 (16′) | 3/3 (15′) | 3/3 (12′) | 3/3 (10′) | 3/3 (8′) | 3/3 (6′) | 2/3 (3′) | 0/3 |
| chb10_30 @ 3021 s | 1/3 (16′) | 1/3 (15′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb10_31 @ 3801 s | 0/3 | 3/3 (16′) | 3/3 (15′) | 3/3 (14′) | 3/3 (13′) | 3/3 (12′) | 2/3 (10′) | 2/3 (7′) | 0/3 |
| chb10_38 @ 4618 s | 0/3 | 0/3 | 0/3 | 2/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (16′) | 3/3 (13′) | 1/3 (14′) |
| chb10_89 @ 1383 s | 0/3 | 0/3 | 1/3 (15′) | 2/3 (17′) | 3/3 (17′) | 3/3 (17′) | 3/3 (14′) | 3/3 (12′) | 1/3 (10′) |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 52,889 (85%) | 4,560 (7%) | 396 (1%) | 4,261 (7%) | 62,106 |
| **Preictal** | 780 (55%) | 588 (42%) | 48 (3%) | 0 (0%) | 1,416 |
| **Ictal** | 155 (48%) | 41 (13%) | 121 (38%) | 4 (1%) | 321 |
| **Postictal** | 680 (47%) | 2 (0%) | 8 (1%) | 756 (52%) | 1,446 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 58,586 (92%) | 4,562 (7%) | 404 (1%) | 63,552 |
| **Preictal** | 780 (55%) | 588 (42%) | 48 (3%) | 1,416 |
| **Ictal** | 159 (50%) | 41 (13%) | 121 (38%) | 321 |

Macro-F1 per seed — 4-class: 42: 0.421, 123: 0.400, 2026: 0.377 · 3-class: 42: 0.484, 123: 0.460, 2026: 0.459

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 17,954 (87%) | 1,427 (7%) | 110 (1%) | 1,211 (6%) | 20,702 |
| **Preictal** | 271 (57%) | 188 (40%) | 13 (3%) | 0 (0%) | 472 |
| **Ictal** | 53 (50%) | 10 (9%) | 44 (41%) | 0 (0%) | 107 |
| **Postictal** | 216 (45%) | 0 (0%) | 3 (1%) | 263 (55%) | 482 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 17,897 (86%) | 1,471 (7%) | 149 (1%) | 1,185 (6%) | 20,702 |
| **Preictal** | 256 (54%) | 206 (44%) | 10 (2%) | 0 (0%) | 472 |
| **Ictal** | 56 (52%) | 12 (11%) | 36 (34%) | 3 (3%) | 107 |
| **Postictal** | 228 (47%) | 0 (0%) | 4 (1%) | 250 (52%) | 482 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 17,038 (82%) | 1,662 (8%) | 137 (1%) | 1,865 (9%) | 20,702 |
| **Preictal** | 253 (54%) | 194 (41%) | 25 (5%) | 0 (0%) | 472 |
| **Ictal** | 46 (43%) | 19 (18%) | 41 (38%) | 1 (1%) | 107 |
| **Postictal** | 236 (49%) | 2 (0%) | 1 (0%) | 243 (50%) | 482 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 1,338 | FN 1,965 |
| normal (outside every exclusion zone) | FP 4,612 | TN 55,745 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

96 counted false alarms over 3 seeds (32.0 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 73 (76%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 9 (9%) |
| short: ≤ 2 decisions (≤ 16 s) | 21 (22%) |
| still ON at the end of the file | 4 (4%) |
| category: interictal (> 60 min from any seizure) | 69 (72%) |
| category: pre-onset 20-60 min (just outside the warning window) | 13 (14%) |
| category: post-seizure 10-60 min after offset | 9 (9%) |
| category: file start (<= 5 min after the first decision) | 5 (5%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 14,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 54 (56%) | 77% | 60% |
| file-level state (the whole file differs from the fold) | 8 (8%) | 6% | 7% |
| no input beyond normal variation | 34 (35%) | 17% | 33% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 11 (11%) | 19% | 10% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 6 (6%) | 6% | 6% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 21 (22%) | 53% | 15% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 41 (43%) | 59% | 49% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 7 (IQR 3–26); warnings that hit median 5 (IQR 3–12).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.71 | 0.72 |
| 2 | 0.71 | 0.68 |
| 3 | 0.71 | 0.60 |
| 4 | 0.67 | 0.56 |
| 5 | 0.62 | 0.54 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 11 | 29.1 | 0.38 |
| 04-08 | 28 | 31.5 | 0.89 |
| 08-12 | 22 | 16.3 | 1.35 |
| 12-16 | 6 | 8.5 | 0.71 |
| 16-20 | 14 | 21.4 | 0.65 |
| 20-24 | 15 | 27.3 | 0.55 |

**Files with most false alarms**: chb10_13 9, chb10_17 9, chb10_06 8, chb10_21 8, chb10_03 7, chb10_20 7, chb10_31 7, chb10_18 6

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| FT10-T8_kurtosis | 3.16 | 0.14 | 5.37 | 0.27 | 0.186 |
| P3-O1_kurtosis | 3.00 | 0.20 | 5.23 | 0.34 | 0.101 |
| C3-P3_kurtosis | 2.00 | 0.12 | 2.66 | 0.19 | 0.088 |
| FP1-F3_hjorth_mobility | 1.30 | 0.07 | 3.39 | 0.34 | 0.046 |
| P4-O2_kurtosis | 1.28 | 0.05 | 1.34 | 0.06 | 0.110 |
| FZ-CZ_kurtosis | 1.11 | 0.07 | 0.98 | 0.04 | 0.073 |
| F4-C4_hjorth_mobility | 1.09 | 0.09 | 2.45 | 0.13 | 0.037 |
| P3-O1_hjorth_activity | 1.06 | 0.09 | 0.66 | 0.10 | 0.025 |
| FT10-T8_hjorth_complexity | -1.04 | 0.02 | -1.83 | 0.06 | 0.020 |
| FP1-F3_zero_crossing_rate | 1.03 | 0.07 | 3.09 | 0.26 | 0.038 |
| FT10-T8_hjorth_mobility | 0.95 | 0.01 | 1.95 | 0.11 | 0.016 |
| FZ-CZ_hjorth_mobility | 0.91 | 0.00 | 1.16 | 0.00 | 0.042 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 76% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 08-12 h: 1.35/h, lowest 00-04 h: 0.38/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.71 @ 0.60 FA/h vs 0.71 @ 0.72 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb10_02 | 53.1 | 2.13 | 0.67 | preictal-like | interictal | 20.9 | 20.8 | transient | fast/EMG-like | F4-C4_hjorth_mobility +6.8*; F4-C4_zero_crossing_rate +5.9*; F3-C3_zero_crossing_rate +3.5 |
| 3/3 | chb10_03 | 77.8 | 0.93 | 0.74 | preictal-like | interictal | 18.5 | 23.2 | file-level state | complexity | FT10-T8_higuchi_fd -4.6*; FT10-T8_gamma_beta_ratio -3.6; C3-P3_beta_alpha_ratio -3.5 |
| 3/3 | chb10_06 | 18.7 | 2.67 | 0.75 | preictal-like | interictal | 13.4 | 4.2 | transient | - | C3-P3_gamma_beta_ratio -4.5*; P3-O1_theta_alpha_ratio +2.6; P4-O2_theta_alpha_ratio +2.5 |
| 3/3 | chb10_06 | 19.9 | 0.13 | 0.52 | preictal-like | interictal | 13.4 | 4.2 | no input beyond normal variation | - | C3-P3_hjorth_complexity -2.8; C3-P3_hjorth_activity +2.7; C3-P3_theta_beta_ratio +2.6 |
| 3/3 | chb10_06 | 115.5 | 4.00 | 0.85 | preictal-like | interictal | 11.8 | 5.8 | transient | spiky/transient | FT10-T8_kurtosis +8.2*; FP1-F3_theta_alpha_ratio +2.8; F3-C3_higuchi_fd -2.6 |
| 3/3 | chb10_08 | 114.7 | 5.33 | 0.96 | preictal-like | interictal | 7.8 | 9.8 | no input beyond normal variation | - | P3-O1_hjorth_mobility +2.9; P3-O1_zero_crossing_rate +2.5; C3-P3_kurtosis +2.3 |
| 3/3 | chb10_13 | 80.0 | 1.47 | 0.65 | preictal-like | interictal | 14.6 | 19.2 | transient | fast/EMG-like | FP1-F3_hjorth_mobility +6.4*; FP1-F3_zero_crossing_rate +6.1*; FP1-F3_hjorth_complexity -3.5 |
| 3/3 | chb10_13 | 105.0 | 0.27 | 0.51 | preictal-like | interictal | 14.2 | 19.7 | transient | spiky/transient | F3-C3_kurtosis +5.3*; FP1-F3_kurtosis +4.4*; P3-O1_kurtosis +3.0 |
| 3/3 | chb10_13 | 106.3 | 1.73 | 0.75 | preictal-like | interictal | 14.2 | 19.7 | no input beyond normal variation | - | FZ-CZ_gamma_beta_ratio +3.5; FP1-F3_hjorth_mobility +3.0; FP1-F3_theta_beta_ratio -2.9 |
| 3/3 | chb10_13 | 117.6 | 0.40 | 0.68 | preictal-like | interictal | 14.0 | 19.9 | transient | spiky/transient | FT10-T8_kurtosis +7.8*; C3-P3_kurtosis +3.2; C3-P3_zero_crossing_rate -2.9 |
| 3/3 | chb10_14 | 98.8 | 5.20 | 0.79 | preictal-like | interictal | 12.3 | 21.6 | no input beyond normal variation | - | C3-P3_kurtosis +3.7; FT10-T8_beta_alpha_ratio +2.7; FT10-T8_hjorth_complexity -2.3 |
| 3/3 | chb10_14 | 100.2 | 1.47 | 0.51 | preictal-like | interictal | 12.3 | 21.6 | no input beyond normal variation | - | P3-O1_theta_alpha_ratio +2.7; FT10-T8_beta_alpha_ratio +2.6; F3-C3_higuchi_fd -2.5 |
| 3/3 | chb10_17 | 61.2 | 2.00 | 0.59 | preictal-like | interictal | 6.9 | 3.0 | no input beyond normal variation | - | F3-C3_kurtosis +3.7; P3-O1_theta_beta_ratio +2.3; F4-C4_gamma_beta_ratio -2.3 |
| 3/3 | chb10_18 | 4.6 | 7.20 | 0.71 | preictal-like | file start | 5.8 | 4.0 | transient | complexity,spiky/transient | FT10-T8_hjorth_complexity -4.5*; FT10-T8_kurtosis +4.4*; FT10-T8_theta_beta_ratio -3.6 |
| 3/3 | chb10_18 | 6.3 | 17.60 | 0.75 | preictal-like | file start | 5.8 | 4.0 | transient | - | P3-O1_gamma_beta_ratio +3.5; F3-C3_kurtosis +2.8; FZ-CZ_kurtosis +2.5 |
| 3/3 | chb10_19 | 89.6 | 2.80 | 0.73 | preictal-like | interictal | 2.4 | 7.4 | no input beyond normal variation | - | FZ-CZ_kurtosis +3.7; P4-O2_hjorth_complexity -2.9; FZ-CZ_beta_alpha_ratio +2.8 |
| 3/3 | chb10_19 | 91.2 | 1.20 | 0.74 | preictal-like | interictal | 2.4 | 7.5 | no input beyond normal variation | - | FP1-F3_kurtosis +2.9; F4-C4_theta_alpha_ratio +2.3; P4-O2_hjorth_complexity -2.1 |
| 3/3 | chb10_20 | 61.6 | 4.80 | 1.00 | ictal-like | pre-onset 20-60 min | 0.9 | 9.0 | transient | amplitude,fast/EMG-like,spiky/transient | P3-O1_kurtosis +19.3*; P4-O2_kurtosis +10.8*; P3-O1_hjorth_activity +9.6* |
| 3/3 | chb10_20 | 88.2 | 0.53 | 0.68 | preictal-like | pre-onset 20-60 min | 0.4 | 9.4 | transient | fast/EMG-like | F4-C4_hjorth_mobility +7.0*; F4-C4_zero_crossing_rate +5.3*; FP1-F3_hjorth_mobility +4.4* |
| 3/3 | chb10_21 | 26.8 | 0.13 | 0.52 | ictal-like | post-seizure 10-60 min after offset | 12.3 | 10.4 | transient | amplitude,spiky/transient | C3-P3_kurtosis +11.5*; P3-O1_kurtosis +8.7*; P3-O1_hjorth_activity +6.9* |
| 3/3 | chb10_21 | 71.0 | 2.40 | 0.72 | preictal-like | interictal | 11.5 | 11.2 | transient | spiky/transient | P3-O1_kurtosis +7.2*; C3-P3_kurtosis +4.8*; FT10-T8_kurtosis +3.8 |
| 3/3 | chb10_21 | 71.9 | 0.40 | 0.62 | preictal-like | interictal | 11.5 | 11.2 | transient | amplitude,spiky/transient | P3-O1_hjorth_activity +5.6*; C3-P3_hjorth_activity +5.5*; FZ-CZ_kurtosis +4.1* |
| 3/3 | chb10_31 | 9.9 | 0.53 | 0.54 | preictal-like | pre-onset 20-60 min | 0.9 | 6.2 | transient | spiky/transient | P3-O1_kurtosis +13.6*; P4-O2_gamma_beta_ratio -4.6*; FP1-F3_kurtosis +3.5 |
| 3/3 | chb10_31 | 11.1 | 10.40 | 0.85 | preictal-like | pre-onset 20-60 min | 0.9 | 6.2 | file-level state | - | P4-O2_gamma_beta_ratio -4.5*; C3-P3_kurtosis +3.1; P4-O2_higuchi_fd -3.0 |
| 3/3 | chb10_89 | 109.5 | 0.27 | 0.55 | preictal-like | interictal | n/a | 18.2 | no input beyond normal variation | - | FZ-CZ_hjorth_complexity -3.0; FT10-T8_gamma_beta_ratio +2.8; FT10-T8_beta_alpha_ratio +2.6 |
| 2/3 | chb10_02 | 52.2 | 0.53 | 0.63 | preictal-like | interictal | 20.9 | 20.8 | transient | fast/EMG-like,spiky/transient | FT10-T8_kurtosis +5.8*; F4-C4_hjorth_mobility +5.0*; F4-C4_zero_crossing_rate +4.4* |
| 2/3 | chb10_03 | 34.3 | 0.13 | 0.54 | preictal-like | interictal | 19.2 | 22.5 | transient | spiky/transient | C3-P3_kurtosis +5.2*; F4-C4_beta_alpha_ratio -3.1; P3-O1_hjorth_complexity -3.0 |
| 2/3 | chb10_06 | 31.1 | 0.53 | 0.51 | preictal-like | interictal | 13.2 | 4.4 | no input beyond normal variation | - | P3-O1_kurtosis +2.3; P4-O2_theta_alpha_ratio +2.3; P3-O1_theta_alpha_ratio +1.9 |
| 2/3 | chb10_07 | 92.4 | 0.13 | 0.52 | preictal-like | interictal | 10.2 | 7.5 | transient | fast/EMG-like,spiky/transient | F4-C4_kurtosis +7.3*; F4-C4_zero_crossing_rate +5.9*; F4-C4_hjorth_mobility +5.6* |
| 2/3 | chb10_07 | 93.1 | 0.13 | 0.50 | preictal-like | interictal | 10.2 | 7.5 | file-level state | fast/EMG-like | F4-C4_hjorth_mobility +5.2*; F4-C4_zero_crossing_rate +4.8*; FP1-F3_zero_crossing_rate +4.3* |
| 2/3 | chb10_08 | 115.4 | 4.40 | 0.85 | preictal-like | interictal | 7.8 | 9.8 | no input beyond normal variation | - | P4-O2_beta_alpha_ratio +2.3; P4-O2_kurtosis +2.3; P3-O1_theta_alpha_ratio -2.1 |
| 2/3 | chb10_13 | 48.8 | 2.13 | 0.68 | preictal-like | interictal | 15.1 | 18.7 | transient | spiky/transient | FP1-F3_kurtosis +5.0*; FZ-CZ_kurtosis +4.1*; FT10-T8_kurtosis +3.9 |
| 2/3 | chb10_13 | 50.2 | 2.13 | 0.66 | preictal-like | interictal | 15.1 | 18.8 | transient | spiky/transient | P3-O1_kurtosis +4.9*; FP1-F3_kurtosis +3.6; FP1-F3_zero_crossing_rate +3.4 |
| 2/3 | chb10_17 | 85.4 | 17.07 | 0.87 | preictal-like | interictal | 6.5 | 3.4 | no input beyond normal variation | - | C3-P3_hjorth_complexity -2.2; F3-C3_gamma_beta_ratio -2.2; C3-P3_kurtosis +2.0 |
| 2/3 | chb10_17 | 95.1 | 6.00 | 0.78 | preictal-like | interictal | 6.3 | 3.5 | no input beyond normal variation | - | FP1-F3_gamma_beta_ratio -2.6; C3-P3_higuchi_fd -2.5; F3-C3_theta_alpha_ratio +2.4 |
| 2/3 | chb10_17 | 103.9 | 1.20 | 0.59 | preictal-like | interictal | 6.2 | 3.7 | transient | spiky/transient | FP1-F3_kurtosis +4.9*; P3-O1_kurtosis +4.1*; FT10-T8_hjorth_complexity -2.8 |
| 2/3 | chb10_18 | 24.7 | 3.07 | 0.68 | preictal-like | interictal | 5.5 | 4.3 | transient | spiky/transient | FT10-T8_kurtosis +41.2*; C3-P3_kurtosis +4.0*; FT10-T8_hjorth_complexity -3.4 |
| 2/3 | chb10_19 | 24.0 | 5.60 | 0.79 | preictal-like | interictal | 3.5 | 6.3 | no input beyond normal variation | - | FT10-T8_kurtosis +2.8; C3-P3_theta_alpha_ratio +2.7; P3-O1_theta_alpha_ratio +2.6 |
| 2/3 | chb10_19 | 25.8 | 0.40 | 0.54 | preictal-like | interictal | 3.5 | 6.4 | transient | spiky/transient | FP1-F3_kurtosis +5.0*; P4-O2_kurtosis +3.6; P3-O1_theta_alpha_ratio +2.8 |
| 2/3 | chb10_20 | 35.2 | 0.27 | 0.56 | ictal-like | interictal | 1.3 | 8.5 | transient | amplitude,fast/EMG-like,spiky/transient | FT10-T8_kurtosis +17.9*; C3-P3_hjorth_activity +6.4*; P3-O1_hjorth_activity +5.5* |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
