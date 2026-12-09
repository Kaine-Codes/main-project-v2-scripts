# Threshold analysis — chb05

Run: `/content/drive/MyDrive/shine/results/loso_chb05` · folds 5 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.47 ± 0.12 | 2.3/5 | 2.3 | 0.54 ± 0.07 | 55 | 6.3 | 5.0 | 0.17 | 1,196 | 748 | 39,266 | 6,481 | 0.62 | 0.142 |
| 0.2 | 0.40 ± 0.00 | 2.0/5 | 2.0 | 1.81 ± 0.12 | 184 | 6.6 | 5.0 | 0.45 | 910 | 1,034 | 18,140 | 27,607 | 0.47 | 0.603 |
| 0.3 | 0.53 ± 0.12 | 2.7/5 | 1.3 | 1.56 ± 0.09 | 159 | 8.3 | 5.0 | 0.41 | 770 | 1,174 | 12,117 | 33,630 | 0.40 | 0.735 |
| 0.4 | 0.67 ± 0.12 | 3.3/5 | 0.7 | 1.34 ± 0.20 | 136 | 8.7 | 5.0 | 0.36 | 586 | 1,358 | 8,690 | 37,057 | 0.30 | 0.810 |
| **0.5** | **0.40 ± 0.20** | 2.0/5 | 0.7 | **1.06 ± 0.18** | 108 | 8.3 | 5.0 | 0.30 | 444 | 1,500 | 6,292 | 39,455 | 0.23 | 0.862 |
| 0.6 | 0.53 ± 0.31 | 2.7/5 | 0.0 | 0.87 ± 0.13 | 88 | 5.9 | 5.0 | 0.25 | 334 | 1,610 | 4,333 | 41,414 | 0.17 | 0.905 |
| 0.7 | 0.47 ± 0.23 | 2.3/5 | 0.0 | 0.75 ± 0.07 | 76 | 5.5 | 5.0 | 0.22 | 249 | 1,695 | 2,520 | 43,227 | 0.13 | 0.945 |
| 0.8 | 0.27 ± 0.12 | 1.3/5 | 0.0 | 0.56 ± 0.03 | 57 | 3.7 | 5.0 | 0.17 | 176 | 1,768 | 1,114 | 44,633 | 0.09 | 0.976 |
| 0.9 | 0.00 ± 0.00 | 0.0/5 | 0.0 | 0.21 ± 0.14 | 21 | n/a | 5.0 | 0.07 | 137 | 1,807 | 262 | 45,485 | 0.07 | 0.994 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb05_06 @ 417 s | 0/3 | 0/3 | 0/3 | 1/3 (3′) | 1/3 (3′) | 3/3 (3′) | 3/3 (2′) | 3/3 (2′) | 0/3 |
| chb05_13 @ 1086 s | 2/3 (5′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb05_16 @ 2317 s | 3/3 (5′) | 3/3 (5′) | 3/3 (4′) | 3/3 (3′) | 1/3 (5′) | 1/3 (5′) | 0/3 | 0/3 | 0/3 |
| chb05_17 @ 2451 s | 2/3 (9′) | 2/3 (8′) | 3/3 (10′) | 3/3 (8′) | 2/3 (6′) | 2/3 (5′) | 2/3 (4′) | 0/3 | 0/3 |
| chb05_22 @ 2348 s | 0/3 | 1/3 (11′) | 2/3 (15′) | 3/3 (16′) | 2/3 (19′) | 2/3 (16′) | 2/3 (14′) | 1/3 (10′) | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 38,597 (83%) | 5,717 (12%) | 271 (1%) | 2,191 (5%) | 46,776 |
| **Preictal** | 755 (82%) | 156 (17%) | 9 (1%) | 1 (0%) | 921 |
| **Ictal** | 110 (34%) | 28 (9%) | 185 (57%) | 1 (0%) | 324 |
| **Postictal** | 201 (18%) | 4 (0%) | 1 (0%) | 919 (82%) | 1,125 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 41,908 (87%) | 5,721 (12%) | 272 (1%) | 47,901 |
| **Preictal** | 756 (82%) | 156 (17%) | 9 (1%) | 921 |
| **Ictal** | 111 (34%) | 28 (9%) | 185 (57%) | 324 |

Macro-F1 per seed — 4-class: 42: 0.489, 123: 0.456, 2026: 0.445 · 3-class: 42: 0.492, 123: 0.467, 2026: 0.483

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 13,454 (86%) | 1,570 (10%) | 47 (0%) | 521 (3%) | 15,592 |
| **Preictal** | 278 (91%) | 25 (8%) | 3 (1%) | 1 (0%) | 307 |
| **Ictal** | 42 (39%) | 11 (10%) | 55 (51%) | 0 (0%) | 108 |
| **Postictal** | 71 (19%) | 4 (1%) | 1 (0%) | 299 (80%) | 375 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 12,913 (83%) | 1,849 (12%) | 139 (1%) | 691 (4%) | 15,592 |
| **Preictal** | 250 (81%) | 54 (18%) | 3 (1%) | 0 (0%) | 307 |
| **Ictal** | 32 (30%) | 8 (7%) | 68 (63%) | 0 (0%) | 108 |
| **Postictal** | 64 (17%) | 0 (0%) | 0 (0%) | 311 (83%) | 375 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 12,230 (78%) | 2,298 (15%) | 85 (1%) | 979 (6%) | 15,592 |
| **Preictal** | 227 (74%) | 77 (25%) | 3 (1%) | 0 (0%) | 307 |
| **Ictal** | 36 (33%) | 9 (8%) | 62 (57%) | 1 (1%) | 108 |
| **Postictal** | 66 (18%) | 0 (0%) | 0 (0%) | 309 (82%) | 375 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 444 | FN 1,500 |
| normal (outside every exclusion zone) | FP 6,292 | TN 39,455 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

108 counted false alarms over 3 seeds (36.0 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 81 (75%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 14 (13%) |
| short: ≤ 2 decisions (≤ 16 s) | 27 (25%) |
| still ON at the end of the file | 1 (1%) |
| category: interictal (> 60 min from any seizure) | 65 (60%) |
| category: file start (<= 5 min after the first decision) | 24 (22%) |
| category: post-seizure 10-60 min after offset | 10 (9%) |
| category: pre-onset 20-60 min (just outside the warning window) | 8 (7%) |
| category: file end (last 2 min) | 1 (1%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 10,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 86 (80%) | 91% | 71% |
| file-level state (the whole file differs from the fold) | 7 (6%) | 9% | 5% |
| no input beyond normal variation | 15 (14%) | 0% | 24% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 1 (1%) | 4% | 1% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 20 (19%) | 57% | 11% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 19 (18%) | 61% | 9% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 83 (77%) | 78% | 62% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 4 (IQR 3–11); warnings that hit median 5 (IQR 3–16).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.40 | 1.06 |
| 2 | 0.53 | 1.04 |
| 3 | 0.53 | 0.99 |
| 4 | 0.47 | 0.93 |
| 5 | 0.47 | 0.98 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 15 | 22.4 | 0.67 |
| 04-08 | 19 | 21.0 | 0.91 |
| 08-12 | 11 | 9.2 | 1.19 |
| 12-16 | 10 | 9.6 | 1.04 |
| 16-20 | 33 | 18.5 | 1.78 |
| 20-24 | 20 | 21.0 | 0.95 |

**Files with most false alarms**: chb05_02 8, chb05_14 7, chb05_03 6, chb05_05 6, chb05_18 6, chb05_19 6, chb05_01 5, chb05_04 5

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| P8-O2_kurtosis | 3.47 | 0.29 | 8.08 | 0.65 | 0.194 |
| T8-P8-0_kurtosis | 3.40 | 0.31 | 4.49 | 0.39 | 0.203 |
| F8-T8_kurtosis | 3.39 | 0.32 | 4.06 | 0.48 | 0.157 |
| FT10-T8_kurtosis | 3.06 | 0.23 | 4.72 | 0.39 | 0.169 |
| T7-P7_kurtosis | 2.98 | 0.31 | 2.20 | 0.13 | 0.171 |
| FP1-F7_kurtosis | 2.53 | 0.16 | 4.22 | 0.48 | 0.123 |
| F4-C4_kurtosis | 2.19 | 0.14 | 1.50 | 0.04 | 0.128 |
| T7-FT9_kurtosis | 1.93 | 0.20 | 0.49 | 0.00 | 0.123 |
| P8-O2_hjorth_complexity | -1.46 | 0.10 | -4.62 | 0.52 | 0.057 |
| FP1-F7_hjorth_complexity | -1.33 | 0.06 | -1.97 | 0.04 | 0.032 |
| P8-O2_theta_beta_ratio | -1.32 | 0.06 | -3.63 | 0.48 | 0.032 |
| FP1-F7_hjorth_mobility | 1.31 | 0.06 | 2.55 | 0.17 | 0.032 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 75% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 16-20 h: 1.78/h, lowest 00-04 h: 0.67/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.53 @ 0.99 FA/h vs 0.40 @ 1.06 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb05_01 | 7.8 | 4.67 | 0.93 | preictal-like | file start | 5.0 | 17.5 | transient | spiky/transient | T8-P8-0_kurtosis +6.6*; T7-P7_kurtosis +5.8*; FT10-T8_kurtosis +4.5* |
| 3/3 | chb05_02 | 4.7 | 0.40 | 0.60 | preictal-like | file start | 4.0 | 18.4 | no input beyond normal variation | - | FP1-F7_hjorth_complexity -3.7; T8-P8-0_kurtosis +3.7; FP1-F7_theta_beta_ratio -3.3 |
| 3/3 | chb05_02 | 5.6 | 0.13 | 0.51 | preictal-like | file start | 4.0 | 18.4 | file-level state | spiky/transient | FP1-F7_kurtosis +4.1*; F4-C4_beta_alpha_ratio +2.3; P8-O2_kurtosis +2.2 |
| 3/3 | chb05_02 | 23.0 | 10.27 | 0.81 | preictal-like | interictal | 3.7 | 18.7 | transient | spiky/transient | P8-O2_kurtosis +11.2*; T8-P8-0_kurtosis +6.5*; T7-P7_kurtosis +6.4* |
| 3/3 | chb05_02 | 35.1 | 0.53 | 0.67 | preictal-like | interictal | 3.5 | 18.9 | transient | spiky/transient | T8-P8-0_kurtosis +8.1*; FT10-T8_kurtosis +7.5*; F8-T8_kurtosis +7.2* |
| 3/3 | chb05_02 | 52.2 | 0.13 | 0.51 | preictal-like | interictal | 3.2 | 19.2 | transient | spiky/transient | T8-P8-0_kurtosis +6.3*; T7-P7_kurtosis +4.6*; T7-P7_hjorth_activity +3.1 |
| 3/3 | chb05_03 | 14.4 | 0.27 | 0.51 | preictal-like | interictal | 2.9 | 19.6 | transient | spiky/transient | P8-O2_kurtosis +23.3*; T8-P8-0_kurtosis +11.3*; F8-T8_kurtosis +4.2* |
| 3/3 | chb05_03 | 36.8 | 1.47 | 0.80 | preictal-like | interictal | 2.5 | 20.0 | transient | spiky/transient | T7-P7_kurtosis +6.7*; FP1-F7_kurtosis +4.0; F4-C4_kurtosis +3.7 |
| 3/3 | chb05_03 | 51.8 | 5.60 | 0.82 | preictal-like | interictal | 2.3 | 20.2 | transient | spiky/transient | P8-O2_kurtosis +8.5*; T7-FT9_kurtosis +5.8*; T8-P8-0_kurtosis +4.8* |
| 3/3 | chb05_04 | 6.8 | 6.13 | 0.90 | preictal-like | file start | 2.0 | 20.5 | transient | spiky/transient | FT10-T8_kurtosis +13.1*; F8-T8_kurtosis +8.7*; T8-P8-0_kurtosis +8.0* |
| 3/3 | chb05_04 | 7.5 | 4.67 | 0.85 | preictal-like | file start | 2.0 | 20.5 | transient | spiky/transient | P8-O2_kurtosis +9.8*; T7-FT9_kurtosis +5.8*; T8-P8-0_kurtosis +5.4* |
| 3/3 | chb05_04 | 19.6 | 1.47 | 0.68 | preictal-like | interictal | 1.8 | 20.7 | transient | spiky/transient | T7-P7_kurtosis +9.0*; T8-P8-0_kurtosis +6.9*; FT10-T8_kurtosis +4.8* |
| 3/3 | chb05_04 | 38.3 | 0.13 | 0.51 | ictal-like | interictal | 1.5 | 21.0 | transient | - | T7-FT9_kurtosis +3.3; P8-O2_kurtosis +3.2; P8-O2_hjorth_activity +2.9 |
| 3/3 | chb05_05 | 15.1 | 0.27 | 0.60 | preictal-like | pre-onset 20-60 min | 0.9 | 21.6 | transient | spiky/transient | FT10-T8_kurtosis +45.2*; T8-P8-0_kurtosis +26.4*; F8-T8_kurtosis +14.3* |
| 3/3 | chb05_05 | 33.4 | 0.40 | 0.55 | preictal-like | pre-onset 20-60 min | 0.6 | 21.9 | transient | spiky/transient | T7-P7_kurtosis +15.1*; P8-O2_kurtosis +15.0*; F8-T8_kurtosis +5.0* |
| 3/3 | chb05_05 | 42.4 | 0.40 | 0.63 | preictal-like | pre-onset 20-60 min | 0.4 | 22.1 | transient | spiky/transient | P8-O2_kurtosis +26.7*; F4-C4_kurtosis +3.4; FT10-T8_theta_alpha_ratio -2.7 |
| 3/3 | chb05_14 | 11.0 | 7.33 | 0.83 | preictal-like | post-seizure 10-60 min after offset | 2.5 | 6.6 | transient | fast/EMG-like,spiky/transient | F4-C4_kurtosis +8.6*; F8-T8_kurtosis +7.3*; F4-C4_hjorth_mobility +4.4* |
| 3/3 | chb05_14 | 36.7 | 0.27 | 0.56 | preictal-like | interictal | 2.0 | 7.0 | no input beyond normal variation | - | FP1-F7_beta_alpha_ratio +3.8; F4-C4_hjorth_mobility +3.5; F4-C4_zero_crossing_rate +3.4 |
| 3/3 | chb05_18 | 8.0 | 0.13 | 0.56 | preictal-like | post-seizure 10-60 min after offset | 4.5 | 10.5 | no input beyond normal variation | - | P8-O2_hjorth_complexity -3.7; P8-O2_gamma_beta_ratio +3.3; FP1-F7_hjorth_activity +3.3 |
| 3/3 | chb05_18 | 9.1 | 0.40 | 0.64 | preictal-like | post-seizure 10-60 min after offset | 4.5 | 10.5 | no input beyond normal variation | - | FP1-F7_hjorth_activity +3.9; P8-O2_theta_beta_ratio -3.4; F8-T8_kurtosis +3.4 |
| 3/3 | chb05_18 | 40.2 | 0.67 | 0.61 | preictal-like | post-seizure 10-60 min after offset | 4.0 | 11.1 | transient | spiky/transient | F8-T8_kurtosis +5.3*; P8-O2_hjorth_complexity -3.7; FP1-F7_kurtosis +3.6 |
| 3/3 | chb05_19 | 17.2 | 0.40 | 0.68 | preictal-like | interictal | 3.4 | 11.7 | no input beyond normal variation | - | F4-C4_kurtosis +3.6; P8-O2_theta_alpha_ratio -2.1; FT10-T8_kurtosis +2.1 |
| 3/3 | chb05_19 | 28.7 | 1.73 | 0.62 | preictal-like | interictal | 3.2 | 11.9 | no input beyond normal variation | - | FP1-F7_hjorth_complexity -2.3; FP1-F7_kurtosis +2.1; FP1-F7_zero_crossing_rate +2.0 |
| 3/3 | chb05_19 | 50.4 | 2.80 | 0.81 | preictal-like | interictal | 2.8 | 12.2 | transient | spiky/transient | FP1-F7_kurtosis +7.2*; P8-O2_kurtosis +5.2*; T7-P7_kurtosis +4.4* |
| 3/3 | chb05_20 | 9.1 | 0.40 | 0.57 | ictal-like | interictal | 2.5 | 12.5 | transient | spiky/transient | FT10-T8_kurtosis +4.4*; T7-FT9_kurtosis +2.5; FP1-F7_theta_alpha_ratio +2.2 |
| 3/3 | chb05_20 | 30.8 | 0.40 | 0.51 | preictal-like | interictal | 2.1 | 12.9 | transient | spiky/transient | FP1-F7_kurtosis +8.8*; P8-O2_kurtosis +8.3*; T8-P8-0_kurtosis +4.5* |
| 3/3 | chb05_21 | 16.0 | 1.47 | 0.81 | preictal-like | interictal | 1.4 | 13.7 | transient | - | P8-O2_theta_alpha_ratio +2.8; F4-C4_beta_alpha_ratio -2.6; T8-P8-0_theta_alpha_ratio +2.4 |
| 3/3 | chb05_25 | 40.7 | 0.27 | 0.66 | preictal-like | interictal | n/a | 18.1 | transient | spiky/transient | P8-O2_kurtosis +6.2*; T7-P7_kurtosis +4.4*; FT10-T8_kurtosis +3.9 |
| 3/3 | chb05_25 | 42.3 | 0.40 | 0.51 | preictal-like | interictal | n/a | 18.1 | no input beyond normal variation | - | F4-C4_hjorth_complexity -3.6; F4-C4_kurtosis +3.3; FP1-F7_theta_alpha_ratio -2.8 |
| 3/3 | chb05_26 | 23.5 | 2.67 | 0.71 | preictal-like | interictal | n/a | 18.8 | transient | spiky/transient | T7-FT9_kurtosis +5.0*; T7-P7_kurtosis +4.3*; F4-C4_hjorth_complexity -3.6 |
| 3/3 | chb05_26 | 25.2 | 0.40 | 0.60 | preictal-like | interictal | n/a | 18.8 | no input beyond normal variation | - | FP1-F7_theta_alpha_ratio -3.4; T7-P7_hjorth_activity -2.8; FT10-T8_gamma_beta_ratio -2.6 |
| 3/3 | chb05_26 | 42.7 | 0.40 | 0.69 | preictal-like | interictal | n/a | 19.1 | no input beyond normal variation | - | T7-FT9_theta_alpha_ratio -4.0; T7-FT9_higuchi_fd -3.2; P8-O2_hjorth_activity +3.1 |
| 3/3 | chb05_26 | 43.8 | 0.40 | 0.88 | ictal-like | interictal | n/a | 19.1 | transient | complexity,spiky/transient | F4-C4_kurtosis +5.6*; FP1-F7_hjorth_complexity -4.6*; FP1-F7_kurtosis +3.7 |
| 3/3 | chb05_27 | 25.1 | 0.13 | 0.53 | ictal-like | interictal | n/a | 19.8 | transient | amplitude,complexity,spiky/transient | T8-P8-0_kurtosis +11.5*; P8-O2_kurtosis +10.2*; FT10-T8_kurtosis +10.0* |
| 2/3 | chb05_01 | 51.4 | 2.13 | 0.83 | preictal-like | interictal | 4.3 | 18.2 | no input beyond normal variation | - | FP1-F7_kurtosis +3.6; F8-T8_kurtosis +2.4; P8-O2_kurtosis +2.3 |
| 2/3 | chb05_03 | 6.0 | 0.80 | 0.60 | preictal-like | file start | 3.0 | 19.4 | transient | spiky/transient | F8-T8_kurtosis +6.1*; T8-P8-0_kurtosis +5.4*; P8-O2_kurtosis +4.8* |
| 2/3 | chb05_03 | 28.3 | 0.40 | 0.64 | preictal-like | interictal | 2.6 | 19.8 | transient | - | FP1-F7_hjorth_complexity -3.7; FP1-F7_theta_beta_ratio -3.5; F4-C4_hjorth_complexity -3.2 |
| 2/3 | chb05_05 | 7.8 | 1.60 | 0.73 | preictal-like | pre-onset 20-60 min | 1.0 | 21.5 | transient | spiky/transient | T7-P7_kurtosis +10.0*; P8-O2_kurtosis +6.4*; T8-P8-0_kurtosis +4.4* |
| 2/3 | chb05_05 | 30.8 | 0.67 | 0.58 | preictal-like | pre-onset 20-60 min | 0.6 | 21.9 | transient | spiky/transient | F8-T8_kurtosis +11.4*; FT10-T8_kurtosis +10.9*; T7-P7_kurtosis +7.7* |
| 2/3 | chb05_08 | 57.5 | 0.40 | 0.53 | preictal-like | interictal | 4.3 | 1.3 | transient | spiky/transient | T7-FT9_kurtosis +9.5*; FT10-T8_zero_crossing_rate -2.9; FT10-T8_hjorth_mobility -2.9 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
