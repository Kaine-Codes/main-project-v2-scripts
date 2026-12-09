# Threshold analysis — chb09

Run: `results/loso_chb09` · folds 3 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/4 | 4.0 | 0.20 ± 0.04 | 39 | n/a | 4.0 | 0.06 | 1,902 | 0 | 73,899 | 13,320 | 1.00 | 0.153 |
| 0.2 | 0.33 ± 0.14 | 1.3/4 | 0.3 | 1.08 ± 0.18 | 209 | 12.8 | 4.0 | 0.30 | 632 | 1,270 | 23,670 | 63,549 | 0.33 | 0.729 |
| 0.3 | 0.25 ± 0.25 | 1.0/4 | 0.7 | 0.97 ± 0.23 | 188 | 15.4 | 4.0 | 0.28 | 452 | 1,450 | 12,311 | 74,908 | 0.24 | 0.859 |
| 0.4 | 0.42 ± 0.14 | 1.7/4 | 0.0 | 0.74 ± 0.05 | 143 | 13.6 | 4.0 | 0.22 | 315 | 1,587 | 5,558 | 81,661 | 0.17 | 0.936 |
| **0.5** | **0.33 ± 0.14** | 1.3/4 | 0.0 | **0.50 ± 0.10** | 96 | 12.5 | 4.0 | 0.15 | 213 | 1,689 | 2,125 | 85,094 | 0.11 | 0.976 |
| 0.6 | 0.33 ± 0.14 | 1.3/4 | 0.0 | 0.27 ± 0.06 | 53 | 12.0 | 4.0 | 0.09 | 114 | 1,788 | 1,084 | 86,135 | 0.06 | 0.988 |
| 0.7 | 0.00 ± 0.00 | 0.0/4 | 0.0 | 0.12 ± 0.03 | 23 | n/a | 4.0 | 0.04 | 72 | 1,830 | 764 | 86,455 | 0.04 | 0.991 |
| 0.8 | 0.00 ± 0.00 | 0.0/4 | 0.0 | 0.08 ± 0.02 | 16 | n/a | 4.0 | 0.03 | 68 | 1,834 | 382 | 86,837 | 0.04 | 0.996 |
| 0.9 | 0.00 ± 0.00 | 0.0/4 | 0.0 | 0.09 ± 0.03 | 17 | n/a | 4.0 | 0.03 | 64 | 1,838 | 191 | 87,028 | 0.03 | 0.998 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb09_06 @ 12231 s | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb09_08 @ 2951 s | 0/3 | 2/3 (15′) | 2/3 (16′) | 3/3 (12′) | 3/3 (12′) | 3/3 (11′) | 0/3 | 0/3 | 0/3 |
| chb09_08 @ 9196 s | 0/3 | 2/3 (13′) | 1/3 (18′) | 2/3 (17′) | 1/3 (16′) | 1/3 (18′) | 0/3 | 0/3 | 0/3 |
| chb09_19 @ 5299 s | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 73,992 (84%) | 3,030 (3%) | 480 (1%) | 10,617 (12%) | 88,119 |
| **Preictal** | 670 (83%) | 40 (5%) | 0 (0%) | 100 (12%) | 810 |
| **Ictal** | 85 (44%) | 2 (1%) | 90 (46%) | 18 (9%) | 195 |
| **Postictal** | 92 (11%) | 5 (1%) | 1 (0%) | 703 (88%) | 801 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 85,404 (96%) | 3,035 (3%) | 481 (1%) | 88,920 |
| **Preictal** | 770 (95%) | 40 (5%) | 0 (0%) | 810 |
| **Ictal** | 103 (53%) | 2 (1%) | 90 (46%) | 195 |

Macro-F1 per seed — 4-class: 42: 0.341, 123: 0.298, 2026: 0.329 · 3-class: 42: 0.420, 123: 0.408, 2026: 0.404

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 26,163 (89%) | 418 (1%) | 162 (1%) | 2,630 (9%) | 29,373 |
| **Preictal** | 235 (87%) | 10 (4%) | 0 (0%) | 25 (9%) | 270 |
| **Ictal** | 30 (46%) | 0 (0%) | 32 (49%) | 3 (5%) | 65 |
| **Postictal** | 31 (12%) | 0 (0%) | 0 (0%) | 236 (88%) | 267 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 22,902 (78%) | 868 (3%) | 168 (1%) | 5,435 (19%) | 29,373 |
| **Preictal** | 230 (85%) | 11 (4%) | 0 (0%) | 29 (11%) | 270 |
| **Ictal** | 28 (43%) | 0 (0%) | 30 (46%) | 7 (11%) | 65 |
| **Postictal** | 39 (15%) | 1 (0%) | 1 (0%) | 226 (85%) | 267 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 24,927 (85%) | 1,744 (6%) | 150 (1%) | 2,552 (9%) | 29,373 |
| **Preictal** | 205 (76%) | 19 (7%) | 0 (0%) | 46 (17%) | 270 |
| **Ictal** | 27 (42%) | 2 (3%) | 28 (43%) | 8 (12%) | 65 |
| **Postictal** | 22 (8%) | 4 (1%) | 0 (0%) | 241 (90%) | 267 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 213 | FN 1,689 |
| normal (outside every exclusion zone) | FP 2,125 | TN 85,094 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

96 counted false alarms over 3 seeds (32.0 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 48 (50%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 21 (22%) |
| short: ≤ 2 decisions (≤ 16 s) | 42 (44%) |
| still ON at the end of the file | 0 (0%) |
| category: interictal (> 60 min from any seizure) | 85 (89%) |
| category: file start (<= 5 min after the first decision) | 5 (5%) |
| category: post-seizure 10-60 min after offset | 3 (3%) |
| category: pre-onset 20-60 min (just outside the warning window) | 2 (2%) |
| category: file end (last 2 min) | 1 (1%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 6,000 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 73 (76%) | 85% | 59% |
| file-level state (the whole file differs from the fold) | 10 (10%) | 0% | 16% |
| no input beyond normal variation | 13 (14%) | 15% | 25% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 25 (26%) | 0% | 12% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 3 (3%) | 0% | 5% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 3 (3%) | 0% | 4% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 70 (73%) | 85% | 56% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 3 (IQR 2–4); warnings that hit median 5 (IQR 3–9).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.33 | 0.50 |
| 2 | 0.25 | 0.41 |
| 3 | 0.25 | 0.29 |
| 4 | 0.25 | 0.17 |
| 5 | 0.25 | 0.13 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 11 | 35.0 | 0.31 |
| 04-08 | 11 | 35.3 | 0.31 |
| 08-12 | 21 | 35.0 | 0.60 |
| 12-16 | 13 | 27.0 | 0.48 |
| 16-20 | 19 | 29.4 | 0.65 |
| 20-24 | 21 | 32.2 | 0.65 |

**Files with most false alarms**: chb09_13 19, chb09_02 11, chb09_05 9, chb09_10 9, chb09_12 9, chb09_09 8, chb09_08 6, chb09_18 6

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T8-P8-0_kurtosis | 15.09 | 0.28 | 0.69 | 0.15 | 0.140 |
| FT10-T8_kurtosis | 13.55 | 0.38 | 10.54 | 0.23 | 0.133 |
| F8-T8_kurtosis | 10.61 | 0.26 | 3.45 | 0.08 | 0.105 |
| P8-O2_kurtosis | 4.98 | 0.20 | 2.60 | 0.15 | 0.134 |
| T7-FT9_kurtosis | 4.66 | 0.39 | 3.49 | 0.31 | 0.155 |
| T7-P7_kurtosis | 4.43 | 0.36 | 4.36 | 0.54 | 0.166 |
| F4-C4_kurtosis | 3.60 | 0.19 | -0.23 | 0.00 | 0.121 |
| FP1-F7_kurtosis | 3.44 | 0.34 | 4.53 | 0.54 | 0.233 |
| FT10-T8_hjorth_activity | 1.20 | 0.21 | -0.07 | 0.00 | 0.009 |
| P8-O2_hjorth_activity | 1.13 | 0.16 | -0.70 | 0.00 | 0.110 |
| T8-P8-0_hjorth_activity | 1.10 | 0.17 | -0.48 | 0.00 | 0.006 |
| T7-FT9_hjorth_activity | 0.89 | 0.10 | 0.28 | 0.00 | 0.011 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 50% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 20-24 h: 0.65/h, lowest 04-08 h: 0.31/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.25 @ 0.29 FA/h vs 0.33 @ 0.50 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb09_02 | 40.8 | 0.27 | 0.67 | ictal-like | interictal | 18.8 | 20.9 | transient | spiky/transient | FT10-T8_kurtosis +50.9*; T8-P8-0_kurtosis +50.5*; F8-T8_kurtosis +29.3* |
| 3/3 | chb09_02 | 42.2 | 1.07 | 1.00 | ictal-like | interictal | 18.8 | 20.9 | transient | amplitude,complexity,spiky/transient | T8-P8-0_kurtosis +109.9*; FT10-T8_kurtosis +104.7*; F8-T8_kurtosis +77.5* |
| 3/3 | chb09_02 | 101.9 | 0.40 | 0.90 | ictal-like | interictal | 17.8 | 21.9 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +49.8*; FT10-T8_kurtosis +45.7*; F8-T8_kurtosis +39.2* |
| 3/3 | chb09_02 | 168.3 | 0.27 | 0.67 | ictal-like | interictal | 16.7 | 23.1 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +16.8*; FT10-T8_kurtosis +14.7*; F8-T8_kurtosis +13.5* |
| 3/3 | chb09_05 | 34.2 | 1.60 | 1.00 | ictal-like | interictal | 6.8 | 8.9 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +207.6*; FT10-T8_kurtosis +206.5*; F8-T8_kurtosis +158.7* |
| 3/3 | chb09_05 | 107.1 | 0.27 | 0.66 | ictal-like | interictal | 5.6 | 10.1 | transient | amplitude,spiky/transient | F4-C4_kurtosis +80.7*; T8-P8-0_kurtosis +21.8*; FT10-T8_kurtosis +12.9* |
| 3/3 | chb09_06 | 5.4 | 0.67 | 0.72 | preictal-like | file start | 3.3 | 12.4 | transient | amplitude,spiky/transient | F4-C4_kurtosis +20.5*; P8-O2_kurtosis +11.2*; T7-P7_kurtosis +7.8* |
| 3/3 | chb09_06 | 26.7 | 0.40 | 1.00 | ictal-like | interictal | 3.0 | 12.8 | transient | amplitude,complexity,spiky/transient | P8-O2_kurtosis +200.7*; T8-P8-0_kurtosis +138.6*; T7-P7_kurtosis +102.9* |
| 3/3 | chb09_11 | 71.1 | 1.20 | 0.99 | ictal-like | interictal | 28.5 | 9.6 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +11.2*; FP1-F7_kurtosis +9.2*; P8-O2_hjorth_activity +5.1* |
| 3/3 | chb09_13 | 14.4 | 0.27 | 0.57 | preictal-like | interictal | 21.4 | 16.6 | file-level state | spiky/transient | FP1-F7_kurtosis +6.8*; P8-O2_kurtosis +3.4; FT10-T8_kurtosis +3.1 |
| 3/3 | chb09_13 | 62.0 | 0.27 | 0.51 | preictal-like | interictal | 20.6 | 17.4 | transient | spiky/transient | T7-P7_kurtosis +4.6*; T7-FT9_kurtosis +4.0*; T7-P7_beta_alpha_ratio +2.6 |
| 3/3 | chb09_13 | 63.9 | 0.27 | 0.55 | preictal-like | interictal | 20.6 | 17.4 | file-level state | spiky/transient | FP1-F7_kurtosis +4.9*; T7-P7_kurtosis +2.4; T7-FT9_gamma_beta_ratio -2.2 |
| 3/3 | chb09_16 | 29.2 | 0.27 | 0.54 | preictal-like | interictal | 9.1 | 5.0 | no input beyond normal variation | - | FP1-F7_theta_alpha_ratio -3.2; T7-FT9_kurtosis +3.1; F4-C4_theta_beta_ratio -2.8 |
| 3/3 | chb09_18 | 161.4 | 0.53 | 0.51 | preictal-like | interictal | 2.8 | 11.3 | transient | spiky/transient | FT10-T8_kurtosis +11.6*; T8-P8-0_kurtosis +9.8*; T7-P7_kurtosis +3.2 |
| 2/3 | chb09_05 | 103.9 | 0.27 | 0.52 | ictal-like | interictal | 5.7 | 10.1 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +6.1*; P8-O2_hjorth_activity +4.9*; FT10-T8_theta_alpha_ratio -4.9* |
| 2/3 | chb09_05 | 210.3 | 0.27 | 0.53 | ictal-like | interictal | 3.9 | 11.9 | file-level state | amplitude,fast/EMG-like | P8-O2_hjorth_activity +6.4*; P8-O2_beta_alpha_ratio +4.8*; F4-C4_zero_crossing_rate +4.4* |
| 2/3 | chb09_09 | 194.6 | 0.13 | 0.51 | preictal-like | interictal | 34.4 | 3.6 | transient | spiky/transient | T7-P7_kurtosis +14.6*; T7-FT9_kurtosis +11.7*; P8-O2_gamma_beta_ratio -1.9 |
| 2/3 | chb09_09 | 206.0 | 0.80 | 0.59 | preictal-like | interictal | 34.2 | 3.8 | no input beyond normal variation | - | T8-P8-0_theta_alpha_ratio +2.5; FP1-F7_kurtosis +2.3; FT10-T8_kurtosis +2.0 |
| 2/3 | chb09_11 | 67.1 | 0.27 | 0.52 | preictal-like | interictal | 28.6 | 9.5 | transient | spiky/transient | FT10-T8_kurtosis +6.1*; T7-FT9_kurtosis +4.9*; T7-P7_kurtosis +4.1* |
| 2/3 | chb09_12 | 107.2 | 0.27 | 0.51 | preictal-like | interictal | 23.9 | 14.2 | no input beyond normal variation | - | FT10-T8_kurtosis +3.0; FP1-F7_kurtosis +2.7; T7-P7_kurtosis +2.4 |
| 2/3 | chb09_12 | 169.4 | 0.13 | 0.50 | preictal-like | interictal | 22.9 | 15.2 | transient | spiky/transient | FP1-F7_kurtosis +30.0*; T7-FT9_kurtosis +7.8*; T7-P7_kurtosis +5.8* |
| 2/3 | chb09_12 | 180.8 | 0.27 | 0.51 | preictal-like | interictal | 22.7 | 15.4 | transient | spiky/transient | P8-O2_kurtosis +6.2*; T7-FT9_kurtosis +4.9*; F8-T8_kurtosis +3.8 |
| 2/3 | chb09_12 | 237.9 | 0.40 | 0.51 | preictal-like | file end | 21.7 | 16.3 | no input beyond normal variation | - | T8-P8-0_kurtosis +2.5; T7-FT9_kurtosis +1.7; P8-O2_theta_beta_ratio +1.5 |
| 2/3 | chb09_13 | 8.2 | 0.80 | 0.63 | preictal-like | file start | 21.5 | 16.5 | transient | spiky/transient | T7-FT9_kurtosis +10.6*; FP1-F7_kurtosis +8.8*; P8-O2_kurtosis +3.9 |
| 2/3 | chb09_13 | 82.2 | 0.27 | 0.66 | preictal-like | interictal | 20.3 | 17.8 | transient | spiky/transient | T7-P7_kurtosis +6.3*; P8-O2_kurtosis +4.0; FP1-F7_kurtosis +3.9 |
| 2/3 | chb09_13 | 98.7 | 0.40 | 0.53 | preictal-like | interictal | 20.0 | 18.0 | transient | spiky/transient | P8-O2_kurtosis +27.4*; T7-FT9_kurtosis +18.4*; FT10-T8_kurtosis +15.2* |
| 2/3 | chb09_13 | 101.9 | 0.40 | 0.55 | preictal-like | interictal | 20.0 | 18.1 | transient | spiky/transient | T7-FT9_kurtosis +7.3*; FP1-F7_kurtosis +7.2*; T7-P7_kurtosis +3.1 |
| 2/3 | chb09_13 | 167.2 | 0.27 | 0.51 | preictal-like | interictal | 18.9 | 19.2 | transient | spiky/transient | FP1-F7_kurtosis +5.2*; F8-T8_kurtosis +5.0*; T7-P7_kurtosis +3.9 |
| 2/3 | chb09_13 | 214.0 | 0.13 | 0.56 | preictal-like | interictal | 18.1 | 19.9 | transient | spiky/transient | P8-O2_kurtosis +7.9*; FP1-F7_kurtosis +5.7*; T8-P8-0_kurtosis +2.2 |
| 2/3 | chb09_14 | 119.2 | 0.13 | 0.50 | preictal-like | interictal | 15.7 | 22.4 | transient | spiky/transient | T7-P7_kurtosis +37.6*; T7-FT9_kurtosis +33.7*; FT10-T8_kurtosis +12.0* |
| 2/3 | chb09_14 | 138.6 | 0.40 | 0.55 | preictal-like | interictal | 15.3 | 22.7 | transient | spiky/transient | P8-O2_kurtosis +15.8*; FT10-T8_kurtosis +4.9*; T7-P7_kurtosis +4.6* |
| 2/3 | chb09_18 | 179.0 | 0.13 | 0.53 | preictal-like | interictal | 2.5 | 11.6 | file-level state | spiky/transient | FP1-F7_kurtosis +4.2*; T7-P7_kurtosis +4.0; T7-P7_theta_beta_ratio -3.6 |
| 1/3 | chb09_02 | 55.4 | 0.40 | 0.89 | ictal-like | interictal | 18.6 | 21.2 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +16.5*; FT10-T8_kurtosis +13.4*; F8-T8_kurtosis +11.5* |
| 1/3 | chb09_02 | 66.3 | 0.27 | 0.68 | ictal-like | interictal | 18.4 | 21.4 | transient | amplitude,spiky/transient | FT10-T8_kurtosis +49.0*; T8-P8-0_kurtosis +43.8*; F8-T8_kurtosis +42.3* |
| 1/3 | chb09_05 | 166.2 | 0.53 | 0.57 | preictal-like | interictal | 4.6 | 11.1 | file-level state | amplitude,fast/EMG-like | P8-O2_hjorth_activity +6.4*; P8-O2_gamma_beta_ratio +4.9*; F4-C4_zero_crossing_rate +4.4* |
| 1/3 | chb09_05 | 181.0 | 0.27 | 0.51 | preictal-like | interictal | 4.4 | 11.4 | file-level state | amplitude,fast/EMG-like | P8-O2_hjorth_activity +6.5*; P8-O2_gamma_beta_ratio +4.7*; F4-C4_zero_crossing_rate +4.5* |
| 1/3 | chb09_06 | 113.0 | 0.40 | 0.68 | preictal-like | interictal | 1.5 | 14.2 | transient | spiky/transient | FT10-T8_kurtosis +59.1*; F8-T8_kurtosis +6.3*; FP1-F7_kurtosis +6.0* |
| 1/3 | chb09_08 | 9.6 | 0.27 | 0.52 | preictal-like | pre-onset 20-60 min | 0.7 | 20.5 | transient | spiky/transient | T7-FT9_kurtosis +6.6*; T7-P7_kurtosis +2.3; P8-O2_kurtosis +2.1 |
| 1/3 | chb09_08 | 76.8 | 0.80 | 0.57 | preictal-like | post-seizure 10-60 min after offset | 1.3 | 21.6 | transient | spiky/transient | FT10-T8_kurtosis +8.5*; T7-FT9_kurtosis +2.6; F4-C4_hjorth_mobility -2.3 |
| 1/3 | chb09_08 | 93.8 | 0.13 | 0.51 | preictal-like | pre-onset 20-60 min | 1.0 | 21.9 | transient | spiky/transient | T7-P7_kurtosis +7.7*; P8-O2_kurtosis +5.8*; T7-FT9_kurtosis +4.5* |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
