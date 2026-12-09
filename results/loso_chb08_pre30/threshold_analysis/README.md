# Threshold analysis — chb08

Run: `results/loso_chb08_pre30` · folds 5 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 30 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.27 ± 0.12 | 1.3/5 | 3.7 | 0.66 ± 0.07 | 30 | 29.0 | 5.0 | 0.28 | 3,684 | 36 | 11,665 | 8,765 | 0.99 | 0.429 |
| 0.2 | 0.73 ± 0.12 | 3.7/5 | 1.3 | 1.04 ± 0.17 | 47 | 27.1 | 5.0 | 0.40 | 2,859 | 861 | 4,995 | 15,435 | 0.77 | 0.756 |
| 0.3 | 0.80 ± 0.20 | 4.0/5 | 0.3 | 1.01 ± 0.14 | 46 | 23.9 | 5.0 | 0.40 | 2,394 | 1,326 | 4,177 | 16,253 | 0.64 | 0.796 |
| 0.4 | 0.87 ± 0.12 | 4.3/5 | 0.0 | 0.93 ± 0.11 | 42 | 22.3 | 5.0 | 0.37 | 1,915 | 1,805 | 3,298 | 17,132 | 0.51 | 0.839 |
| **0.5** | **0.87 ± 0.12** | 4.3/5 | 0.0 | **0.81 ± 0.15** | 37 | 22.5 | 5.0 | 0.33 | 1,364 | 2,356 | 2,438 | 17,992 | 0.37 | 0.881 |
| 0.6 | 0.80 ± 0.20 | 4.0/5 | 0.0 | 0.66 ± 0.11 | 30 | 22.8 | 5.0 | 0.28 | 809 | 2,911 | 1,543 | 18,887 | 0.22 | 0.924 |
| 0.7 | 0.60 ± 0.20 | 3.0/5 | 0.3 | 0.57 ± 0.17 | 26 | 16.9 | 5.0 | 0.25 | 422 | 3,298 | 773 | 19,657 | 0.11 | 0.962 |
| 0.8 | 0.13 ± 0.12 | 0.7/5 | 0.0 | 0.31 ± 0.04 | 14 | 6.9 | 5.0 | 0.14 | 253 | 3,467 | 177 | 20,253 | 0.07 | 0.991 |
| 0.9 | 0.00 ± 0.00 | 0.0/5 | 0.0 | 0.00 ± 0.00 | 0 | n/a | 5.0 | 0.00 | 214 | 3,506 | 0 | 20,430 | 0.06 | 1.000 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb08_02 @ 2670 s | 0/3 | 0/3 | 2/3 (10′) | 3/3 (21′) | 3/3 (27′) | 3/3 (24′) | 2/3 (10′) | 0/3 | 0/3 |
| chb08_05 @ 2856 s | 2/3 (30′) | 2/3 (28′) | 3/3 (28′) | 3/3 (27′) | 3/3 (26′) | 3/3 (25′) | 3/3 (24′) | 2/3 (7′) | 0/3 |
| chb08_11 @ 2988 s | 0/3 | 3/3 (26′) | 1/3 (28′) | 1/3 (28′) | 1/3 (28′) | 1/3 (28′) | 1/3 (18′) | 0/3 | 0/3 |
| chb08_13 @ 2417 s | 0/3 | 3/3 (28′) | 3/3 (26′) | 3/3 (26′) | 3/3 (24′) | 3/3 (23′) | 2/3 (8′) | 0/3 | 0/3 |
| chb08_21 @ 2083 s | 2/3 (28′) | 3/3 (27′) | 3/3 (25′) | 3/3 (15′) | 3/3 (12′) | 2/3 (16′) | 1/3 (25′) | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 18,819 (85%) | 2,450 (11%) | 97 (0%) | 750 (3%) | 22,116 |
| **Preictal** | 1,082 (69%) | 476 (30%) | 8 (1%) | 6 (0%) | 1,572 |
| **Ictal** | 101 (22%) | 43 (9%) | 265 (57%) | 53 (11%) | 462 |
| **Postictal** | 382 (36%) | 7 (1%) | 105 (10%) | 565 (53%) | 1,059 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 20,516 (89%) | 2,457 (11%) | 202 (1%) | 23,175 |
| **Preictal** | 1,088 (69%) | 476 (30%) | 8 (1%) | 1,572 |
| **Ictal** | 154 (33%) | 43 (9%) | 265 (57%) | 462 |

Macro-F1 per seed — 4-class: 42: 0.505, 123: 0.523, 2026: 0.570 · 3-class: 42: 0.546, 123: 0.550, 2026: 0.597

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 5,990 (81%) | 1,046 (14%) | 41 (1%) | 295 (4%) | 7,372 |
| **Preictal** | 321 (61%) | 196 (37%) | 5 (1%) | 2 (0%) | 524 |
| **Ictal** | 38 (25%) | 14 (9%) | 87 (56%) | 15 (10%) | 154 |
| **Postictal** | 130 (37%) | 4 (1%) | 46 (13%) | 173 (49%) | 353 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,311 (86%) | 798 (11%) | 42 (1%) | 221 (3%) | 7,372 |
| **Preictal** | 356 (68%) | 165 (31%) | 0 (0%) | 3 (1%) | 524 |
| **Ictal** | 31 (20%) | 17 (11%) | 87 (56%) | 19 (12%) | 154 |
| **Postictal** | 117 (33%) | 3 (1%) | 53 (15%) | 180 (51%) | 353 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,518 (88%) | 606 (8%) | 14 (0%) | 234 (3%) | 7,372 |
| **Preictal** | 405 (77%) | 115 (22%) | 3 (1%) | 1 (0%) | 524 |
| **Ictal** | 32 (21%) | 12 (8%) | 91 (59%) | 19 (12%) | 154 |
| **Postictal** | 135 (38%) | 0 (0%) | 6 (2%) | 212 (60%) | 353 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 1,364 | FN 2,356 |
| normal (outside every exclusion zone) | FP 2,438 | TN 17,992 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

37 counted false alarms over 3 seeds (12.3 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 27 (73%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 4 (11%) |
| short: ≤ 2 decisions (≤ 16 s) | 10 (27%) |
| still ON at the end of the file | 0 (0%) |
| category: interictal (> 60 min from any seizure) | 18 (49%) |
| category: pre-onset 20-60 min (just outside the warning window) | 11 (30%) |
| category: post-seizure 10-60 min after offset | 5 (14%) |
| category: file start (<= 5 min after the first decision) | 3 (8%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 6,810 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 30 (81%) | 86% | 70% |
| file-level state (the whole file differs from the fold) | 3 (8%) | 12% | 6% |
| no input beyond normal variation | 4 (11%) | 2% | 24% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 2 (5%) | 4% | 2% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 9 (24%) | 32% | 8% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 9 (24%) | 19% | 6% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 32 (86%) | 90% | 65% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 5 (IQR 2–16); warnings that hit median 6 (IQR 3–14).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.87 | 0.81 |
| 2 | 0.80 | 0.88 |
| 3 | 0.80 | 0.79 |
| 4 | 0.80 | 0.73 |
| 5 | 0.80 | 0.68 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 0 | 11.2 | 0.00 |
| 04-08 | 3 | 8.9 | 0.34 |
| 08-12 | 9 | 7.5 | 1.20 |
| 12-16 | 8 | 9.8 | 0.82 |
| 16-20 | 3 | 0.9 | 3.15 |
| 20-24 | 14 | 7.0 | 1.99 |

**Files with most false alarms**: chb08_24 8, chb08_10 7, chb08_29 5, chb08_12 4, chb08_02 3, chb08_13 3, chb08_20 3, chb08_14 2

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| P8-O2_kurtosis | 4.61 | 0.38 | 3.74 | 0.29 | 0.168 |
| FP1-F7_kurtosis | 4.32 | 0.41 | 4.64 | 0.42 | 0.160 |
| T7-FT9_kurtosis | 4.11 | 0.27 | 3.01 | 0.23 | 0.208 |
| T8-P8-0_kurtosis | 3.87 | 0.30 | 3.38 | 0.33 | 0.190 |
| F8-T8_kurtosis | 2.95 | 0.19 | 3.36 | 0.24 | 0.146 |
| F4-C4_kurtosis | 2.43 | 0.22 | 5.86 | 0.60 | 0.161 |
| F4-C4_beta_alpha_ratio | 2.23 | 0.19 | 2.61 | 0.09 | 0.020 |
| FT10-T8_kurtosis | 2.15 | 0.14 | 4.76 | 0.34 | 0.173 |
| T7-P7_kurtosis | 1.96 | 0.16 | 1.41 | 0.08 | 0.162 |
| F4-C4_hjorth_complexity | -1.93 | 0.16 | -3.39 | 0.30 | 0.040 |
| F4-C4_theta_beta_ratio | -1.87 | 0.16 | -2.76 | 0.12 | 0.019 |
| F4-C4_hjorth_mobility | 1.81 | 0.16 | 2.70 | 0.10 | 0.026 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 73% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- Flag **fast/EMG-like** at 24% of false alarms vs 6% of random normal moments. Amplitude → artefact or high-voltage activity; fast/EMG-like → muscle; slowing → drowsiness/sleep; spiky → transients; complexity → irregular signal. Check the raw EEG.
- 30% fall 20–60 min before a seizure: possibly real but too-early warnings. The pre-declared SOP-30 re-score (secondary) would show how many become hits.
- False-alarm rate depends on time of day (highest 20-24 h: 1.99/h, lowest 00-04 h: 0.00/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.80 @ 0.79 FA/h vs 0.87 @ 0.81 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb08_02 | 7.5 | 2.67 | 0.70 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | file-level state | spiky/transient | FP1-F7_kurtosis +4.1*; F4-C4_hjorth_complexity -3.4; F4-C4_kurtosis +3.3 |
| 3/3 | chb08_10 | 7.1 | 0.40 | 0.54 | preictal-like | file start | 1.7 | 19.7 | transient | spiky/transient | FP1-F7_kurtosis +5.0*; FP1-F7_hjorth_complexity -3.2; T8-P8-0_kurtosis +3.1 |
| 3/3 | chb08_10 | 35.1 | 0.27 | 0.52 | preictal-like | interictal | 1.2 | 20.2 | transient | amplitude,complexity,fast/EMG-like,spiky/transient | T7-FT9_kurtosis +22.1*; T7-P7_kurtosis +7.4*; FP1-F7_kurtosis +7.1* |
| 3/3 | chb08_12 | 52.7 | 1.47 | 0.67 | preictal-like | pre-onset 20-60 min | 0.8 | 22.5 | transient | spiky/transient | FP1-F7_kurtosis +6.3*; P8-O2_kurtosis +6.0*; T8-P8-0_kurtosis +4.8* |
| 3/3 | chb08_13 | 4.3 | 0.40 | 0.53 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | file-level state | fast/EMG-like,spiky/transient | FP1-F7_kurtosis +8.0*; F4-C4_beta_alpha_ratio +4.2*; F4-C4_hjorth_mobility +3.9 |
| 3/3 | chb08_20 | 33.0 | 0.67 | 0.51 | preictal-like | interictal | 1.0 | 6.2 | transient | fast/EMG-like,spiky/transient | P8-O2_kurtosis +14.5*; T7-FT9_kurtosis +12.9*; F4-C4_kurtosis +10.2* |
| 3/3 | chb08_20 | 34.3 | 6.00 | 0.83 | preictal-like | interictal | 1.0 | 6.2 | transient | complexity,fast/EMG-like,spiky/transient | T8-P8-0_kurtosis +10.4*; P8-O2_kurtosis +9.6*; F4-C4_beta_alpha_ratio +5.5* |
| 3/3 | chb08_24 | 18.3 | 5.07 | 0.71 | preictal-like | interictal | n/a | 9.9 | transient | spiky/transient | F8-T8_kurtosis +6.6*; T7-P7_kurtosis +4.3*; FP1-F7_gamma_beta_ratio -3.3 |
| 3/3 | chb08_24 | 34.2 | 11.47 | 0.87 | preictal-like | interictal | n/a | 10.2 | no input beyond normal variation | - | F4-C4_beta_alpha_ratio +2.8; F4-C4_kurtosis +2.5; F4-C4_hjorth_complexity -2.5 |
| 3/3 | chb08_24 | 45.1 | 3.73 | 0.72 | preictal-like | interictal | n/a | 10.4 | transient | spiky/transient | T7-FT9_kurtosis +9.9*; T8-P8-0_kurtosis +4.2*; P8-O2_kurtosis +3.3 |
| 2/3 | chb08_02 | 6.6 | 1.07 | 0.56 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | complexity,spiky/transient | F4-C4_kurtosis +12.6*; T7-FT9_kurtosis +12.0*; F8-T8_kurtosis +6.0* |
| 2/3 | chb08_10 | 4.6 | 0.53 | 0.56 | preictal-like | file start | 1.8 | 19.7 | transient | spiky/transient | FP1-F7_kurtosis +12.5*; FT10-T8_hjorth_activity +2.8; FP1-F7_hjorth_mobility +2.5 |
| 2/3 | chb08_10 | 57.5 | 0.67 | 0.71 | preictal-like | pre-onset 20-60 min | 0.9 | 20.6 | transient | complexity,spiky/transient | P8-O2_kurtosis +13.9*; F4-C4_hjorth_complexity -4.3*; FP1-F7_hjorth_complexity -4.1* |
| 2/3 | chb08_12 | 47.8 | 0.27 | 0.58 | preictal-like | pre-onset 20-60 min | 0.9 | 22.4 | transient | fast/EMG-like,spiky/transient | P8-O2_kurtosis +19.0*; F8-T8_kurtosis +7.3*; P8-O2_gamma_beta_ratio +4.2* |
| 2/3 | chb08_24 | 28.8 | 0.80 | 0.67 | preictal-like | interictal | n/a | 10.1 | transient | spiky/transient | F8-T8_kurtosis +25.5*; FP1-F7_hjorth_complexity -3.1; FP1-F7_theta_beta_ratio -2.8 |
| 2/3 | chb08_29 | 26.3 | 0.27 | 0.58 | preictal-like | interictal | n/a | 14.3 | no input beyond normal variation | - | T7-P7_kurtosis +2.2; F8-T8_kurtosis +2.1; FP1-F7_higuchi_fd -1.9 |
| 2/3 | chb08_29 | 44.3 | 0.40 | 0.59 | ictal-like | interictal | n/a | 14.6 | no input beyond normal variation | - | T7-FT9_hjorth_activity +2.9; F8-T8_kurtosis +2.8; FP1-F7_hjorth_complexity -2.5 |
| 1/3 | chb08_11 | 5.0 | 0.67 | 0.62 | preictal-like | pre-onset 20-60 min | 0.8 | 20.7 | file-level state | complexity,fast/EMG-like,spiky/transient | T8-P8-0_hjorth_complexity -8.9*; F4-C4_hjorth_complexity -7.8*; T7-FT9_kurtosis +6.9* |
| 1/3 | chb08_12 | 12.4 | 0.40 | 0.59 | ictal-like | post-seizure 10-60 min after offset | 1.5 | 21.8 | transient | spiky/transient | P8-O2_kurtosis +5.6*; F4-C4_hjorth_complexity +3.7; FT10-T8_kurtosis +3.4 |
| 1/3 | chb08_12 | 37.6 | 0.13 | 0.51 | preictal-like | post-seizure 10-60 min after offset | 1.1 | 22.2 | transient | spiky/transient | T7-P7_kurtosis +5.6*; FP1-F7_hjorth_mobility +3.7; FP1-F7_hjorth_complexity -3.6 |
| 1/3 | chb08_14 | 10.4 | 0.13 | 0.51 | preictal-like | post-seizure 10-60 min after offset | 7.4 | 23.8 | transient | spiky/transient | FP1-F7_kurtosis +19.3*; F8-T8_kurtosis +5.2*; F4-C4_hjorth_complexity -3.1 |
| 1/3 | chb08_14 | 20.0 | 0.27 | 0.58 | ictal-like | post-seizure 10-60 min after offset | 7.3 | 24.0 | transient | spiky/transient | T7-FT9_kurtosis +10.3*; F4-C4_kurtosis +4.8*; F4-C4_theta_alpha_ratio +3.5 |
| 1/3 | chb08_22 | 33.1 | 0.80 | 0.70 | ictal-like | post-seizure 10-60 min after offset | n/a | 8.2 | transient | amplitude,complexity | P8-O2_hjorth_activity +4.6*; P8-O2_higuchi_fd -4.3*; F4-C4_kurtosis +3.1 |
| 1/3 | chb08_24 | 15.0 | 0.40 | 0.64 | preictal-like | interictal | n/a | 9.9 | transient | spiky/transient | T8-P8-0_kurtosis +21.9*; P8-O2_kurtosis +12.1*; FT10-T8_kurtosis +6.5* |
| 1/3 | chb08_29 | 9.6 | 0.13 | 0.53 | preictal-like | interictal | n/a | 14.0 | transient | spiky/transient | P8-O2_kurtosis +7.7*; T7-FT9_kurtosis +5.6*; FT10-T8_kurtosis +4.0* |
| 1/3 | chb08_29 | 20.3 | 0.27 | 0.50 | preictal-like | interictal | n/a | 14.2 | transient | spiky/transient | T8-P8-0_kurtosis +6.4*; F8-T8_kurtosis +3.8; P8-O2_gamma_beta_ratio +3.2 |
| 1/3 | chb08_29 | 36.7 | 2.40 | 0.66 | preictal-like | interictal | n/a | 14.5 | transient | spiky/transient | T8-P8-0_kurtosis +5.8*; P8-O2_kurtosis +3.5; F4-C4_theta_alpha_ratio +2.9 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
