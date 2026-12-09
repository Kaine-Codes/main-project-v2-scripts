# Threshold analysis — chb10

Run: `results/loso_chb10_chb10top` · folds 7 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.05 ± 0.08 | 0.3/7 | 6.0 | 0.41 ± 0.03 | 55 | 12.2 | 7.0 | 0.13 | 2,943 | 360 | 47,942 | 12,415 | 0.89 | 0.206 |
| 0.2 | 0.62 ± 0.08 | 4.3/7 | 1.3 | 1.15 ± 0.10 | 154 | 13.5 | 7.0 | 0.32 | 1,837 | 1,466 | 10,028 | 50,329 | 0.56 | 0.834 |
| 0.3 | 0.52 ± 0.08 | 3.7/7 | 1.7 | 1.03 ± 0.02 | 138 | 13.9 | 7.0 | 0.29 | 1,565 | 1,738 | 7,187 | 53,170 | 0.47 | 0.881 |
| 0.4 | 0.62 ± 0.08 | 4.3/7 | 0.7 | 0.87 ± 0.02 | 117 | 14.1 | 7.0 | 0.25 | 1,333 | 1,970 | 5,396 | 54,961 | 0.40 | 0.911 |
| **0.5** | **0.62 ± 0.08** | 4.3/7 | 0.7 | **0.72 ± 0.07** | 97 | 12.6 | 7.0 | 0.21 | 1,098 | 2,205 | 4,030 | 56,327 | 0.33 | 0.933 |
| 0.6 | 0.62 ± 0.08 | 4.3/7 | 0.0 | 0.59 ± 0.08 | 79 | 13.7 | 7.0 | 0.18 | 880 | 2,423 | 2,912 | 57,445 | 0.27 | 0.952 |
| 0.7 | 0.62 ± 0.08 | 4.3/7 | 0.0 | 0.45 ± 0.03 | 61 | 12.4 | 7.0 | 0.14 | 641 | 2,662 | 2,027 | 58,330 | 0.19 | 0.966 |
| 0.8 | 0.43 ± 0.00 | 3.0/7 | 0.3 | 0.25 ± 0.07 | 34 | 8.9 | 7.0 | 0.08 | 328 | 2,975 | 911 | 59,446 | 0.10 | 0.985 |
| 0.9 | 0.05 ± 0.08 | 0.3/7 | 0.0 | 0.10 ± 0.09 | 13 | 7.2 | 6.7 | 0.03 | 104 | 3,199 | 216 | 60,141 | 0.03 | 0.996 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb10_12 @ 6313 s | 1/3 (12′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb10_20 @ 6888 s | 0/3 | 3/3 (16′) | 3/3 (18′) | 3/3 (16′) | 3/3 (11′) | 1/3 (15′) | 1/3 (15′) | 0/3 | 0/3 |
| chb10_27 @ 2382 s | 0/3 | 3/3 (15′) | 3/3 (12′) | 3/3 (11′) | 3/3 (10′) | 3/3 (7′) | 3/3 (3′) | 3/3 (2′) | 0/3 |
| chb10_30 @ 3021 s | 0/3 | 2/3 (10′) | 1/3 (6′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb10_31 @ 3801 s | 0/3 | 3/3 (14′) | 3/3 (13′) | 3/3 (13′) | 3/3 (13′) | 3/3 (12′) | 3/3 (11′) | 2/3 (6′) | 0/3 |
| chb10_38 @ 4618 s | 0/3 | 0/3 | 0/3 | 1/3 (20′) | 1/3 (20′) | 3/3 (18′) | 3/3 (19′) | 3/3 (15′) | 1/3 (7′) |
| chb10_89 @ 1383 s | 0/3 | 2/3 (9′) | 1/3 (18′) | 3/3 (14′) | 3/3 (14′) | 3/3 (17′) | 3/3 (16′) | 1/3 (15′) | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 55,219 (89%) | 4,056 (7%) | 328 (1%) | 2,503 (4%) | 62,106 |
| **Preictal** | 939 (66%) | 476 (34%) | 1 (0%) | 0 (0%) | 1,416 |
| **Ictal** | 122 (38%) | 55 (17%) | 143 (45%) | 1 (0%) | 321 |
| **Postictal** | 623 (43%) | 1 (0%) | 4 (0%) | 818 (57%) | 1,446 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 59,163 (93%) | 4,057 (6%) | 332 (1%) | 63,552 |
| **Preictal** | 939 (66%) | 476 (34%) | 1 (0%) | 1,416 |
| **Ictal** | 123 (38%) | 55 (17%) | 143 (45%) | 321 |

Macro-F1 per seed — 4-class: 42: 0.452, 123: 0.439, 2026: 0.456 · 3-class: 42: 0.507, 123: 0.470, 2026: 0.503

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,204 (88%) | 1,478 (7%) | 84 (0%) | 936 (5%) | 20,702 |
| **Preictal** | 308 (65%) | 164 (35%) | 0 (0%) | 0 (0%) | 472 |
| **Ictal** | 39 (36%) | 18 (17%) | 50 (47%) | 0 (0%) | 107 |
| **Postictal** | 210 (44%) | 1 (0%) | 1 (0%) | 270 (56%) | 482 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,397 (89%) | 1,418 (7%) | 163 (1%) | 724 (3%) | 20,702 |
| **Preictal** | 314 (67%) | 158 (33%) | 0 (0%) | 0 (0%) | 472 |
| **Ictal** | 45 (42%) | 13 (12%) | 49 (46%) | 0 (0%) | 107 |
| **Postictal** | 207 (43%) | 0 (0%) | 2 (0%) | 273 (57%) | 482 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,618 (90%) | 1,160 (6%) | 81 (0%) | 843 (4%) | 20,702 |
| **Preictal** | 317 (67%) | 154 (33%) | 1 (0%) | 0 (0%) | 472 |
| **Ictal** | 38 (36%) | 24 (22%) | 44 (41%) | 1 (1%) | 107 |
| **Postictal** | 206 (43%) | 0 (0%) | 1 (0%) | 275 (57%) | 482 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 1,098 | FN 2,205 |
| normal (outside every exclusion zone) | FP 4,030 | TN 56,327 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

97 counted false alarms over 3 seeds (32.3 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 75 (77%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 9 (9%) |
| short: ≤ 2 decisions (≤ 16 s) | 29 (30%) |
| still ON at the end of the file | 0 (0%) |
| category: interictal (> 60 min from any seizure) | 70 (72%) |
| category: pre-onset 20-60 min (just outside the warning window) | 12 (12%) |
| category: file start (<= 5 min after the first decision) | 9 (9%) |
| category: post-seizure 10-60 min after offset | 6 (6%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 14,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 57 (59%) | 91% | 62% |
| file-level state (the whole file differs from the fold) | 9 (9%) | 0% | 7% |
| no input beyond normal variation | 31 (32%) | 9% | 31% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 14 (14%) | 13% | 9% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 7 (7%) | 2% | 5% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 19 (20%) | 39% | 15% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 54 (56%) | 78% | 51% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 4 (IQR 2–18); warnings that hit median 4 (IQR 2–15).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.62 | 0.72 |
| 2 | 0.52 | 0.63 |
| 3 | 0.48 | 0.60 |
| 4 | 0.48 | 0.54 |
| 5 | 0.48 | 0.47 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 14 | 29.1 | 0.48 |
| 04-08 | 29 | 31.5 | 0.92 |
| 08-12 | 28 | 16.3 | 1.72 |
| 12-16 | 5 | 8.5 | 0.59 |
| 16-20 | 9 | 21.4 | 0.42 |
| 20-24 | 12 | 27.3 | 0.44 |

**Files with most false alarms**: chb10_08 12, chb10_19 11, chb10_20 8, chb10_14 8, chb10_21 8, chb10_17 7, chb10_05 6, chb10_13 6

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| FT10-T8_kurtosis | 4.01 | 0.28 | 7.96 | 0.33 | 0.186 |
| T7-P7_kurtosis | 2.18 | 0.20 | 3.34 | 0.30 | 0.150 |
| C3-P3_kurtosis | 2.01 | 0.09 | 2.43 | 0.17 | 0.088 |
| CZ-PZ_kurtosis | 1.52 | 0.11 | 1.01 | 0.04 | 0.093 |
| FT10-T8_hjorth_activity | 1.45 | 0.08 | 1.48 | 0.09 | 0.048 |
| T7-P7_hjorth_activity | 1.41 | 0.06 | 1.05 | 0.00 | 0.011 |
| FP1-F3_hjorth_mobility | 1.37 | 0.07 | 2.96 | 0.22 | 0.046 |
| FP1-F3_kurtosis | 1.36 | 0.09 | 1.96 | 0.13 | 0.087 |
| FZ-CZ_kurtosis | 1.24 | 0.11 | 1.24 | 0.02 | 0.073 |
| F3-C3_kurtosis | 1.19 | 0.05 | 1.71 | 0.15 | 0.063 |
| FP1-F3_zero_crossing_rate | 1.11 | 0.08 | 2.80 | 0.17 | 0.038 |
| FP1-F3_hjorth_activity | 1.03 | 0.01 | 0.99 | 0.02 | 0.008 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 77% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 08-12 h: 1.72/h, lowest 16-20 h: 0.42/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.48 @ 0.60 FA/h vs 0.62 @ 0.72 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb10_03 | 79.4 | 0.13 | 0.50 | preictal-like | interictal | 18.4 | 23.2 | file-level state | complexity,spiky/transient | FT10-T8_higuchi_fd -5.6*; FT10-T8_gamma_beta_ratio -4.3*; F4-C4_kurtosis +4.2* |
| 3/3 | chb10_03 | 81.4 | 0.40 | 0.50 | preictal-like | interictal | 18.4 | 23.2 | transient | spiky/transient | T7-P7_kurtosis +10.7*; CZ-PZ_kurtosis +4.9*; FT10-T8_gamma_beta_ratio -4.7* |
| 3/3 | chb10_05 | 98.6 | 1.73 | 0.75 | ictal-like | interictal | 14.1 | 3.5 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +21.2*; FZ-CZ_kurtosis +5.3*; C3-P3_kurtosis +4.5* |
| 3/3 | chb10_05 | 99.8 | 0.27 | 0.50 | ictal-like | interictal | 14.1 | 3.6 | file-level state | amplitude | T7-P7_hjorth_activity +4.5*; T7-P7_theta_alpha_ratio -4.1*; C3-P3_gamma_beta_ratio +3.3 |
| 3/3 | chb10_05 | 116.0 | 0.27 | 0.56 | ictal-like | interictal | 13.8 | 3.8 | transient | amplitude,fast/EMG-like,spiky/transient | CZ-PZ_hjorth_mobility +6.5*; FT10-T8_kurtosis +5.7*; CZ-PZ_kurtosis +5.4* |
| 3/3 | chb10_08 | 28.2 | 0.27 | 0.67 | preictal-like | interictal | 9.3 | 8.4 | transient | spiky/transient | FT10-T8_kurtosis +12.8*; T7-P7_kurtosis +7.6*; FT10-T8_hjorth_activity +3.8 |
| 3/3 | chb10_08 | 29.4 | 1.07 | 0.69 | preictal-like | interictal | 9.3 | 8.4 | file-level state | spiky/transient | FT10-T8_kurtosis +4.2*; T7-P7_kurtosis +3.3; F3-C3_zero_crossing_rate -2.8 |
| 3/3 | chb10_08 | 115.0 | 0.27 | 0.51 | preictal-like | interictal | 7.8 | 9.8 | no input beyond normal variation | - | FZ-CZ_theta_alpha_ratio +2.0; FZ-CZ_kurtosis -1.7; F4-C4_beta_alpha_ratio +1.6 |
| 3/3 | chb10_13 | 49.1 | 2.40 | 0.70 | preictal-like | interictal | 15.1 | 18.7 | transient | spiky/transient | FP1-F3_kurtosis +5.0*; C3-P3_kurtosis +4.7*; FZ-CZ_kurtosis +4.1* |
| 3/3 | chb10_14 | 8.2 | 1.20 | 0.60 | preictal-like | file start | 13.8 | 20.1 | no input beyond normal variation | - | T7-P7_theta_beta_ratio -3.9; T7-P7_beta_alpha_ratio +3.5; T7-P7_zero_crossing_rate +3.3 |
| 3/3 | chb10_14 | 55.6 | 0.40 | 0.65 | preictal-like | interictal | 13.0 | 20.9 | transient | complexity,spiky/transient | FT10-T8_kurtosis +22.6*; FT10-T8_hjorth_complexity -4.9*; FT10-T8_theta_beta_ratio -4.0 |
| 3/3 | chb10_17 | 61.0 | 4.00 | 0.81 | preictal-like | interictal | 6.9 | 2.9 | file-level state | spiky/transient | F3-C3_kurtosis +4.1*; FZ-CZ_kurtosis +3.3; CZ-PZ_gamma_beta_ratio -2.5 |
| 3/3 | chb10_17 | 61.1 | 4.40 | 0.86 | preictal-like | interictal | 6.9 | 3.0 | file-level state | spiky/transient | F3-C3_kurtosis +4.1*; F4-C4_kurtosis +2.4; CZ-PZ_kurtosis +2.3 |
| 3/3 | chb10_18 | 7.0 | 3.60 | 0.76 | preictal-like | file start | 5.8 | 4.0 | no input beyond normal variation | - | C3-P3_kurtosis +2.9; F4-C4_gamma_beta_ratio -2.4; C3-P3_theta_alpha_ratio +2.4 |
| 3/3 | chb10_18 | 7.1 | 4.27 | 0.71 | preictal-like | file start | 5.8 | 4.0 | no input beyond normal variation | - | C3-P3_theta_alpha_ratio +2.4; FZ-CZ_kurtosis +2.2; F4-C4_hjorth_complexity -2.0 |
| 3/3 | chb10_19 | 24.6 | 4.93 | 0.76 | preictal-like | interictal | 3.5 | 6.3 | no input beyond normal variation | - | F4-C4_theta_beta_ratio +2.7; F4-C4_hjorth_activity +2.3; C3-P3_theta_beta_ratio +2.2 |
| 3/3 | chb10_19 | 61.2 | 2.93 | 0.84 | preictal-like | interictal | 2.9 | 7.0 | transient | - | CZ-PZ_kurtosis +3.8; F4-C4_hjorth_complexity -2.8; F3-C3_theta_alpha_ratio -2.7 |
| 3/3 | chb10_19 | 89.5 | 8.27 | 0.88 | preictal-like | interictal | 2.4 | 7.4 | no input beyond normal variation | - | FZ-CZ_kurtosis +3.7; FZ-CZ_beta_alpha_ratio +2.8; FT10-T8_theta_alpha_ratio -2.7 |
| 3/3 | chb10_19 | 91.1 | 5.73 | 0.87 | preictal-like | interictal | 2.4 | 7.5 | transient | spiky/transient | T7-P7_kurtosis +8.0*; FP1-F3_kurtosis +2.9; CZ-PZ_kurtosis +2.2 |
| 3/3 | chb10_19 | 101.1 | 0.13 | 0.56 | preictal-like | interictal | 2.2 | 7.6 | transient | spiky/transient | FT10-T8_kurtosis +6.1*; T7-P7_kurtosis +3.7; FT10-T8_theta_alpha_ratio -3.0 |
| 3/3 | chb10_19 | 113.1 | 3.47 | 0.81 | preictal-like | interictal | 2.0 | 7.8 | no input beyond normal variation | - | FT10-T8_kurtosis +3.1; F4-C4_kurtosis +2.7; F4-C4_theta_alpha_ratio -2.3 |
| 3/3 | chb10_21 | 100.2 | 0.67 | 0.70 | preictal-like | interictal | 11.1 | 11.7 | transient | fast/EMG-like,spiky/transient | C3-P3_kurtosis +7.1*; FT10-T8_kurtosis +5.7*; C3-P3_hjorth_mobility +5.7* |
| 3/3 | chb10_31 | 11.2 | 11.07 | 0.92 | preictal-like | pre-onset 20-60 min | 0.9 | 6.2 | no input beyond normal variation | - | C3-P3_kurtosis +3.1; FT10-T8_kurtosis +2.4; T7-P7_hjorth_complexity +2.3 |
| 2/3 | chb10_02 | 53.1 | 2.80 | 0.69 | preictal-like | interictal | 20.9 | 20.8 | transient | fast/EMG-like,spiky/transient | F4-C4_hjorth_mobility +6.8*; F4-C4_zero_crossing_rate +5.9*; T7-P7_kurtosis +4.3* |
| 2/3 | chb10_06 | 4.4 | 0.67 | 0.60 | ictal-like | file start | 13.7 | 4.0 | transient | spiky/transient | T7-P7_kurtosis +7.7*; FP1-F3_zero_crossing_rate +3.1; FT10-T8_kurtosis +3.1 |
| 2/3 | chb10_06 | 6.0 | 0.13 | 0.52 | ictal-like | file start | 13.7 | 4.0 | transient | spiky/transient | T7-P7_kurtosis +5.6*; C3-P3_kurtosis +2.9; T7-P7_hjorth_activity +2.3 |
| 2/3 | chb10_06 | 115.2 | 2.80 | 0.70 | preictal-like | interictal | 11.8 | 5.8 | no input beyond normal variation | - | FP1-F3_theta_alpha_ratio +2.8; C3-P3_gamma_beta_ratio -2.6; F3-C3_higuchi_fd -2.6 |
| 2/3 | chb10_08 | 60.2 | 0.27 | 0.51 | preictal-like | interictal | 8.8 | 8.9 | transient | - | FZ-CZ_gamma_beta_ratio -3.2; FT10-T8_kurtosis +3.1; FZ-CZ_zero_crossing_rate +2.6 |
| 2/3 | chb10_08 | 111.5 | 0.40 | 0.58 | preictal-like | interictal | 7.9 | 9.8 | no input beyond normal variation | - | CZ-PZ_hjorth_mobility +2.6; FZ-CZ_hjorth_mobility +2.4; T7-P7_hjorth_activity +2.3 |
| 2/3 | chb10_13 | 108.6 | 4.53 | 0.77 | preictal-like | interictal | 14.1 | 19.7 | transient | spiky/transient | FT10-T8_kurtosis +6.6*; FT10-T8_hjorth_activity +2.9; CZ-PZ_kurtosis +2.9 |
| 2/3 | chb10_13 | 115.0 | 0.27 | 0.51 | preictal-like | interictal | 14.0 | 19.8 | no input beyond normal variation | - | FZ-CZ_gamma_beta_ratio +2.7; CZ-PZ_kurtosis +2.2; FP1-F3_kurtosis +2.2 |
| 2/3 | chb10_14 | 4.2 | 0.40 | 0.56 | preictal-like | file start | 13.9 | 20.0 | file-level state | fast/EMG-like | T7-P7_theta_beta_ratio -4.5*; T7-P7_beta_alpha_ratio +4.2*; T7-P7_zero_crossing_rate +3.7 |
| 2/3 | chb10_14 | 5.2 | 2.00 | 0.72 | preictal-like | file start | 13.8 | 20.0 | transient | spiky/transient | T7-P7_kurtosis +5.2*; T7-P7_theta_beta_ratio -4.1*; T7-P7_beta_alpha_ratio +3.9 |
| 2/3 | chb10_14 | 54.3 | 0.40 | 0.59 | preictal-like | interictal | 13.0 | 20.8 | transient | spiky/transient | FT10-T8_kurtosis +9.0*; T7-P7_theta_beta_ratio -3.6; FT10-T8_theta_alpha_ratio -3.5 |
| 2/3 | chb10_17 | 85.9 | 0.40 | 0.53 | preictal-like | interictal | 6.5 | 3.4 | no input beyond normal variation | - | C3-P3_higuchi_fd -2.5; CZ-PZ_kurtosis +2.4; C3-P3_kurtosis +2.2 |
| 2/3 | chb10_17 | 90.8 | 0.27 | 0.61 | preictal-like | interictal | 6.4 | 3.4 | no input beyond normal variation | - | CZ-PZ_beta_alpha_ratio +2.7; F3-C3_gamma_beta_ratio -2.4; FT10-T8_kurtosis +2.2 |
| 2/3 | chb10_18 | 73.8 | 1.20 | 0.86 | preictal-like | interictal | 4.7 | 5.2 | transient | - | FT10-T8_kurtosis +3.0; FP1-F3_gamma_beta_ratio -3.0; CZ-PZ_beta_alpha_ratio +2.9 |
| 2/3 | chb10_20 | 24.3 | 0.13 | 0.52 | preictal-like | interictal | 1.5 | 8.3 | transient | fast/EMG-like,spiky/transient | CZ-PZ_kurtosis +15.7*; FZ-CZ_kurtosis +6.0*; FT10-T8_kurtosis +4.9* |
| 2/3 | chb10_20 | 25.6 | 0.40 | 0.53 | preictal-like | interictal | 1.5 | 8.4 | transient | spiky/transient | F3-C3_kurtosis +6.7*; FP1-F3_hjorth_mobility +3.8; CZ-PZ_hjorth_activity +3.8 |
| 2/3 | chb10_20 | 48.0 | 0.40 | 0.56 | preictal-like | interictal | 1.1 | 8.7 | transient | spiky/transient | FT10-T8_kurtosis +5.2*; CZ-PZ_theta_beta_ratio -2.3; CZ-PZ_gamma_beta_ratio -2.1 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
