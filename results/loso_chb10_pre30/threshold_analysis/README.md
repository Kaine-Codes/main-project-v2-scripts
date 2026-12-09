# Threshold analysis — chb10

Run: `results/loso_chb10_pre30` · folds 7 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 30 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.43 ± 0.14 | 3.0/7 | 4.0 | 0.31 ± 0.01 | 41 | 16.4 | 7.0 | 0.15 | 3,924 | 729 | 42,764 | 16,018 | 0.84 | 0.272 |
| 0.2 | 0.95 ± 0.08 | 6.7/7 | 0.3 | 1.30 ± 0.22 | 170 | 18.5 | 7.0 | 0.48 | 2,257 | 2,396 | 13,212 | 45,570 | 0.49 | 0.775 |
| 0.3 | 0.86 ± 0.14 | 6.0/7 | 0.0 | 1.02 ± 0.08 | 133 | 19.9 | 7.0 | 0.40 | 1,879 | 2,774 | 9,517 | 49,265 | 0.40 | 0.838 |
| 0.4 | 0.76 ± 0.08 | 5.3/7 | 0.0 | 0.96 ± 0.08 | 126 | 18.9 | 7.0 | 0.38 | 1,623 | 3,030 | 7,115 | 51,667 | 0.35 | 0.879 |
| **0.5** | **0.71 ± 0.00** | 5.0/7 | 0.0 | **0.84 ± 0.09** | 110 | 18.0 | 7.0 | 0.34 | 1,396 | 3,257 | 5,084 | 53,698 | 0.30 | 0.914 |
| 0.6 | 0.67 ± 0.08 | 4.7/7 | 0.0 | 0.75 ± 0.09 | 98 | 16.9 | 7.0 | 0.31 | 1,141 | 3,512 | 3,455 | 55,327 | 0.25 | 0.941 |
| 0.7 | 0.62 ± 0.08 | 4.3/7 | 0.0 | 0.58 ± 0.05 | 76 | 14.7 | 6.3 | 0.25 | 817 | 3,836 | 2,125 | 56,657 | 0.18 | 0.964 |
| 0.8 | 0.43 ± 0.00 | 3.0/7 | 0.0 | 0.34 ± 0.16 | 45 | 14.3 | 6.0 | 0.16 | 503 | 4,150 | 940 | 57,842 | 0.11 | 0.984 |
| 0.9 | 0.14 ± 0.14 | 1.0/7 | 0.0 | 0.06 ± 0.06 | 8 | 10.0 | 6.0 | 0.03 | 158 | 4,495 | 165 | 58,617 | 0.03 | 0.997 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb10_12 @ 6313 s | 1/3 (21′) | 3/3 (18′) | 2/3 (13′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb10_20 @ 6888 s | 0/3 | 3/3 (26′) | 3/3 (23′) | 3/3 (22′) | 2/3 (20′) | 2/3 (19′) | 2/3 (17′) | 0/3 | 0/3 |
| chb10_27 @ 2382 s | 3/3 (16′) | 3/3 (15′) | 3/3 (13′) | 3/3 (11′) | 3/3 (11′) | 3/3 (7′) | 3/3 (5′) | 2/3 (6′) | 1/3 (3′) |
| chb10_30 @ 3021 s | 3/3 (15′) | 3/3 (14′) | 1/3 (15′) | 1/3 (15′) | 1/3 (14′) | 1/3 (13′) | 0/3 | 0/3 | 0/3 |
| chb10_31 @ 3801 s | 0/3 | 3/3 (14′) | 3/3 (24′) | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (13′) | 3/3 (12′) | 1/3 (12′) |
| chb10_38 @ 4618 s | 0/3 | 2/3 (29′) | 3/3 (29′) | 3/3 (29′) | 3/3 (29′) | 3/3 (28′) | 3/3 (26′) | 3/3 (23′) | 1/3 (13′) |
| chb10_89 @ 1383 s | 2/3 (19′) | 3/3 (18′) | 3/3 (16′) | 3/3 (15′) | 3/3 (14′) | 2/3 (13′) | 2/3 (12′) | 1/3 (9′) | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 53,758 (88%) | 4,987 (8%) | 148 (0%) | 2,355 (4%) | 61,248 |
| **Preictal** | 1,388 (61%) | 880 (39%) | 2 (0%) | 4 (0%) | 2,274 |
| **Ictal** | 146 (45%) | 43 (13%) | 125 (39%) | 7 (2%) | 321 |
| **Postictal** | 734 (51%) | 16 (1%) | 2 (0%) | 694 (48%) | 1,446 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 57,541 (92%) | 5,003 (8%) | 150 (0%) | 62,694 |
| **Preictal** | 1,392 (61%) | 880 (39%) | 2 (0%) | 2,274 |
| **Ictal** | 153 (48%) | 43 (13%) | 125 (39%) | 321 |

Macro-F1 per seed — 4-class: 42: 0.481, 123: 0.450, 2026: 0.465 · 3-class: 42: 0.535, 123: 0.520, 2026: 0.524

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 17,728 (87%) | 1,943 (10%) | 47 (0%) | 698 (3%) | 20,416 |
| **Preictal** | 437 (58%) | 319 (42%) | 1 (0%) | 1 (0%) | 758 |
| **Ictal** | 42 (39%) | 17 (16%) | 46 (43%) | 2 (2%) | 107 |
| **Postictal** | 231 (48%) | 3 (1%) | 1 (0%) | 247 (51%) | 482 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,003 (88%) | 1,383 (7%) | 61 (0%) | 969 (5%) | 20,416 |
| **Preictal** | 471 (62%) | 284 (37%) | 0 (0%) | 3 (0%) | 758 |
| **Ictal** | 52 (49%) | 13 (12%) | 39 (36%) | 3 (3%) | 107 |
| **Postictal** | 250 (52%) | 2 (0%) | 0 (0%) | 230 (48%) | 482 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,027 (88%) | 1,661 (8%) | 40 (0%) | 688 (3%) | 20,416 |
| **Preictal** | 480 (63%) | 277 (37%) | 1 (0%) | 0 (0%) | 758 |
| **Ictal** | 52 (49%) | 13 (12%) | 40 (37%) | 2 (2%) | 107 |
| **Postictal** | 253 (52%) | 11 (2%) | 1 (0%) | 217 (45%) | 482 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 1,396 | FN 3,257 |
| normal (outside every exclusion zone) | FP 5,084 | TN 53,698 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

110 counted false alarms over 3 seeds (36.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 83 (75%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 3 (3%) |
| short: ≤ 2 decisions (≤ 16 s) | 24 (22%) |
| still ON at the end of the file | 1 (1%) |
| category: interictal (> 60 min from any seizure) | 73 (66%) |
| category: post-seizure 10-60 min after offset | 17 (15%) |
| category: pre-onset 20-60 min (just outside the warning window) | 10 (9%) |
| category: file start (<= 5 min after the first decision) | 9 (8%) |
| category: file end (last 2 min) | 1 (1%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 14,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 80 (73%) | 80% | 65% |
| file-level state (the whole file differs from the fold) | 5 (5%) | 7% | 6% |
| no input beyond normal variation | 25 (23%) | 13% | 29% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 28 (25%) | 13% | 14% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 6 (5%) | 9% | 7% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 14 (13%) | 31% | 9% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 75 (68%) | 78% | 55% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 6 (IQR 3–20); warnings that hit median 8 (IQR 3–25).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.71 | 0.84 |
| 2 | 0.71 | 0.81 |
| 3 | 0.71 | 0.77 |
| 4 | 0.67 | 0.71 |
| 5 | 0.67 | 0.68 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 14 | 29.1 | 0.48 |
| 04-08 | 38 | 30.5 | 1.25 |
| 08-12 | 27 | 15.8 | 1.71 |
| 12-16 | 2 | 8.0 | 0.25 |
| 16-20 | 15 | 20.4 | 0.73 |
| 20-24 | 14 | 26.8 | 0.52 |

**Files with most false alarms**: chb10_08 12, chb10_31 11, chb10_19 10, chb10_05 9, chb10_21 8, chb10_06 7, chb10_20 7, chb10_07 7

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T7-FT9_kurtosis | 4.36 | 0.28 | 5.80 | 0.37 | 0.206 |
| T7-P7_kurtosis | 3.65 | 0.36 | 2.77 | 0.28 | 0.149 |
| FT10-T8_kurtosis | 3.30 | 0.30 | 8.88 | 0.48 | 0.193 |
| P8-O2_kurtosis | 2.38 | 0.25 | 1.44 | 0.07 | 0.133 |
| T7-FT9_hjorth_activity | 2.09 | 0.18 | 1.69 | 0.11 | 0.089 |
| T8-P8-0_kurtosis | 1.59 | 0.11 | 1.56 | 0.06 | 0.093 |
| FT10-T8_hjorth_activity | 1.55 | 0.10 | 1.51 | 0.04 | 0.046 |
| FP1-F7_kurtosis | 1.36 | 0.09 | 1.72 | 0.13 | 0.095 |
| P8-O2_hjorth_complexity | -1.27 | 0.04 | -1.64 | 0.06 | 0.020 |
| T7-P7_hjorth_activity | 1.25 | 0.02 | 1.38 | 0.00 | 0.011 |
| P8-O2_hjorth_activity | 1.20 | 0.06 | 0.99 | 0.00 | 0.029 |
| F8-T8_hjorth_activity | 1.18 | 0.00 | 0.87 | 0.00 | 0.006 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 75% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- 15% fall 10–60 min after a seizure: postictal changes may outlast the 10-min postictal label/exclusion.
- False-alarm rate depends on time of day (highest 08-12 h: 1.71/h, lowest 12-16 h: 0.25/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.71 @ 0.77 FA/h vs 0.71 @ 0.84 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb10_02 | 51.9 | 6.13 | 0.84 | preictal-like | interictal | 20.9 | 20.8 | transient | fast/EMG-like,spiky/transient | FT10-T8_kurtosis +5.8*; F4-C4_hjorth_mobility +5.5*; T7-P7_kurtosis +5.4* |
| 3/3 | chb10_02 | 53.2 | 3.73 | 0.76 | preictal-like | interictal | 20.9 | 20.8 | transient | fast/EMG-like,spiky/transient | FT10-T8_kurtosis +8.9*; F4-C4_hjorth_mobility +6.8*; F4-C4_zero_crossing_rate +5.3* |
| 3/3 | chb10_05 | 79.2 | 0.93 | 0.87 | preictal-like | interictal | 14.4 | 3.2 | transient | amplitude,spiky/transient | T7-P7_kurtosis +8.1*; T7-FT9_hjorth_activity +6.9*; T7-FT9_kurtosis +5.4* |
| 3/3 | chb10_05 | 95.5 | 0.13 | 0.56 | preictal-like | interictal | 14.2 | 3.5 | transient | amplitude,fast/EMG-like,spiky/transient | FT10-T8_kurtosis +22.0*; T7-FT9_kurtosis +12.5*; T7-FT9_hjorth_activity +6.9* |
| 3/3 | chb10_05 | 97.2 | 0.67 | 0.84 | preictal-like | interictal | 14.2 | 3.5 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +9.9*; T7-FT9_kurtosis +7.2*; T7-FT9_hjorth_activity +6.7* |
| 3/3 | chb10_05 | 114.0 | 0.27 | 0.57 | preictal-like | interictal | 13.9 | 3.8 | file-level state | amplitude | T7-P7_hjorth_activity +4.3*; P8-O2_hjorth_complexity -3.7; FT10-T8_hjorth_complexity -3.3 |
| 3/3 | chb10_06 | 116.2 | 0.13 | 0.52 | preictal-like | interictal | 11.8 | 5.8 | no input beyond normal variation | - | FP1-F7_kurtosis +3.4; T8-P8-0_kurtosis +2.9; F4-C4_hjorth_activity +2.3 |
| 3/3 | chb10_08 | 67.2 | 2.53 | 0.82 | preictal-like | interictal | 8.6 | 9.0 | transient | fast/EMG-like | F4-C4_zero_crossing_rate +4.1*; F4-C4_hjorth_complexity +2.1; F8-T8_hjorth_activity +2.0 |
| 3/3 | chb10_08 | 92.7 | 0.27 | 0.51 | preictal-like | interictal | 8.2 | 9.4 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +4.9*; FT10-T8_hjorth_activity +4.1*; F8-T8_kurtosis +3.9 |
| 3/3 | chb10_08 | 109.6 | 0.13 | 0.51 | preictal-like | interictal | 7.9 | 9.7 | transient | spiky/transient | T7-P7_kurtosis +4.0*; FT10-T8_kurtosis +3.7; F4-C4_hjorth_mobility +3.5 |
| 3/3 | chb10_13 | 83.6 | 0.27 | 0.51 | preictal-like | interictal | 14.5 | 19.3 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +8.6*; T7-FT9_hjorth_activity +5.1*; F4-C4_kurtosis +3.9 |
| 3/3 | chb10_13 | 105.0 | 0.27 | 0.56 | preictal-like | interictal | 14.2 | 19.7 | transient | spiky/transient | T7-P7_kurtosis +9.7*; P8-O2_kurtosis +8.8*; T8-P8-0_kurtosis +4.5* |
| 3/3 | chb10_13 | 106.7 | 0.93 | 0.59 | preictal-like | interictal | 14.2 | 19.7 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +13.0*; T7-FT9_hjorth_activity +5.2*; P8-O2_kurtosis +4.9* |
| 3/3 | chb10_14 | 10.0 | 0.40 | 0.53 | preictal-like | interictal | 13.8 | 20.1 | file-level state | complexity,fast/EMG-like | P8-O2_theta_beta_ratio -6.8*; P8-O2_beta_alpha_ratio +5.7*; P8-O2_hjorth_complexity -5.4* |
| 3/3 | chb10_18 | 7.9 | 4.53 | 0.69 | preictal-like | file start | 5.8 | 4.1 | transient | spiky/transient | P8-O2_kurtosis +5.2*; T7-P7_kurtosis +4.2*; FT10-T8_kurtosis +4.0* |
| 3/3 | chb10_19 | 24.3 | 10.13 | 0.83 | preictal-like | interictal | 3.5 | 6.3 | no input beyond normal variation | - | F8-T8_theta_alpha_ratio +2.5; T7-FT9_theta_alpha_ratio +2.2; F4-C4_hjorth_complexity -1.9 |
| 3/3 | chb10_19 | 61.6 | 2.53 | 0.74 | preictal-like | interictal | 2.9 | 7.0 | transient | spiky/transient | T7-P7_kurtosis +4.1*; P8-O2_hjorth_activity +2.9; F4-C4_hjorth_complexity -2.8 |
| 3/3 | chb10_19 | 89.8 | 2.67 | 0.81 | preictal-like | interictal | 2.4 | 7.4 | no input beyond normal variation | - | FT10-T8_theta_alpha_ratio -2.7; FT10-T8_kurtosis +2.5; F4-C4_gamma_beta_ratio +2.4 |
| 3/3 | chb10_20 | 80.7 | 0.80 | 0.85 | preictal-like | pre-onset 20-60 min | 0.6 | 9.3 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +19.2*; T7-FT9_hjorth_activity +6.8*; T7-P7_kurtosis +5.3* |
| 3/3 | chb10_20 | 81.4 | 0.40 | 0.54 | preictal-like | pre-onset 20-60 min | 0.6 | 9.3 | transient | amplitude,spiky/transient | T7-P7_kurtosis +38.8*; T8-P8-0_kurtosis +8.3*; FP1-F7_kurtosis +8.2* |
| 3/3 | chb10_21 | 23.4 | 0.40 | 0.64 | preictal-like | post-seizure 10-60 min after offset | 12.3 | 10.4 | transient | spiky/transient | T7-P7_kurtosis +9.3*; FP1-F7_kurtosis +4.7*; FP1-F7_hjorth_complexity -2.4 |
| 3/3 | chb10_21 | 72.0 | 0.80 | 0.58 | preictal-like | interictal | 11.5 | 11.2 | transient | spiky/transient | T7-P7_kurtosis +4.1*; F4-C4_zero_crossing_rate +3.8; FT10-T8_kurtosis +3.5 |
| 3/3 | chb10_21 | 73.4 | 0.40 | 0.56 | preictal-like | interictal | 11.5 | 11.2 | transient | amplitude,spiky/transient | T7-P7_kurtosis +13.1*; T7-FT9_kurtosis +5.0*; T7-FT9_hjorth_activity +4.6* |
| 3/3 | chb10_27 | 72.6 | 3.73 | 0.88 | preictal-like | post-seizure 10-60 min after offset | 5.7 | 23.2 | no input beyond normal variation | - | F4-C4_hjorth_complexity -3.1; T8-P8-0_kurtosis +3.1; P8-O2_gamma_beta_ratio -2.6 |
| 3/3 | chb10_31 | 10.6 | 11.47 | 0.87 | preictal-like | pre-onset 20-60 min | 0.9 | 6.2 | transient | spiky/transient | P8-O2_kurtosis +4.3*; P8-O2_higuchi_fd -3.7; P8-O2_gamma_beta_ratio -3.5 |
| 3/3 | chb10_31 | 11.4 | 11.87 | 0.84 | preictal-like | pre-onset 20-60 min | 0.9 | 6.3 | no input beyond normal variation | - | P8-O2_higuchi_fd -3.1; P8-O2_gamma_beta_ratio -2.4; FT10-T8_kurtosis +2.4 |
| 3/3 | chb10_31 | 110.7 | 2.40 | 0.76 | preictal-like | post-seizure 10-60 min after offset | 7.9 | 7.9 | transient | spiky/transient | T7-P7_kurtosis +10.7*; FP1-F7_kurtosis +4.7*; FT10-T8_kurtosis +4.3* |
| 3/3 | chb10_89 | 110.0 | 1.47 | 0.60 | preictal-like | interictal | n/a | 18.2 | transient | - | T8-P8-0_gamma_beta_ratio +4.0; F8-T8_beta_alpha_ratio +3.1; FT10-T8_gamma_beta_ratio +2.8 |
| 2/3 | chb10_01 | 9.5 | 2.13 | 0.67 | preictal-like | interictal | 23.6 | 18.0 | file-level state | spiky/transient | FT10-T8_kurtosis +4.9*; T7-FT9_kurtosis +4.9*; F8-T8_theta_alpha_ratio -3.3 |
| 2/3 | chb10_01 | 52.6 | 0.27 | 0.60 | preictal-like | interictal | 22.9 | 18.8 | transient | spiky/transient | T7-P7_kurtosis +9.3*; P8-O2_kurtosis +6.8*; FT10-T8_kurtosis +4.6* |
| 2/3 | chb10_02 | 50.3 | 2.40 | 0.71 | preictal-like | interictal | 20.9 | 20.7 | transient | fast/EMG-like,spiky/transient | FT10-T8_kurtosis +19.3*; T7-FT9_kurtosis +9.1*; T7-P7_kurtosis +5.3* |
| 2/3 | chb10_03 | 86.8 | 0.40 | 0.62 | preictal-like | interictal | 18.3 | 23.3 | no input beyond normal variation | - | P8-O2_gamma_beta_ratio -2.5; P8-O2_higuchi_fd -2.4; F4-C4_theta_beta_ratio +2.4 |
| 2/3 | chb10_03 | 87.9 | 1.73 | 0.63 | preictal-like | interictal | 18.3 | 23.4 | transient | spiky/transient | T7-FT9_kurtosis +4.1*; T7-P7_higuchi_fd -3.6; T7-FT9_gamma_beta_ratio -3.5 |
| 2/3 | chb10_05 | 108.7 | 0.27 | 0.51 | ictal-like | interictal | 14.0 | 3.7 | transient | spiky/transient | T7-P7_kurtosis +4.8*; P8-O2_hjorth_complexity -3.4; T7-P7_hjorth_activity +3.3 |
| 2/3 | chb10_06 | 12.2 | 3.07 | 0.91 | preictal-like | interictal | 13.6 | 4.1 | no input beyond normal variation | - | FT10-T8_theta_alpha_ratio +2.5; T7-P7_kurtosis +1.6; FP1-F7_kurtosis +1.5 |
| 2/3 | chb10_07 | 79.1 | 1.73 | 0.61 | preictal-like | interictal | 10.4 | 7.2 | no input beyond normal variation | - | T7-P7_kurtosis +3.1; T8-P8-0_theta_alpha_ratio +2.0; FP1-F7_hjorth_complexity +1.8 |
| 2/3 | chb10_07 | 92.6 | 2.80 | 0.77 | preictal-like | interictal | 10.2 | 7.5 | transient | fast/EMG-like,spiky/transient | F4-C4_kurtosis +7.3*; F4-C4_zero_crossing_rate +5.9*; F4-C4_hjorth_mobility +5.5* |
| 2/3 | chb10_07 | 93.4 | 2.00 | 0.80 | preictal-like | interictal | 10.2 | 7.5 | transient | fast/EMG-like,spiky/transient | T7-P7_kurtosis +15.7*; P8-O2_kurtosis +8.7*; T8-P8-0_kurtosis +6.9* |
| 2/3 | chb10_07 | 98.4 | 0.67 | 0.73 | preictal-like | interictal | 10.1 | 7.5 | transient | spiky/transient | F8-T8_kurtosis +6.3*; T7-P7_kurtosis +5.6*; FT10-T8_kurtosis +4.4* |
| 2/3 | chb10_08 | 5.2 | 0.80 | 0.65 | preictal-like | file start | 9.7 | 8.0 | transient | spiky/transient | FT10-T8_kurtosis +10.2*; T8-P8-0_kurtosis +8.5*; P8-O2_kurtosis +5.1* |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
