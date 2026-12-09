# Threshold analysis — chb10

Run: `results/loso_chb10` · folds 7 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.33 ± 0.08 | 2.3/7 | 4.7 | 0.31 ± 0.01 | 41 | 15.5 | 7.0 | 0.10 | 3,088 | 215 | 44,967 | 15,390 | 0.93 | 0.255 |
| 0.2 | 0.81 ± 0.08 | 5.7/7 | 1.0 | 1.19 ± 0.07 | 160 | 14.9 | 7.0 | 0.33 | 1,876 | 1,427 | 12,786 | 47,571 | 0.57 | 0.788 |
| 0.3 | 0.76 ± 0.08 | 5.3/7 | 1.0 | 1.09 ± 0.08 | 146 | 15.5 | 7.0 | 0.30 | 1,582 | 1,721 | 9,213 | 51,144 | 0.48 | 0.847 |
| 0.4 | 0.76 ± 0.08 | 5.3/7 | 0.7 | 1.00 ± 0.07 | 134 | 14.6 | 7.0 | 0.28 | 1,384 | 1,919 | 6,692 | 53,665 | 0.42 | 0.889 |
| **0.5** | **0.81 ± 0.08** | 5.7/7 | 0.0 | **0.89 ± 0.03** | 119 | 14.4 | 7.0 | 0.26 | 1,162 | 2,141 | 4,687 | 55,670 | 0.35 | 0.922 |
| 0.6 | 0.76 ± 0.08 | 5.3/7 | 0.0 | 0.82 ± 0.08 | 110 | 13.8 | 7.0 | 0.24 | 962 | 2,341 | 3,004 | 57,353 | 0.29 | 0.950 |
| 0.7 | 0.62 ± 0.08 | 4.3/7 | 0.0 | 0.57 ± 0.08 | 77 | 12.5 | 7.0 | 0.17 | 700 | 2,603 | 1,747 | 58,610 | 0.21 | 0.971 |
| 0.8 | 0.48 ± 0.08 | 3.3/7 | 0.0 | 0.29 ± 0.08 | 39 | 9.1 | 7.0 | 0.09 | 383 | 2,920 | 663 | 59,694 | 0.12 | 0.989 |
| 0.9 | 0.10 ± 0.08 | 0.7/7 | 0.0 | 0.10 ± 0.05 | 13 | 7.2 | 6.0 | 0.03 | 82 | 3,221 | 118 | 60,239 | 0.02 | 0.998 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb10_12 @ 6313 s | 0/3 | 2/3 (15′) | 1/3 (19′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb10_20 @ 6888 s | 0/3 | 3/3 (13′) | 3/3 (17′) | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 2/3 (18′) | 1/3 (3′) | 0/3 |
| chb10_27 @ 2382 s | 3/3 (15′) | 3/3 (14′) | 3/3 (13′) | 3/3 (11′) | 3/3 (10′) | 3/3 (8′) | 3/3 (6′) | 3/3 (3′) | 0/3 |
| chb10_30 @ 3021 s | 3/3 (15′) | 3/3 (15′) | 3/3 (15′) | 3/3 (14′) | 2/3 (14′) | 1/3 (13′) | 0/3 | 0/3 | 0/3 |
| chb10_31 @ 3801 s | 0/3 | 3/3 (14′) | 3/3 (14′) | 3/3 (14′) | 3/3 (13′) | 3/3 (13′) | 3/3 (13′) | 3/3 (12′) | 1/3 (2′) |
| chb10_38 @ 4618 s | 0/3 | 0/3 | 0/3 | 1/3 (20′) | 3/3 (18′) | 3/3 (18′) | 3/3 (17′) | 3/3 (14′) | 1/3 (13′) |
| chb10_89 @ 1383 s | 1/3 (19′) | 3/3 (19′) | 3/3 (18′) | 3/3 (13′) | 3/3 (12′) | 3/3 (11′) | 2/3 (10′) | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 53,526 (86%) | 4,761 (8%) | 209 (0%) | 3,610 (6%) | 62,106 |
| **Preictal** | 879 (62%) | 521 (37%) | 12 (1%) | 4 (0%) | 1,416 |
| **Ictal** | 141 (44%) | 42 (13%) | 133 (41%) | 5 (2%) | 321 |
| **Postictal** | 695 (48%) | 7 (0%) | 0 (0%) | 744 (51%) | 1,446 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 58,575 (92%) | 4,768 (8%) | 209 (0%) | 63,552 |
| **Preictal** | 883 (62%) | 521 (37%) | 12 (1%) | 1,416 |
| **Ictal** | 146 (45%) | 42 (13%) | 133 (41%) | 321 |

Macro-F1 per seed — 4-class: 42: 0.454, 123: 0.422, 2026: 0.415 · 3-class: 42: 0.518, 123: 0.493, 2026: 0.490

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,031 (87%) | 1,613 (8%) | 59 (0%) | 999 (5%) | 20,702 |
| **Preictal** | 291 (62%) | 179 (38%) | 1 (0%) | 1 (0%) | 472 |
| **Ictal** | 39 (36%) | 18 (17%) | 48 (45%) | 2 (2%) | 107 |
| **Postictal** | 222 (46%) | 5 (1%) | 0 (0%) | 255 (53%) | 482 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 17,666 (85%) | 1,700 (8%) | 75 (0%) | 1,261 (6%) | 20,702 |
| **Preictal** | 286 (61%) | 183 (39%) | 0 (0%) | 3 (1%) | 472 |
| **Ictal** | 53 (50%) | 11 (10%) | 42 (39%) | 1 (1%) | 107 |
| **Postictal** | 230 (48%) | 2 (0%) | 0 (0%) | 250 (52%) | 482 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 17,829 (86%) | 1,448 (7%) | 75 (0%) | 1,350 (7%) | 20,702 |
| **Preictal** | 302 (64%) | 159 (34%) | 11 (2%) | 0 (0%) | 472 |
| **Ictal** | 49 (46%) | 13 (12%) | 43 (40%) | 2 (2%) | 107 |
| **Postictal** | 243 (50%) | 0 (0%) | 0 (0%) | 239 (50%) | 482 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 1,162 | FN 2,141 |
| normal (outside every exclusion zone) | FP 4,687 | TN 55,670 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

119 counted false alarms over 3 seeds (39.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 100 (84%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 6 (5%) |
| short: ≤ 2 decisions (≤ 16 s) | 30 (25%) |
| still ON at the end of the file | 5 (4%) |
| category: interictal (> 60 min from any seizure) | 78 (66%) |
| category: post-seizure 10-60 min after offset | 16 (13%) |
| category: pre-onset 20-60 min (just outside the warning window) | 14 (12%) |
| category: file start (<= 5 min after the first decision) | 11 (9%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 14,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 85 (71%) | 82% | 64% |
| file-level state (the whole file differs from the fold) | 10 (8%) | 0% | 6% |
| no input beyond normal variation | 24 (20%) | 18% | 30% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 28 (24%) | 18% | 14% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 14 (12%) | 9% | 7% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 21 (18%) | 33% | 9% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 79 (66%) | 71% | 54% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 5 (IQR 2–15); warnings that hit median 5 (IQR 2–18).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.81 | 0.89 |
| 2 | 0.76 | 0.84 |
| 3 | 0.76 | 0.81 |
| 4 | 0.67 | 0.74 |
| 5 | 0.67 | 0.63 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 14 | 29.1 | 0.48 |
| 04-08 | 41 | 31.5 | 1.30 |
| 08-12 | 30 | 16.3 | 1.84 |
| 12-16 | 4 | 8.5 | 0.47 |
| 16-20 | 18 | 21.4 | 0.84 |
| 20-24 | 12 | 27.3 | 0.44 |

**Files with most false alarms**: chb10_08 16, chb10_31 11, chb10_19 11, chb10_06 8, chb10_20 8, chb10_07 7, chb10_21 7, chb10_05 6

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T7-FT9_kurtosis | 4.20 | 0.31 | 3.58 | 0.35 | 0.201 |
| FT10-T8_kurtosis | 3.53 | 0.24 | 6.68 | 0.35 | 0.186 |
| T7-P7_kurtosis | 2.71 | 0.25 | 3.07 | 0.29 | 0.150 |
| P8-O2_kurtosis | 2.69 | 0.20 | 1.01 | 0.04 | 0.136 |
| T7-FT9_hjorth_activity | 1.89 | 0.17 | 1.80 | 0.11 | 0.089 |
| FP1-F7_kurtosis | 1.83 | 0.09 | 1.66 | 0.11 | 0.094 |
| FT10-T8_hjorth_activity | 1.44 | 0.08 | 1.68 | 0.09 | 0.048 |
| P8-O2_hjorth_complexity | -1.19 | 0.03 | -1.29 | 0.07 | 0.020 |
| T7-P7_hjorth_activity | 1.13 | 0.02 | 1.51 | 0.00 | 0.011 |
| F8-T8_kurtosis | 1.10 | 0.03 | 1.07 | 0.05 | 0.085 |
| FP1-F7_hjorth_activity | 1.06 | 0.00 | 1.74 | 0.00 | 0.003 |
| T8-P8-0_kurtosis | 1.04 | 0.04 | 1.05 | 0.02 | 0.093 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 84% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 08-12 h: 1.84/h, lowest 20-24 h: 0.44/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.76 @ 0.81 FA/h vs 0.81 @ 0.89 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb10_01 | 9.5 | 1.87 | 0.69 | preictal-like | interictal | 23.6 | 18.0 | file-level state | spiky/transient | FT10-T8_kurtosis +5.0*; T7-FT9_kurtosis +4.9*; F8-T8_theta_alpha_ratio -3.3 |
| 3/3 | chb10_01 | 26.2 | 0.13 | 0.57 | preictal-like | interictal | 23.4 | 18.3 | transient | spiky/transient | FT10-T8_kurtosis +10.2*; P8-O2_kurtosis +5.8*; T7-FT9_kurtosis +4.0* |
| 3/3 | chb10_02 | 51.5 | 0.80 | 0.60 | preictal-like | interictal | 20.9 | 20.8 | transient | fast/EMG-like,spiky/transient | FT10-T8_kurtosis +14.6*; F4-C4_hjorth_mobility +5.5*; T7-P7_kurtosis +5.4* |
| 3/3 | chb10_05 | 79.1 | 1.87 | 1.00 | preictal-like | interictal | 14.4 | 3.2 | transient | amplitude,spiky/transient | T7-P7_kurtosis +8.0*; T7-FT9_hjorth_activity +7.1*; T7-FT9_kurtosis +5.5* |
| 3/3 | chb10_05 | 90.3 | 0.13 | 0.67 | preictal-like | interictal | 14.3 | 3.4 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +20.4*; T7-FT9_hjorth_activity +6.1*; T8-P8-0_theta_alpha_ratio -3.6 |
| 3/3 | chb10_05 | 113.8 | 0.67 | 0.71 | preictal-like | interictal | 13.9 | 3.8 | transient | amplitude,spiky/transient | T7-FT9_hjorth_activity +6.0*; T7-FT9_kurtosis +5.3*; T7-P7_hjorth_activity +4.4* |
| 3/3 | chb10_06 | 13.1 | 0.93 | 0.73 | preictal-like | interictal | 13.6 | 4.1 | no input beyond normal variation | - | T7-P7_kurtosis +3.2; FP1-F7_theta_alpha_ratio +2.6; F8-T8_theta_alpha_ratio +2.0 |
| 3/3 | chb10_06 | 116.2 | 0.67 | 0.75 | preictal-like | interictal | 11.8 | 5.8 | no input beyond normal variation | - | FP1-F7_kurtosis +3.3; T8-P8-0_kurtosis +2.9; F4-C4_hjorth_activity +2.3 |
| 3/3 | chb10_07 | 92.4 | 2.67 | 0.77 | preictal-like | interictal | 10.2 | 7.5 | transient | fast/EMG-like,spiky/transient | F4-C4_kurtosis +7.3*; F4-C4_zero_crossing_rate +5.9*; F4-C4_hjorth_mobility +5.6* |
| 3/3 | chb10_07 | 93.4 | 1.73 | 0.73 | preictal-like | interictal | 10.2 | 7.5 | transient | fast/EMG-like,spiky/transient | T7-P7_kurtosis +15.7*; P8-O2_kurtosis +8.8*; FT10-T8_kurtosis +6.9* |
| 3/3 | chb10_08 | 16.8 | 0.27 | 0.60 | preictal-like | interictal | 9.5 | 8.2 | transient | spiky/transient | T7-FT9_kurtosis +46.1*; FP1-F7_kurtosis +5.3*; FT10-T8_kurtosis +3.7 |
| 3/3 | chb10_08 | 33.8 | 0.40 | 0.56 | preictal-like | interictal | 9.2 | 8.5 | file-level state | amplitude | FT10-T8_hjorth_activity +4.2*; T7-P7_kurtosis +3.5; T8-P8-0_kurtosis +3.2 |
| 3/3 | chb10_08 | 81.8 | 0.27 | 0.57 | preictal-like | interictal | 8.4 | 9.3 | transient | spiky/transient | FT10-T8_kurtosis +5.1*; FT10-T8_hjorth_activity +3.3; FP1-F7_kurtosis +2.5 |
| 3/3 | chb10_08 | 110.2 | 9.87 | 0.85 | preictal-like | interictal | 7.9 | 9.7 | transient | spiky/transient | F8-T8_kurtosis +4.0*; F4-C4_theta_beta_ratio -2.9; F4-C4_hjorth_mobility +2.8 |
| 3/3 | chb10_13 | 80.2 | 3.47 | 0.72 | preictal-like | interictal | 14.6 | 19.2 | transient | complexity,fast/EMG-like,spiky/transient | P8-O2_kurtosis +6.7*; T7-P7_kurtosis +6.4*; FP1-F7_hjorth_complexity -5.1* |
| 3/3 | chb10_13 | 81.4 | 0.27 | 0.52 | preictal-like | interictal | 14.6 | 19.3 | transient | complexity,fast/EMG-like,spiky/transient | FT10-T8_kurtosis +11.9*; FP1-F7_hjorth_complexity -4.5*; FP1-F7_hjorth_mobility +4.0* |
| 3/3 | chb10_13 | 107.4 | 0.27 | 0.50 | preictal-like | interictal | 14.1 | 19.7 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +9.2*; T7-FT9_hjorth_activity +6.1*; FP1-F7_kurtosis +4.4* |
| 3/3 | chb10_17 | 92.3 | 0.40 | 0.56 | preictal-like | interictal | 6.4 | 3.5 | no input beyond normal variation | - | T8-P8-0_kurtosis +3.7; F4-C4_theta_alpha_ratio +2.5; F8-T8_theta_alpha_ratio +2.2 |
| 3/3 | chb10_17 | 93.6 | 1.20 | 0.61 | preictal-like | interictal | 6.4 | 3.5 | transient | - | FT10-T8_kurtosis +3.4; FP1-F7_beta_alpha_ratio -2.6; F8-T8_kurtosis +2.4 |
| 3/3 | chb10_18 | 7.2 | 5.20 | 0.70 | preictal-like | file start | 5.8 | 4.0 | transient | - | F8-T8_theta_alpha_ratio +2.8; P8-O2_kurtosis +2.5; T7-FT9_kurtosis +2.4 |
| 3/3 | chb10_19 | 23.8 | 14.80 | 0.84 | preictal-like | interictal | 3.5 | 6.3 | no input beyond normal variation | - | FT10-T8_kurtosis +2.8; P8-O2_kurtosis +2.1; F4-C4_hjorth_complexity -2.0 |
| 3/3 | chb10_19 | 60.6 | 1.60 | 0.74 | preictal-like | interictal | 2.9 | 6.9 | transient | spiky/transient | P8-O2_kurtosis +5.1*; F4-C4_hjorth_complexity -2.8; F4-C4_hjorth_activity +2.1 |
| 3/3 | chb10_19 | 61.1 | 2.13 | 0.76 | preictal-like | interictal | 2.9 | 7.0 | transient | spiky/transient | P8-O2_kurtosis +5.1*; F4-C4_hjorth_complexity -2.8; FP1-F7_kurtosis +2.4 |
| 3/3 | chb10_19 | 89.8 | 2.93 | 0.76 | preictal-like | interictal | 2.4 | 7.4 | no input beyond normal variation | - | FT10-T8_theta_alpha_ratio -2.7; FT10-T8_kurtosis +2.4; F4-C4_gamma_beta_ratio +2.4 |
| 3/3 | chb10_20 | 50.2 | 0.40 | 0.55 | ictal-like | interictal | 1.1 | 8.8 | transient | amplitude,fast/EMG-like,spiky/transient | T7-P7_kurtosis +23.3*; T7-FT9_kurtosis +11.5*; FT10-T8_kurtosis +9.9* |
| 3/3 | chb10_20 | 80.7 | 1.87 | 0.97 | preictal-like | pre-onset 20-60 min | 0.6 | 9.3 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +19.1*; T7-FT9_hjorth_activity +7.0*; T7-P7_kurtosis +5.2* |
| 3/3 | chb10_21 | 23.4 | 0.40 | 0.60 | preictal-like | post-seizure 10-60 min after offset | 12.3 | 10.4 | transient | spiky/transient | T7-P7_kurtosis +9.2*; FP1-F7_kurtosis +4.7*; FP1-F7_hjorth_complexity -2.5 |
| 3/3 | chb10_21 | 25.4 | 0.13 | 0.55 | ictal-like | post-seizure 10-60 min after offset | 12.3 | 10.4 | transient | spiky/transient | T7-P7_kurtosis +7.3*; F8-T8_kurtosis +2.7; T7-FT9_kurtosis +2.6 |
| 3/3 | chb10_21 | 71.9 | 2.13 | 0.79 | preictal-like | interictal | 11.5 | 11.2 | transient | spiky/transient | T7-P7_kurtosis +4.1*; F4-C4_zero_crossing_rate +3.8; FP1-F7_hjorth_complexity -3.4 |
| 3/3 | chb10_27 | 72.6 | 2.80 | 0.89 | preictal-like | post-seizure 10-60 min after offset | 5.7 | 23.2 | no input beyond normal variation | - | F4-C4_hjorth_complexity -3.1; T8-P8-0_kurtosis +3.0; P8-O2_gamma_beta_ratio -2.7 |
| 3/3 | chb10_27 | 73.6 | 0.53 | 0.65 | preictal-like | post-seizure 10-60 min after offset | 5.6 | 23.3 | no input beyond normal variation | - | F4-C4_kurtosis +3.2; F4-C4_hjorth_complexity -2.5; F4-C4_beta_alpha_ratio -2.5 |
| 3/3 | chb10_31 | 11.0 | 0.40 | 0.56 | preictal-like | pre-onset 20-60 min | 0.9 | 6.2 | transient | spiky/transient | P8-O2_kurtosis +4.3*; P8-O2_gamma_beta_ratio -3.2; F4-C4_hjorth_mobility -2.9 |
| 3/3 | chb10_31 | 12.0 | 12.00 | 0.95 | preictal-like | pre-onset 20-60 min | 0.9 | 6.3 | file-level state | complexity | P8-O2_higuchi_fd -4.1*; P8-O2_gamma_beta_ratio -3.6; F8-T8_theta_alpha_ratio +3.2 |
| 3/3 | chb10_38 | 49.1 | 2.67 | 0.70 | preictal-like | pre-onset 20-60 min | 0.5 | 15.4 | transient | spiky/transient | FT10-T8_kurtosis +50.1*; T7-FT9_kurtosis +19.2*; T7-FT9_theta_alpha_ratio -3.9 |
| 3/3 | chb10_89 | 110.3 | 3.07 | 0.81 | preictal-like | interictal | n/a | 18.2 | transient | - | T8-P8-0_gamma_beta_ratio +4.0; F8-T8_beta_alpha_ratio +3.1; FT10-T8_gamma_beta_ratio +2.9 |
| 3/3 | chb10_89 | 112.2 | 0.27 | 0.62 | preictal-like | interictal | n/a | 18.2 | transient | - | T8-P8-0_gamma_beta_ratio +3.8; F8-T8_gamma_beta_ratio +3.4; FT10-T8_hjorth_mobility +3.3 |
| 2/3 | chb10_03 | 88.0 | 0.80 | 0.62 | preictal-like | interictal | 18.3 | 23.4 | transient | spiky/transient | T7-FT9_kurtosis +4.1*; T7-P7_higuchi_fd -3.8; T7-FT9_higuchi_fd -3.7 |
| 2/3 | chb10_06 | 4.2 | 0.93 | 0.85 | ictal-like | file start | 13.7 | 4.0 | transient | spiky/transient | T7-P7_kurtosis +4.3*; P8-O2_kurtosis +3.5; FT10-T8_kurtosis +3.1 |
| 2/3 | chb10_06 | 30.7 | 1.87 | 0.84 | preictal-like | interictal | 13.2 | 4.4 | no input beyond normal variation | - | F8-T8_kurtosis +2.1; F8-T8_theta_alpha_ratio +2.1; T7-FT9_beta_alpha_ratio +1.9 |
| 2/3 | chb10_06 | 31.6 | 0.27 | 0.53 | preictal-like | interictal | 13.2 | 4.4 | transient | spiky/transient | T7-P7_kurtosis +5.6*; FP1-F7_hjorth_mobility +1.9; FP1-F7_beta_alpha_ratio +1.8 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
