# Threshold analysis — chb11

Run: `results/loso_chb11` · folds 2 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/2 | 2.0 | 0.80 ± 0.10 | 49 | n/a | 2.0 | 0.23 | 762 | 0 | 22,278 | 5,214 | 1.00 | 0.190 |
| 0.2 | 0.50 ± 0.00 | 1.0/2 | 1.0 | 1.87 ± 0.23 | 114 | 10.1 | 2.0 | 0.46 | 555 | 207 | 4,923 | 22,569 | 0.73 | 0.821 |
| 0.3 | 0.50 ± 0.00 | 1.0/2 | 1.0 | 1.49 ± 0.14 | 91 | 15.8 | 2.0 | 0.39 | 486 | 276 | 2,665 | 24,827 | 0.64 | 0.903 |
| 0.4 | 0.50 ± 0.00 | 1.0/2 | 1.0 | 1.18 ± 0.21 | 72 | 18.5 | 2.0 | 0.32 | 383 | 379 | 1,274 | 26,218 | 0.50 | 0.954 |
| **0.5** | **0.50 ± 0.00** | 1.0/2 | 0.7 | **0.88 ± 0.25** | 54 | 19.8 | 1.7 | 0.26 | 265 | 497 | 677 | 26,815 | 0.35 | 0.975 |
| 0.6 | 0.50 ± 0.00 | 1.0/2 | 0.7 | 0.56 ± 0.20 | 34 | 14.9 | 1.7 | 0.17 | 189 | 573 | 319 | 27,173 | 0.25 | 0.988 |
| 0.7 | 0.33 ± 0.29 | 0.7/2 | 0.7 | 0.29 ± 0.05 | 18 | 19.1 | 1.7 | 0.09 | 115 | 647 | 158 | 27,334 | 0.15 | 0.994 |
| 0.8 | 0.33 ± 0.29 | 0.7/2 | 0.3 | 0.11 ± 0.06 | 7 | 3.5 | 1.3 | 0.04 | 49 | 713 | 66 | 27,426 | 0.06 | 0.998 |
| 0.9 | 0.17 ± 0.29 | 0.3/2 | 0.3 | 0.02 ± 0.03 | 1 | 4.3 | 1.0 | 0.01 | 11 | 751 | 3 | 27,489 | 0.01 | 1.000 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb11_82 @ 298 s | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb11_99 @ 1454 s | 0/3 | 3/3 (10′) | 3/3 (16′) | 3/3 (18′) | 3/3 (20′) | 3/3 (15′) | 2/3 (19′) | 2/3 (4′) | 1/3 (4′) |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 26,153 (94%) | 943 (3%) | 107 (0%) | 511 (2%) | 27,714 |
| **Preictal** | 68 (33%) | 120 (59%) | 2 (1%) | 14 (7%) | 204 |
| **Ictal** | 140 (42%) | 31 (9%) | 33 (10%) | 132 (39%) | 336 |
| **Postictal** | 368 (82%) | 51 (11%) | 17 (4%) | 14 (3%) | 450 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 27,046 (96%) | 994 (4%) | 124 (0%) | 28,164 |
| **Preictal** | 82 (40%) | 120 (59%) | 2 (1%) | 204 |
| **Ictal** | 272 (81%) | 31 (9%) | 33 (10%) | 336 |

Macro-F1 per seed — 4-class: 42: 0.329, 123: 0.372, 2026: 0.287 · 3-class: 42: 0.441, 123: 0.488, 2026: 0.373

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 8,719 (94%) | 227 (2%) | 81 (1%) | 211 (2%) | 9,238 |
| **Preictal** | 10 (15%) | 50 (74%) | 1 (1%) | 7 (10%) | 68 |
| **Ictal** | 18 (16%) | 9 (8%) | 8 (7%) | 77 (69%) | 112 |
| **Postictal** | 127 (85%) | 15 (10%) | 7 (5%) | 1 (1%) | 150 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 8,807 (95%) | 241 (3%) | 22 (0%) | 168 (2%) | 9,238 |
| **Preictal** | 17 (25%) | 43 (63%) | 1 (1%) | 7 (10%) | 68 |
| **Ictal** | 39 (35%) | 14 (12%) | 21 (19%) | 38 (34%) | 112 |
| **Postictal** | 121 (81%) | 15 (10%) | 7 (5%) | 7 (5%) | 150 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 8,627 (93%) | 475 (5%) | 4 (0%) | 132 (1%) | 9,238 |
| **Preictal** | 41 (60%) | 27 (40%) | 0 (0%) | 0 (0%) | 68 |
| **Ictal** | 83 (74%) | 8 (7%) | 4 (4%) | 17 (15%) | 112 |
| **Postictal** | 120 (80%) | 21 (14%) | 3 (2%) | 6 (4%) | 150 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 265 | FN 497 |
| normal (outside every exclusion zone) | FP 677 | TN 26,815 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

54 counted false alarms over 3 seeds (18.0 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 41 (76%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 6 (11%) |
| short: ≤ 2 decisions (≤ 16 s) | 20 (37%) |
| still ON at the end of the file | 2 (4%) |
| category: interictal (> 60 min from any seizure) | 42 (78%) |
| category: file start (<= 5 min after the first decision) | 6 (11%) |
| category: post-seizure 10-60 min after offset | 4 (7%) |
| category: file end (last 2 min) | 2 (4%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 4,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 49 (91%) | 0% | 67% |
| file-level state (the whole file differs from the fold) | 2 (4%) | 100% | 12% |
| no input beyond normal variation | 3 (6%) | 0% | 21% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 15 (28%) | 88% | 14% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 10 (19%) | 0% | 14% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 2 (4%) | 20% | 4% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 46 (85%) | 100% | 62% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 3 (IQR 2–5); warnings that hit median 5 (IQR 3–9).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.50 | 0.88 |
| 2 | 0.83 | 0.70 |
| 3 | 0.83 | 0.44 |
| 4 | 0.83 | 0.29 |
| 5 | 0.83 | 0.23 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 5 | 13.1 | 0.38 |
| 04-08 | 3 | 1.9 | 1.55 |
| 08-12 | 0 | 0.0 | n/a |
| 12-16 | 7 | 4.7 | 1.50 |
| 16-20 | 21 | 20.5 | 1.02 |
| 20-24 | 18 | 20.9 | 0.86 |

**Files with most false alarms**: chb11_02 5, chb11_04 5, chb11_27 5, chb11_55 5, chb11_56 5, chb11_05 4, chb11_82 4, chb11_03 4

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T7-P7_kurtosis | 15.32 | 0.65 | 13.65 | 0.96 | 0.252 |
| T8-P8-0_kurtosis | 11.64 | 0.61 | 10.44 | 0.72 | 0.239 |
| FT10-T8_kurtosis | 10.06 | 0.63 | 7.85 | 0.64 | 0.254 |
| T7-FT9_kurtosis | 7.06 | 0.52 | 5.51 | 0.64 | 0.255 |
| F8-T8_kurtosis | 6.42 | 0.52 | 7.00 | 0.68 | 0.206 |
| FP1-F7_kurtosis | 3.89 | 0.35 | 5.45 | 0.40 | 0.151 |
| F4-C4_kurtosis | 3.41 | 0.26 | 8.72 | 0.56 | 0.198 |
| P8-O2_kurtosis | 2.46 | 0.20 | 8.56 | 0.56 | 0.132 |
| T7-P7_hjorth_activity | 2.13 | 0.20 | 4.08 | 0.80 | 0.059 |
| FT10-T8_hjorth_activity | 1.93 | 0.07 | 4.00 | 0.56 | 0.037 |
| T7-FT9_hjorth_activity | 1.85 | 0.06 | 4.23 | 0.76 | 0.045 |
| P8-O2_hjorth_mobility | 1.54 | 0.00 | 2.97 | 0.00 | 0.014 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 76% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 12-16 h: 1.50/h, lowest 00-04 h: 0.38/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.83 @ 0.44 FA/h vs 0.50 @ 0.88 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb11_01 | 34.2 | 0.53 | 0.59 | preictal-like | interictal | 55.0 | 14.9 | transient | amplitude,complexity,spiky/transient | T7-P7_kurtosis +28.6*; F8-T8_kurtosis +12.4*; T7-FT9_kurtosis +7.9* |
| 3/3 | chb11_04 | 4.6 | 0.67 | 0.86 | ictal-like | file start | 52.5 | 17.4 | transient | amplitude,complexity,spiky/transient | T7-P7_kurtosis +66.0*; FT10-T8_kurtosis +14.8*; T7-FT9_higuchi_fd -9.6* |
| 3/3 | chb11_04 | 5.4 | 0.40 | 0.67 | ictal-like | file start | 52.5 | 17.4 | transient | spiky/transient | T7-P7_kurtosis +45.5*; FT10-T8_kurtosis +13.8*; T8-P8-0_kurtosis +13.7* |
| 3/3 | chb11_11 | 39.0 | 0.40 | 0.53 | preictal-like | interictal | 44.9 | 1.0 | transient | amplitude,complexity,spiky/transient | T7-P7_kurtosis +17.5*; T7-FT9_higuchi_fd -7.1*; T7-FT9_kurtosis +6.3* |
| 3/3 | chb11_11 | 40.0 | 0.27 | 0.53 | preictal-like | interictal | 44.9 | 1.0 | transient | spiky/transient | FP1-F7_kurtosis +22.4*; F4-C4_kurtosis +15.5*; T7-FT9_kurtosis +3.9 |
| 3/3 | chb11_55 | 40.6 | 1.20 | 0.71 | preictal-like | interictal | 25.6 | 20.3 | transient | amplitude,spiky/transient | T7-P7_kurtosis +61.3*; F4-C4_kurtosis +16.8*; T7-FT9_kurtosis +13.1* |
| 3/3 | chb11_55 | 41.8 | 1.20 | 0.56 | preictal-like | interictal | 25.6 | 20.3 | transient | spiky/transient | T7-FT9_kurtosis +33.2*; T7-P7_kurtosis +28.7*; F8-T8_kurtosis +12.0* |
| 3/3 | chb11_55 | 59.6 | 0.40 | 0.53 | preictal-like | file end | 25.3 | 20.6 | transient | amplitude,spiky/transient | T7-P7_kurtosis +20.8*; T8-P8-0_kurtosis +10.0*; FT10-T8_kurtosis +9.8* |
| 3/3 | chb11_63 | 48.4 | 0.53 | 0.67 | preictal-like | interictal | 17.4 | 4.5 | transient | spiky/transient | T8-P8-0_kurtosis +26.8*; FT10-T8_kurtosis +18.2*; T7-P7_kurtosis +16.7* |
| 3/3 | chb11_63 | 49.6 | 1.07 | 0.81 | preictal-like | interictal | 17.4 | 4.5 | transient | spiky/transient | T7-P7_kurtosis +25.4*; FP1-F7_kurtosis +9.4*; T8-P8-0_kurtosis +8.9* |
| 2/3 | chb11_01 | 32.6 | 0.40 | 0.54 | ictal-like | interictal | 55.0 | 14.9 | transient | amplitude,complexity,spiky/transient | FT10-T8_kurtosis +45.6*; T7-P7_kurtosis +44.4*; T7-FT9_kurtosis +24.0* |
| 2/3 | chb11_02 | 11.2 | 0.67 | 0.79 | ictal-like | interictal | 54.4 | 15.5 | transient | spiky/transient | T8-P8-0_kurtosis +58.3*; FT10-T8_kurtosis +43.9*; T7-FT9_kurtosis +26.7* |
| 2/3 | chb11_02 | 31.2 | 0.67 | 0.86 | preictal-like | interictal | 54.0 | 15.8 | transient | spiky/transient | T7-P7_kurtosis +39.4*; F8-T8_kurtosis +28.6*; T8-P8-0_kurtosis +21.1* |
| 2/3 | chb11_03 | 23.8 | 0.53 | 0.68 | preictal-like | interictal | 53.1 | 16.7 | transient | spiky/transient | FT10-T8_kurtosis +12.6*; T8-P8-0_kurtosis +11.6*; F4-C4_kurtosis +7.3* |
| 2/3 | chb11_04 | 23.9 | 0.27 | 0.51 | preictal-like | interictal | 52.1 | 17.7 | transient | spiky/transient | T7-P7_kurtosis +6.0*; FT10-T8_kurtosis +4.1*; T7-FT9_zero_crossing_rate -2.0 |
| 2/3 | chb11_05 | 5.0 | 0.27 | 0.66 | ictal-like | file start | 51.5 | 18.4 | transient | spiky/transient | T8-P8-0_kurtosis +57.8*; FT10-T8_kurtosis +47.1*; T7-P7_kurtosis +16.6* |
| 2/3 | chb11_05 | 17.5 | 0.40 | 0.50 | preictal-like | interictal | 51.2 | 18.6 | transient | spiky/transient | T7-P7_kurtosis +14.1*; F4-C4_kurtosis +9.6*; FP1-F7_kurtosis +7.3* |
| 2/3 | chb11_06 | 46.6 | 0.27 | 0.59 | preictal-like | interictal | 49.8 | 20.1 | transient | amplitude,complexity,spiky/transient | T8-P8-0_kurtosis +34.6*; F4-C4_kurtosis +10.9*; FT10-T8_kurtosis +5.8* |
| 2/3 | chb11_09 | 55.9 | 0.67 | 0.76 | preictal-like | interictal | 46.6 | 23.3 | file-level state | complexity | FP1-F7_higuchi_fd -4.3*; F8-T8_kurtosis +2.6; T7-FT9_hjorth_mobility -2.5 |
| 2/3 | chb11_10 | 56.8 | 0.40 | 0.59 | preictal-like | interictal | 45.6 | 0.3 | transient | spiky/transient | T7-FT9_kurtosis +5.0*; FP1-F7_kurtosis +2.8; FP1-F7_higuchi_fd -2.7 |
| 2/3 | chb11_27 | 12.3 | 0.27 | 0.56 | preictal-like | interictal | 29.3 | 16.6 | transient | amplitude,spiky/transient | T7-P7_kurtosis +29.0*; T8-P8-0_kurtosis +17.6*; T7-FT9_kurtosis +11.4* |
| 2/3 | chb11_27 | 13.6 | 0.40 | 0.50 | preictal-like | interictal | 29.3 | 16.6 | transient | amplitude,fast/EMG-like,spiky/transient | T8-P8-0_kurtosis +20.2*; T7-FT9_kurtosis +14.2*; T7-P7_kurtosis +12.5* |
| 2/3 | chb11_56 | 20.3 | 0.13 | 0.52 | preictal-like | interictal | 24.9 | 21.0 | transient | amplitude,complexity,spiky/transient | FT10-T8_higuchi_fd -14.4*; FT10-T8_hjorth_activity +9.0*; FT10-T8_zero_crossing_rate -6.9* |
| 2/3 | chb11_56 | 45.0 | 0.27 | 0.57 | preictal-like | interictal | 24.5 | 21.4 | transient | spiky/transient | P8-O2_kurtosis +13.3*; T7-P7_kurtosis +11.0*; T8-P8-0_kurtosis +10.0* |
| 2/3 | chb11_56 | 45.2 | 0.27 | 0.52 | preictal-like | interictal | 24.5 | 21.4 | transient | spiky/transient | FP1-F7_kurtosis +5.5*; F8-T8_kurtosis +4.6*; P8-O2_kurtosis +3.2 |
| 2/3 | chb11_82 | 15.5 | 0.13 | 0.52 | preictal-like | post-seizure 10-60 min after offset | 10.5 | 22.1 | transient | - | FP1-F7_higuchi_fd -3.6; FP1-F7_kurtosis +3.5; T7-FT9_kurtosis +2.8 |
| 2/3 | chb11_82 | 20.3 | 2.27 | 0.69 | preictal-like | post-seizure 10-60 min after offset | 10.4 | 22.1 | transient | - | T8-P8-0_kurtosis +3.2; T7-FT9_higuchi_fd -2.6; T7-P7_kurtosis +2.2 |
| 2/3 | chb11_82 | 30.8 | 0.53 | 0.61 | preictal-like | post-seizure 10-60 min after offset | 10.2 | 22.3 | no input beyond normal variation | - | P8-O2_hjorth_activity -2.5; P8-O2_kurtosis +2.1; FP1-F7_higuchi_fd -1.9 |
| 1/3 | chb11_02 | 54.8 | 0.40 | 0.72 | ictal-like | interictal | 53.6 | 16.2 | transient | spiky/transient | T8-P8-0_kurtosis +36.6*; T7-P7_kurtosis +14.9*; F8-T8_kurtosis +14.5* |
| 1/3 | chb11_03 | 37.6 | 0.27 | 0.60 | preictal-like | interictal | 52.9 | 17.0 | transient | spiky/transient | FP1-F7_kurtosis +6.3*; T8-P8-0_kurtosis +5.5*; FT10-T8_kurtosis +5.3* |
| 1/3 | chb11_03 | 40.7 | 0.40 | 0.63 | preictal-like | interictal | 52.9 | 17.0 | transient | spiky/transient | T7-P7_kurtosis +27.4*; FT10-T8_kurtosis +15.5*; F8-T8_kurtosis +7.2* |
| 1/3 | chb11_04 | 40.2 | 0.40 | 0.61 | preictal-like | interictal | 51.9 | 18.0 | transient | spiky/transient | T7-FT9_kurtosis +22.3*; T7-P7_kurtosis +13.2*; T8-P8-0_kurtosis +5.0* |
| 1/3 | chb11_06 | 32.8 | 0.67 | 0.59 | preictal-like | interictal | 50.0 | 19.9 | transient | spiky/transient | T8-P8-0_kurtosis +10.4*; F8-T8_kurtosis +5.7*; FT10-T8_kurtosis +4.7* |
| 1/3 | chb11_08 | 26.7 | 0.13 | 0.52 | preictal-like | interictal | 48.1 | 21.8 | no input beyond normal variation | - | FP1-F7_higuchi_fd -3.3; FP1-F7_zero_crossing_rate -2.8; F4-C4_theta_alpha_ratio +2.1 |
| 1/3 | chb11_27 | 24.3 | 0.80 | 0.62 | preictal-like | interictal | 29.1 | 16.8 | transient | spiky/transient | FP1-F7_kurtosis +9.5*; F8-T8_kurtosis +4.4*; T8-P8-0_beta_alpha_ratio +3.3 |
| 1/3 | chb11_27 | 41.6 | 0.13 | 0.50 | preictal-like | interictal | 28.8 | 17.1 | file-level state | spiky/transient | FP1-F7_kurtosis +6.9*; F8-T8_kurtosis +3.4; FT10-T8_beta_alpha_ratio +3.2 |
| 1/3 | chb11_27 | 59.9 | 0.13 | 0.58 | preictal-like | file end | 28.5 | 17.4 | transient | fast/EMG-like | FP1-F7_beta_alpha_ratio +4.4*; T8-P8-0_beta_alpha_ratio +4.1*; T7-P7_beta_alpha_ratio +3.7 |
| 1/3 | chb11_55 | 20.6 | 0.80 | 0.68 | preictal-like | interictal | 25.9 | 20.0 | transient | spiky/transient | FT10-T8_kurtosis +8.3*; F8-T8_kurtosis +8.2*; FP1-F7_kurtosis +6.0* |
| 1/3 | chb11_56 | 10.7 | 0.40 | 0.54 | preictal-like | interictal | 25.1 | 20.8 | transient | spiky/transient | T7-FT9_kurtosis +4.2*; FP1-F7_kurtosis +3.4; F4-C4_kurtosis +3.3 |
| 1/3 | chb11_56 | 31.6 | 0.27 | 0.67 | preictal-like | interictal | 24.7 | 21.2 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +10.3*; FT10-T8_hjorth_activity +4.7*; FT10-T8_kurtosis +4.2* |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
