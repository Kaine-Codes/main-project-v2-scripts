# Threshold analysis — chb07

Run: `results/loso_chb07` · folds 3 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/3 | 3.0 | 0.20 ± 0.01 | 38 | n/a | 3.0 | 0.06 | 1,473 | 0 | 81,101 | 5,671 | 1.00 | 0.065 |
| 0.2 | 0.78 ± 0.19 | 2.3/3 | 0.7 | 1.06 ± 0.24 | 205 | 11.5 | 3.0 | 0.30 | 622 | 851 | 24,509 | 62,263 | 0.42 | 0.718 |
| 0.3 | 0.89 ± 0.19 | 2.7/3 | 0.0 | 0.96 ± 0.12 | 186 | 12.6 | 3.0 | 0.27 | 478 | 995 | 17,986 | 68,786 | 0.32 | 0.793 |
| 0.4 | 0.56 ± 0.19 | 1.7/3 | 0.0 | 0.73 ± 0.12 | 140 | 10.3 | 2.7 | 0.21 | 325 | 1,148 | 12,225 | 74,547 | 0.22 | 0.859 |
| **0.5** | **0.44 ± 0.19** | 1.3/3 | 0.0 | **0.63 ± 0.14** | 122 | 14.5 | 2.7 | 0.19 | 239 | 1,234 | 7,761 | 79,011 | 0.16 | 0.911 |
| 0.6 | 0.22 ± 0.19 | 0.7/3 | 0.0 | 0.55 ± 0.13 | 106 | 15.6 | 2.7 | 0.17 | 178 | 1,295 | 5,054 | 81,718 | 0.12 | 0.942 |
| 0.7 | 0.22 ± 0.19 | 0.7/3 | 0.0 | 0.41 ± 0.06 | 79 | 19.7 | 2.7 | 0.13 | 106 | 1,367 | 3,293 | 83,479 | 0.07 | 0.962 |
| 0.8 | 0.00 ± 0.00 | 0.0/3 | 0.0 | 0.25 ± 0.02 | 48 | n/a | 2.7 | 0.08 | 46 | 1,427 | 2,242 | 84,530 | 0.03 | 0.974 |
| 0.9 | 0.00 ± 0.00 | 0.0/3 | 0.0 | 0.11 ± 0.02 | 21 | n/a | 2.3 | 0.04 | 34 | 1,439 | 1,713 | 85,059 | 0.02 | 0.980 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb07_12 @ 4920 s | 0/3 | 3/3 (5′) | 2/3 (7′) | 1/3 (0′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb07_13 @ 3285 s | 0/3 | 1/3 (10′) | 3/3 (10′) | 3/3 (12′) | 3/3 (15′) | 2/3 (16′) | 2/3 (20′) | 0/3 | 0/3 |
| chb07_19 @ 13688 s | 0/3 | 3/3 (19′) | 3/3 (19′) | 1/3 (20′) | 1/3 (20′) | 0/3 | 0/3 | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 76,592 (88%) | 5,501 (6%) | 2,579 (3%) | 2,781 (3%) | 87,453 |
| **Preictal** | 515 (85%) | 53 (9%) | 1 (0%) | 37 (6%) | 606 |
| **Ictal** | 75 (40%) | 6 (3%) | 70 (38%) | 35 (19%) | 186 |
| **Postictal** | 229 (40%) | 8 (1%) | 12 (2%) | 324 (57%) | 573 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 79,926 (91%) | 5,509 (6%) | 2,591 (3%) | 88,026 |
| **Preictal** | 552 (91%) | 53 (9%) | 1 (0%) | 606 |
| **Ictal** | 110 (59%) | 6 (3%) | 70 (38%) | 186 |

Macro-F1 per seed — 4-class: 42: 0.309, 123: 0.293, 2026: 0.299 · 3-class: 42: 0.364, 123: 0.323, 2026: 0.357

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 25,817 (89%) | 1,966 (7%) | 371 (1%) | 997 (3%) | 29,151 |
| **Preictal** | 165 (82%) | 24 (12%) | 0 (0%) | 13 (6%) | 202 |
| **Ictal** | 26 (42%) | 1 (2%) | 27 (44%) | 8 (13%) | 62 |
| **Postictal** | 72 (38%) | 4 (2%) | 7 (4%) | 108 (57%) | 191 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 25,300 (87%) | 1,273 (4%) | 1,912 (7%) | 666 (2%) | 29,151 |
| **Preictal** | 179 (89%) | 4 (2%) | 1 (0%) | 18 (9%) | 202 |
| **Ictal** | 22 (35%) | 0 (0%) | 24 (39%) | 16 (26%) | 62 |
| **Postictal** | 77 (40%) | 2 (1%) | 3 (2%) | 109 (57%) | 191 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 25,475 (87%) | 2,262 (8%) | 296 (1%) | 1,118 (4%) | 29,151 |
| **Preictal** | 171 (85%) | 25 (12%) | 0 (0%) | 6 (3%) | 202 |
| **Ictal** | 27 (44%) | 5 (8%) | 19 (31%) | 11 (18%) | 62 |
| **Postictal** | 80 (42%) | 2 (1%) | 2 (1%) | 107 (56%) | 191 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 239 | FN 1,234 |
| normal (outside every exclusion zone) | FP 7,761 | TN 79,011 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

122 counted false alarms over 3 seeds (40.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 95 (78%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 25 (20%) |
| short: ≤ 2 decisions (≤ 16 s) | 49 (40%) |
| still ON at the end of the file | 2 (2%) |
| category: interictal (> 60 min from any seizure) | 98 (80%) |
| category: file start (<= 5 min after the first decision) | 13 (11%) |
| category: pre-onset 20-60 min (just outside the warning window) | 6 (5%) |
| category: post-seizure 10-60 min after offset | 3 (2%) |
| category: file end (last 2 min) | 2 (2%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 6,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 107 (88%) | 91% | 71% |
| file-level state (the whole file differs from the fold) | 4 (3%) | 9% | 8% |
| no input beyond normal variation | 11 (9%) | 0% | 21% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 25 (20%) | 27% | 5% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 3 (2%) | 0% | 12% |
| flag: slowing (an input of that kind rises, \|z\| ≥ 4) | 2 (2%) | 0% | 0% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 100 (82%) | 100% | 65% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 3 (IQR 2–5); warnings that hit median 3 (IQR 2–8).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.44 | 0.63 |
| 2 | 0.33 | 0.64 |
| 3 | 0.22 | 0.57 |
| 4 | 0.22 | 0.49 |
| 5 | 0.22 | 0.46 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 8 | 35.4 | 0.23 |
| 04-08 | 3 | 35.4 | 0.08 |
| 08-12 | 29 | 32.8 | 0.89 |
| 12-16 | 27 | 21.5 | 1.25 |
| 16-20 | 26 | 32.5 | 0.80 |
| 20-24 | 29 | 35.3 | 0.82 |

**Files with most false alarms**: chb07_01 15, chb07_02 15, chb07_05 14, chb07_08 13, chb07_12 12, chb07_09 12, chb07_14 9, chb07_10 8

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T8-P8-0_kurtosis | 9.48 | 0.45 | 4.42 | 0.36 | 0.302 |
| P8-O2_kurtosis | 7.83 | 0.41 | 2.19 | 0.18 | 0.241 |
| T7-P7_kurtosis | 7.27 | 0.52 | 9.30 | 0.82 | 0.252 |
| FT10-T8_kurtosis | 6.01 | 0.30 | 1.80 | 0.18 | 0.255 |
| T7-FT9_kurtosis | 5.74 | 0.36 | 9.50 | 0.55 | 0.217 |
| F4-C4_kurtosis | 5.55 | 0.32 | 2.36 | 0.27 | 0.176 |
| F8-T8_kurtosis | 2.46 | 0.21 | 2.00 | 0.09 | 0.138 |
| FP1-F7_kurtosis | 2.34 | 0.16 | 3.24 | 0.18 | 0.114 |
| T7-P7_hjorth_activity | 1.98 | 0.19 | 2.90 | 0.27 | 0.036 |
| T7-FT9_hjorth_activity | 1.67 | 0.11 | 2.62 | 0.18 | 0.012 |
| P8-O2_hjorth_activity | 1.54 | 0.11 | 1.88 | 0.00 | 0.024 |
| P8-O2_beta_alpha_ratio | 1.30 | 0.00 | 2.59 | 0.00 | 0.000 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 78% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- Flag **amplitude** at 20% of false alarms vs 5% of random normal moments. Amplitude → artefact or high-voltage activity; fast/EMG-like → muscle; slowing → drowsiness/sleep; spiky → transients; complexity → irregular signal. Check the raw EEG.
- False-alarm rate depends on time of day (highest 12-16 h: 1.25/h, lowest 04-08 h: 0.08/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.22 @ 0.57 FA/h vs 0.44 @ 0.63 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb07_01 | 12.8 | 0.53 | 0.73 | preictal-like | interictal | 40.0 | 17.2 | transient | spiky/transient | F4-C4_kurtosis +5.4*; F8-T8_kurtosis +4.9*; T7-FT9_kurtosis +3.3 |
| 3/3 | chb07_01 | 34.3 | 4.53 | 0.90 | preictal-like | interictal | 39.6 | 17.6 | transient | spiky/transient | P8-O2_kurtosis +5.2*; F4-C4_kurtosis +3.4; FP1-F7_kurtosis +3.3 |
| 3/3 | chb07_01 | 58.2 | 0.40 | 0.55 | preictal-like | interictal | 39.2 | 17.9 | transient | spiky/transient | T7-P7_kurtosis +4.1*; F8-T8_kurtosis +3.9; F4-C4_kurtosis +3.2 |
| 3/3 | chb07_01 | 87.8 | 0.27 | 0.55 | preictal-like | interictal | 38.7 | 18.4 | transient | spiky/transient | T8-P8-0_kurtosis +6.4*; FP1-F7_kurtosis +2.5; FT10-T8_kurtosis +2.2 |
| 3/3 | chb07_01 | 111.2 | 0.40 | 0.51 | preictal-like | interictal | 38.3 | 18.8 | transient | - | FP1-F7_kurtosis +2.7; F4-C4_theta_alpha_ratio -2.6; FT10-T8_gamma_beta_ratio +2.6 |
| 3/3 | chb07_01 | 143.6 | 0.27 | 0.52 | preictal-like | interictal | 37.8 | 19.4 | transient | spiky/transient | T7-P7_kurtosis +16.0*; T8-P8-0_kurtosis +6.5*; T7-FT9_kurtosis +5.0* |
| 3/3 | chb07_01 | 167.0 | 0.67 | 0.62 | preictal-like | interictal | 37.4 | 19.8 | transient | spiky/transient | F4-C4_kurtosis +8.5*; FT10-T8_gamma_beta_ratio +2.0; T8-P8-0_beta_alpha_ratio +1.9 |
| 3/3 | chb07_01 | 238.4 | 1.87 | 0.79 | preictal-like | file end | 36.2 | 20.9 | transient | spiky/transient | P8-O2_kurtosis +12.7*; T7-P7_kurtosis +2.2; FP1-F7_beta_alpha_ratio +2.2 |
| 3/3 | chb07_01 | 239.6 | 0.53 | 0.69 | preictal-like | file end | 36.2 | 21.0 | transient | spiky/transient | FT10-T8_kurtosis +11.8*; T8-P8-0_kurtosis +10.8*; P8-O2_kurtosis +7.2* |
| 3/3 | chb07_02 | 18.0 | 0.13 | 0.52 | preictal-like | interictal | 35.8 | 21.3 | transient | spiky/transient | F8-T8_kurtosis +5.7*; T7-P7_kurtosis +4.5*; T7-FT9_kurtosis +2.7 |
| 3/3 | chb07_02 | 53.5 | 0.53 | 0.59 | preictal-like | interictal | 35.2 | 21.9 | no input beyond normal variation | - | P8-O2_kurtosis +3.0; F4-C4_kurtosis +2.1; FP1-F7_kurtosis +1.9 |
| 3/3 | chb07_02 | 66.7 | 0.40 | 0.51 | preictal-like | interictal | 35.0 | 22.1 | transient | spiky/transient | FT10-T8_kurtosis +13.1*; T7-P7_kurtosis +2.5; F8-T8_theta_alpha_ratio +2.3 |
| 3/3 | chb07_02 | 111.2 | 0.40 | 0.52 | preictal-like | interictal | 34.3 | 22.9 | transient | spiky/transient | T8-P8-0_kurtosis +4.5*; FT10-T8_kurtosis +4.3*; F4-C4_beta_alpha_ratio +1.7 |
| 3/3 | chb07_04 | 232.0 | 1.87 | 1.00 | ictal-like | interictal | 24.3 | 8.9 | transient | spiky/transient | P8-O2_kurtosis +17.5*; F8-T8_kurtosis +7.5*; FP1-F7_kurtosis +5.0* |
| 3/3 | chb07_05 | 140.2 | 0.53 | 0.59 | ictal-like | interictal | 21.8 | 11.3 | transient | amplitude,spiky/transient | F4-C4_kurtosis +11.4*; T7-P7_hjorth_activity +4.2*; P8-O2_hjorth_activity +3.6 |
| 3/3 | chb07_05 | 141.1 | 1.87 | 1.00 | ictal-like | interictal | 21.8 | 11.4 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +43.6*; F4-C4_kurtosis +7.6*; T7-P7_kurtosis +6.1* |
| 3/3 | chb07_05 | 179.9 | 0.13 | 0.51 | ictal-like | interictal | 21.1 | 12.0 | transient | spiky/transient | T7-P7_kurtosis +5.6*; P8-O2_kurtosis +5.4*; T7-FT9_kurtosis +2.9 |
| 3/3 | chb07_05 | 198.3 | 0.13 | 0.56 | preictal-like | interictal | 20.8 | 12.3 | transient | spiky/transient | T7-FT9_kurtosis +6.5*; F8-T8_kurtosis +5.7*; F4-C4_kurtosis +5.3* |
| 3/3 | chb07_05 | 225.4 | 0.27 | 0.53 | preictal-like | interictal | 20.4 | 12.8 | transient | - | T8-P8-0_kurtosis +2.1; FP1-F7_kurtosis +2.0; F8-T8_kurtosis +2.0 |
| 3/3 | chb07_06 | 23.6 | 0.13 | 0.65 | ictal-like | interictal | 19.7 | 13.4 | transient | spiky/transient | T8-P8-0_kurtosis +19.8*; T7-P7_kurtosis +13.3*; P8-O2_kurtosis +9.9* |
| 3/3 | chb07_08 | 30.3 | 0.53 | 0.54 | preictal-like | interictal | 16.9 | 16.3 | transient | spiky/transient | P8-O2_kurtosis +5.5*; T7-P7_kurtosis +4.0; T8-P8-0_kurtosis +2.6 |
| 3/3 | chb07_08 | 156.2 | 0.27 | 0.56 | preictal-like | interictal | 14.8 | 18.4 | transient | spiky/transient | P8-O2_kurtosis +69.1*; T7-P7_kurtosis +27.7*; T8-P8-0_kurtosis +15.8* |
| 3/3 | chb07_08 | 205.8 | 0.27 | 0.50 | preictal-like | interictal | 13.9 | 19.2 | transient | spiky/transient | P8-O2_kurtosis +44.9*; T8-P8-0_kurtosis +6.7*; T7-P7_kurtosis +6.2* |
| 3/3 | chb07_09 | 93.1 | 0.13 | 0.53 | preictal-like | interictal | 11.8 | 21.3 | transient | spiky/transient | F8-T8_kurtosis +8.4*; T7-P7_kurtosis +7.2*; FT10-T8_kurtosis +6.7* |
| 3/3 | chb07_12 | 170.2 | 0.27 | 0.52 | preictal-like | interictal | 2.1 | 10.6 | transient | spiky/transient | F4-C4_kurtosis +7.4*; F8-T8_kurtosis +5.5*; FP1-F7_kurtosis +4.6* |
| 3/3 | chb07_12 | 181.9 | 0.67 | 0.64 | preictal-like | interictal | 1.9 | 10.8 | transient | spiky/transient | F8-T8_kurtosis +5.5*; P8-O2_kurtosis +4.7*; T7-FT9_kurtosis +4.2* |
| 3/3 | chb07_13 | 4.2 | 4.67 | 0.73 | preictal-like | pre-onset 20-60 min | 0.8 | 11.8 | transient | spiky/transient | T7-P7_kurtosis +11.3*; T7-FT9_kurtosis +10.5*; F8-T8_kurtosis +3.6 |
| 3/3 | chb07_13 | 5.8 | 3.07 | 0.78 | preictal-like | pre-onset 20-60 min | 0.8 | 11.9 | transient | spiky/transient | T7-P7_kurtosis +34.2*; T7-FT9_kurtosis +25.3*; FT10-T8_kurtosis +18.8* |
| 3/3 | chb07_14 | 80.6 | 1.47 | 1.00 | ictal-like | interictal | 21.9 | 14.2 | transient | amplitude,complexity,spiky/transient | F4-C4_kurtosis +17.9*; P8-O2_kurtosis +12.6*; T7-P7_kurtosis +10.8* |
| 3/3 | chb07_14 | 147.6 | 0.27 | 0.51 | preictal-like | interictal | 20.7 | 15.3 | transient | amplitude,spiky/transient | T7-P7_kurtosis +15.8*; P8-O2_kurtosis +12.7*; T7-FT9_kurtosis +9.8* |
| 2/3 | chb07_01 | 8.6 | 0.27 | 0.62 | ictal-like | file start | 40.0 | 17.1 | transient | amplitude,complexity,slowing,spiky/transient | T8-P8-0_kurtosis +105.6*; P8-O2_kurtosis +90.8*; F4-C4_kurtosis +45.1* |
| 2/3 | chb07_01 | 25.5 | 1.33 | 0.60 | preictal-like | interictal | 39.7 | 17.4 | no input beyond normal variation | - | FP1-F7_kurtosis +2.4; T7-FT9_kurtosis +2.3; P8-O2_kurtosis +2.1 |
| 2/3 | chb07_01 | 227.2 | 0.80 | 0.63 | preictal-like | interictal | 36.4 | 20.8 | no input beyond normal variation | - | F4-C4_theta_alpha_ratio -2.3; F8-T8_theta_beta_ratio -1.9; FP1-F7_beta_alpha_ratio +1.8 |
| 2/3 | chb07_02 | 4.8 | 10.27 | 0.85 | preictal-like | file start | 36.1 | 21.1 | no input beyond normal variation | - | FP1-F7_kurtosis +2.7; T8-P8-0_kurtosis +2.6; F4-C4_kurtosis +2.5 |
| 2/3 | chb07_02 | 5.6 | 0.40 | 0.52 | preictal-like | file start | 36.0 | 21.1 | transient | - | P8-O2_kurtosis +3.9; FT10-T8_beta_alpha_ratio +2.7; FP1-F7_kurtosis +2.3 |
| 2/3 | chb07_02 | 49.4 | 2.00 | 0.64 | preictal-like | interictal | 35.3 | 21.8 | transient | - | T7-P7_kurtosis +3.8; FP1-F7_kurtosis +2.6; F8-T8_kurtosis +2.4 |
| 2/3 | chb07_02 | 62.0 | 0.67 | 0.68 | preictal-like | interictal | 35.1 | 22.0 | no input beyond normal variation | - | FP1-F7_kurtosis +3.4; F4-C4_kurtosis +1.8; T7-FT9_beta_alpha_ratio +1.8 |
| 2/3 | chb07_02 | 86.2 | 0.67 | 0.65 | preictal-like | interictal | 34.7 | 22.4 | transient | - | FP1-F7_kurtosis +3.9; F8-T8_kurtosis +3.8; F4-C4_kurtosis +2.5 |
| 2/3 | chb07_02 | 121.8 | 0.27 | 0.51 | preictal-like | interictal | 34.1 | 23.0 | transient | spiky/transient | T8-P8-0_kurtosis +4.0*; P8-O2_kurtosis +2.4; P8-O2_gamma_beta_ratio -2.3 |
| 2/3 | chb07_04 | 188.7 | 0.40 | 0.69 | preictal-like | interictal | 25.0 | 8.2 | no input beyond normal variation | - | F8-T8_kurtosis +3.5; FT10-T8_kurtosis +3.5; T8-P8-0_kurtosis +3.5 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
