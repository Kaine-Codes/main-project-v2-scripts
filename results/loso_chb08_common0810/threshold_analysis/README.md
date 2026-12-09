# Threshold analysis — chb08

Run: `results/loso_chb08_common0810` · folds 5 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/5 | 5.0 | 0.79 ± 0.07 | 38 | n/a | 5.0 | 0.23 | 2,595 | 0 | 14,298 | 7,257 | 1.00 | 0.337 |
| 0.2 | 0.73 ± 0.23 | 3.7/5 | 1.0 | 1.59 ± 0.13 | 76 | 15.3 | 5.0 | 0.41 | 1,861 | 734 | 5,421 | 16,134 | 0.72 | 0.749 |
| 0.3 | 0.87 ± 0.12 | 4.3/5 | 0.3 | 1.36 ± 0.13 | 65 | 15.0 | 5.0 | 0.36 | 1,495 | 1,100 | 4,113 | 17,442 | 0.58 | 0.809 |
| 0.4 | 0.87 ± 0.12 | 4.3/5 | 0.3 | 0.92 ± 0.22 | 44 | 13.9 | 5.0 | 0.26 | 1,194 | 1,401 | 3,005 | 18,550 | 0.46 | 0.861 |
| **0.5** | **0.80 ± 0.00** | 4.0/5 | 0.0 | **0.92 ± 0.13** | 44 | 14.1 | 5.0 | 0.26 | 884 | 1,711 | 1,922 | 19,633 | 0.34 | 0.911 |
| 0.6 | 0.67 ± 0.12 | 3.3/5 | 0.0 | 0.92 ± 0.04 | 44 | 13.5 | 5.0 | 0.26 | 654 | 1,941 | 1,111 | 20,444 | 0.25 | 0.948 |
| 0.7 | 0.40 ± 0.20 | 2.0/5 | 0.0 | 0.67 ± 0.22 | 32 | 15.3 | 5.0 | 0.20 | 503 | 2,092 | 620 | 20,935 | 0.19 | 0.971 |
| 0.8 | 0.27 ± 0.12 | 1.3/5 | 0.0 | 0.44 ± 0.06 | 21 | 14.9 | 4.7 | 0.14 | 366 | 2,229 | 257 | 21,298 | 0.14 | 0.988 |
| 0.9 | 0.13 ± 0.12 | 0.7/5 | 0.0 | 0.13 ± 0.06 | 6 | 5.3 | 4.7 | 0.04 | 247 | 2,348 | 72 | 21,483 | 0.10 | 0.997 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb08_02 @ 2670 s | 0/3 | 2/3 (19′) | 3/3 (17′) | 3/3 (18′) | 3/3 (17′) | 3/3 (15′) | 2/3 (15′) | 1/3 (16′) | 0/3 |
| chb08_05 @ 2856 s | 0/3 | 1/3 (18′) | 2/3 (18′) | 2/3 (17′) | 3/3 (16′) | 3/3 (17′) | 3/3 (17′) | 3/3 (15′) | 2/3 (5′) |
| chb08_11 @ 2988 s | 0/3 | 2/3 (14′) | 2/3 (10′) | 2/3 (9′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb08_13 @ 2417 s | 0/3 | 3/3 (14′) | 3/3 (16′) | 3/3 (16′) | 3/3 (15′) | 3/3 (10′) | 1/3 (2′) | 0/3 | 0/3 |
| chb08_21 @ 2083 s | 0/3 | 3/3 (14′) | 3/3 (14′) | 3/3 (9′) | 3/3 (8′) | 1/3 (12′) | 0/3 | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 19,247 (85%) | 1,886 (8%) | 245 (1%) | 1,302 (6%) | 22,680 |
| **Preictal** | 713 (71%) | 277 (27%) | 7 (1%) | 11 (1%) | 1,008 |
| **Ictal** | 118 (26%) | 21 (5%) | 292 (63%) | 31 (7%) | 462 |
| **Postictal** | 360 (34%) | 8 (1%) | 110 (10%) | 581 (55%) | 1,059 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 21,490 (91%) | 1,894 (8%) | 355 (1%) | 23,739 |
| **Preictal** | 724 (72%) | 277 (27%) | 7 (1%) | 1,008 |
| **Ictal** | 149 (32%) | 21 (5%) | 292 (63%) | 462 |

Macro-F1 per seed — 4-class: 42: 0.493, 123: 0.480, 2026: 0.512 · 3-class: 42: 0.540, 123: 0.537, 2026: 0.552

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,582 (87%) | 655 (9%) | 51 (1%) | 272 (4%) | 7,560 |
| **Preictal** | 241 (72%) | 91 (27%) | 3 (1%) | 1 (0%) | 336 |
| **Ictal** | 45 (29%) | 10 (6%) | 92 (60%) | 7 (5%) | 154 |
| **Postictal** | 147 (42%) | 7 (2%) | 51 (14%) | 148 (42%) | 353 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,279 (83%) | 515 (7%) | 138 (2%) | 628 (8%) | 7,560 |
| **Preictal** | 249 (74%) | 82 (24%) | 3 (1%) | 2 (1%) | 336 |
| **Ictal** | 38 (25%) | 4 (3%) | 102 (66%) | 10 (6%) | 154 |
| **Postictal** | 119 (34%) | 1 (0%) | 11 (3%) | 222 (63%) | 353 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,386 (84%) | 716 (9%) | 56 (1%) | 402 (5%) | 7,560 |
| **Preictal** | 223 (66%) | 104 (31%) | 1 (0%) | 8 (2%) | 336 |
| **Ictal** | 35 (23%) | 7 (5%) | 98 (64%) | 14 (9%) | 154 |
| **Postictal** | 94 (27%) | 0 (0%) | 48 (14%) | 211 (60%) | 353 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 884 | FN 1,711 |
| normal (outside every exclusion zone) | FP 1,922 | TN 19,633 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

44 counted false alarms over 3 seeds (14.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 34 (77%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 8 (18%) |
| short: ≤ 2 decisions (≤ 16 s) | 10 (23%) |
| still ON at the end of the file | 0 (0%) |
| category: interictal (> 60 min from any seizure) | 18 (41%) |
| category: pre-onset 20-60 min (just outside the warning window) | 16 (36%) |
| category: post-seizure 10-60 min after offset | 7 (16%) |
| category: file start (<= 5 min after the first decision) | 3 (7%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 7,185 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 35 (80%) | 84% | 69% |
| file-level state (the whole file differs from the fold) | 5 (11%) | 12% | 7% |
| no input beyond normal variation | 4 (9%) | 4% | 24% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 1 (2%) | 10% | 2% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 13 (30%) | 31% | 12% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 9 (20%) | 12% | 8% |
| flag: slowing (an input of that kind rises, \|z\| ≥ 4) | 1 (2%) | 0% | 0% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 38 (86%) | 94% | 62% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 4 (IQR 3–6); warnings that hit median 4 (IQR 2–11).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.80 | 0.92 |
| 2 | 0.73 | 0.90 |
| 3 | 0.67 | 0.88 |
| 4 | 0.60 | 0.84 |
| 5 | 0.53 | 0.84 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 3 | 11.2 | 0.27 |
| 04-08 | 4 | 9.4 | 0.42 |
| 08-12 | 8 | 7.5 | 1.06 |
| 12-16 | 11 | 10.8 | 1.02 |
| 16-20 | 2 | 0.9 | 2.10 |
| 20-24 | 16 | 8.0 | 1.99 |

**Files with most false alarms**: chb08_12 9, chb08_24 7, chb08_29 5, chb08_10 4, chb08_20 4, chb08_02 3, chb08_05 3, chb08_13 3

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| P3-O1_kurtosis | 5.25 | 0.36 | 2.27 | 0.18 | 0.135 |
| F4-C4_kurtosis | 4.41 | 0.32 | 6.60 | 0.57 | 0.168 |
| C3-P3_kurtosis | 4.31 | 0.27 | 2.72 | 0.10 | 0.154 |
| FZ-CZ_kurtosis | 4.03 | 0.23 | 2.36 | 0.18 | 0.154 |
| FT10-T8_kurtosis | 3.68 | 0.23 | 4.46 | 0.24 | 0.177 |
| FP1-F3_kurtosis | 3.56 | 0.36 | 5.25 | 0.55 | 0.172 |
| F3-C3_kurtosis | 3.07 | 0.16 | 3.69 | 0.39 | 0.130 |
| P4-O2_kurtosis | 2.80 | 0.25 | 2.73 | 0.29 | 0.130 |
| F4-C4_hjorth_complexity | -1.89 | 0.09 | -2.87 | 0.14 | 0.042 |
| P4-O2_hjorth_complexity | -1.68 | 0.00 | -1.28 | 0.00 | 0.009 |
| FZ-CZ_hjorth_mobility | 1.68 | 0.11 | 1.93 | 0.06 | 0.035 |
| F4-C4_theta_beta_ratio | -1.62 | 0.07 | -2.47 | 0.00 | 0.018 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 77% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- 36% fall 20–60 min before a seizure: possibly real but too-early warnings. The pre-declared SOP-30 re-score (secondary) would show how many become hits.
- 16% fall 10–60 min after a seizure: postictal changes may outlast the 10-min postictal label/exclusion.
- False-alarm rate depends on time of day (highest 20-24 h: 1.99/h, lowest 00-04 h: 0.27/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.67 @ 0.88 FA/h vs 0.80 @ 0.92 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb08_02 | 8.6 | 0.53 | 0.54 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | complexity,spiky/transient | F4-C4_kurtosis +8.3*; FT10-T8_kurtosis +6.2*; FP1-F3_kurtosis +5.2* |
| 3/3 | chb08_02 | 9.1 | 1.33 | 0.66 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | fast/EMG-like,spiky/transient | FT10-T8_kurtosis +26.3*; FZ-CZ_kurtosis +24.7*; P4-O2_kurtosis +12.3* |
| 3/3 | chb08_05 | 23.8 | 2.93 | 0.87 | preictal-like | pre-onset 20-60 min | 0.4 | 15.9 | transient | complexity,spiky/transient | FP1-F3_kurtosis +19.5*; FZ-CZ_kurtosis +10.3*; P4-O2_kurtosis +10.1* |
| 3/3 | chb08_10 | 54.3 | 0.40 | 0.65 | preictal-like | pre-onset 20-60 min | 0.9 | 20.5 | transient | - | F4-C4_kurtosis +3.3; FP1-F3_kurtosis +3.2; FP1-F3_hjorth_activity +2.9 |
| 3/3 | chb08_12 | 55.1 | 0.53 | 0.61 | preictal-like | pre-onset 20-60 min | 0.8 | 22.5 | no input beyond normal variation | - | F4-C4_kurtosis +3.1; FP1-F3_hjorth_complexity -2.7; FZ-CZ_hjorth_mobility +2.7 |
| 3/3 | chb08_13 | 13.4 | 2.27 | 0.58 | preictal-like | pre-onset 20-60 min | 0.5 | 22.8 | transient | spiky/transient | FP1-F3_kurtosis +15.2*; F4-C4_kurtosis +9.7*; P4-O2_kurtosis +9.6* |
| 3/3 | chb08_20 | 32.2 | 0.40 | 0.56 | preictal-like | interictal | 1.0 | 6.2 | file-level state | spiky/transient | FP1-F3_kurtosis +6.3*; F4-C4_kurtosis +4.8*; P4-O2_hjorth_complexity -3.9 |
| 3/3 | chb08_20 | 33.8 | 0.93 | 0.68 | preictal-like | interictal | 1.0 | 6.2 | transient | fast/EMG-like,spiky/transient | FP1-F3_kurtosis +6.2*; F4-C4_beta_alpha_ratio +5.1*; C3-P3_kurtosis +5.0* |
| 3/3 | chb08_20 | 50.4 | 0.27 | 0.55 | preictal-like | pre-onset 20-60 min | 0.7 | 6.5 | transient | complexity,fast/EMG-like,spiky/transient | FZ-CZ_kurtosis +43.3*; F4-C4_kurtosis +17.3*; C3-P3_kurtosis +14.7* |
| 3/3 | chb08_24 | 18.0 | 0.80 | 0.63 | preictal-like | interictal | n/a | 9.9 | transient | complexity,spiky/transient | F4-C4_kurtosis +43.1*; C3-P3_kurtosis +25.9*; P3-O1_kurtosis +24.5* |
| 3/3 | chb08_24 | 36.7 | 6.67 | 0.86 | preictal-like | interictal | n/a | 10.3 | transient | complexity,spiky/transient | P3-O1_kurtosis +26.3*; C3-P3_kurtosis +20.2*; FT10-T8_kurtosis +12.0* |
| 3/3 | chb08_24 | 49.8 | 0.67 | 0.56 | preictal-like | interictal | n/a | 10.5 | transient | spiky/transient | P3-O1_kurtosis +5.6*; P4-O2_kurtosis +4.6*; C3-P3_kurtosis +4.4* |
| 3/3 | chb08_29 | 28.3 | 0.27 | 0.51 | preictal-like | interictal | n/a | 14.3 | transient | spiky/transient | P3-O1_kurtosis +7.0*; P4-O2_kurtosis +5.7*; C3-P3_kurtosis +4.9* |
| 3/3 | chb08_29 | 50.2 | 0.53 | 0.79 | preictal-like | interictal | n/a | 14.7 | transient | spiky/transient | P4-O2_kurtosis +5.6*; C3-P3_kurtosis +5.0*; F3-C3_hjorth_activity +3.9 |
| 2/3 | chb08_10 | 21.9 | 0.40 | 0.58 | preictal-like | interictal | 1.5 | 20.0 | no input beyond normal variation | - | FP1-F3_hjorth_activity +3.4; FZ-CZ_theta_alpha_ratio +2.9; FZ-CZ_hjorth_complexity +2.7 |
| 2/3 | chb08_10 | 27.0 | 0.67 | 0.68 | preictal-like | interictal | 1.4 | 20.1 | file-level state | spiky/transient | FP1-F3_kurtosis +6.2*; F4-C4_hjorth_complexity -3.2; FZ-CZ_kurtosis +2.6 |
| 2/3 | chb08_11 | 14.2 | 0.13 | 0.51 | ictal-like | pre-onset 20-60 min | 0.6 | 20.9 | file-level state | complexity,fast/EMG-like,spiky/transient | FP1-F3_kurtosis +8.2*; FT10-T8_hjorth_complexity -5.1*; F4-C4_hjorth_complexity -4.9* |
| 2/3 | chb08_12 | 11.1 | 0.13 | 0.60 | ictal-like | post-seizure 10-60 min after offset | 1.5 | 21.8 | transient | complexity,spiky/transient | F3-C3_kurtosis +11.7*; FZ-CZ_hjorth_complexity +4.1*; F3-C3_hjorth_complexity +2.9 |
| 2/3 | chb08_12 | 29.4 | 0.53 | 0.60 | preictal-like | post-seizure 10-60 min after offset | 1.2 | 22.1 | transient | spiky/transient | FZ-CZ_kurtosis +8.2*; FZ-CZ_theta_beta_ratio -2.8; FT10-T8_kurtosis +2.6 |
| 2/3 | chb08_12 | 39.5 | 0.53 | 0.63 | preictal-like | post-seizure 10-60 min after offset | 1.0 | 22.3 | transient | complexity,fast/EMG-like,spiky/transient | F3-C3_kurtosis +31.3*; P3-O1_kurtosis +24.3*; C3-P3_kurtosis +18.3* |
| 2/3 | chb08_12 | 51.6 | 0.40 | 0.55 | preictal-like | pre-onset 20-60 min | 0.8 | 22.5 | transient | spiky/transient | P3-O1_kurtosis +7.5*; P4-O2_kurtosis +4.0*; F4-C4_beta_alpha_ratio +3.9 |
| 2/3 | chb08_13 | 6.4 | 2.00 | 0.67 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | transient | spiky/transient | F4-C4_kurtosis +6.1*; P4-O2_hjorth_complexity -3.4; F4-C4_hjorth_complexity -3.1 |
| 2/3 | chb08_15 | 10.7 | 0.13 | 0.52 | ictal-like | interictal | 6.4 | 0.8 | no input beyond normal variation | - | FZ-CZ_zero_crossing_rate -3.9; FZ-CZ_theta_beta_ratio +3.2; C3-P3_hjorth_complexity +2.8 |
| 2/3 | chb08_24 | 11.6 | 0.80 | 0.68 | preictal-like | interictal | n/a | 9.8 | transient | fast/EMG-like,spiky/transient | F4-C4_kurtosis +7.4*; P3-O1_kurtosis +4.9*; FZ-CZ_hjorth_mobility +4.3* |
| 2/3 | chb08_29 | 5.1 | 0.67 | 0.64 | preictal-like | file start | n/a | 13.9 | transient | spiky/transient | P4-O2_kurtosis +7.2*; FT10-T8_kurtosis +2.9; P3-O1_beta_alpha_ratio +2.3 |
| 2/3 | chb08_29 | 25.9 | 0.13 | 0.51 | preictal-like | interictal | n/a | 14.3 | transient | spiky/transient | P3-O1_kurtosis +33.6*; C3-P3_kurtosis +22.1*; C3-P3_hjorth_complexity -3.8 |
| 1/3 | chb08_05 | 14.6 | 0.13 | 0.64 | ictal-like | pre-onset 20-60 min | 0.6 | 15.7 | file-level state | spiky/transient | FT10-T8_kurtosis +5.9*; F3-C3_kurtosis +3.4; FZ-CZ_theta_alpha_ratio +3.3 |
| 1/3 | chb08_05 | 19.0 | 0.40 | 0.62 | preictal-like | pre-onset 20-60 min | 0.5 | 15.8 | transient | spiky/transient | P3-O1_kurtosis +5.6*; FP1-F3_kurtosis +4.3*; F3-C3_theta_alpha_ratio -4.1* |
| 1/3 | chb08_10 | 13.1 | 2.67 | 0.62 | preictal-like | interictal | 1.6 | 19.8 | transient | spiky/transient | F3-C3_kurtosis +5.3*; FP1-F3_kurtosis +3.9; FT10-T8_hjorth_activity +2.9 |
| 1/3 | chb08_11 | 5.1 | 0.27 | 0.52 | preictal-like | pre-onset 20-60 min | 0.7 | 20.7 | file-level state | complexity,fast/EMG-like,spiky/transient | F4-C4_hjorth_complexity -6.9*; F3-C3_hjorth_mobility +5.8*; F4-C4_hjorth_mobility +5.3* |
| 1/3 | chb08_12 | 21.9 | 0.40 | 0.57 | preictal-like | post-seizure 10-60 min after offset | 1.3 | 22.0 | transient | spiky/transient | P3-O1_kurtosis +7.7*; C3-P3_theta_alpha_ratio -2.3; FZ-CZ_theta_alpha_ratio -2.1 |
| 1/3 | chb08_12 | 25.4 | 0.53 | 0.60 | preictal-like | post-seizure 10-60 min after offset | 1.2 | 22.0 | transient | complexity,spiky/transient | FP1-F3_kurtosis +5.7*; F4-C4_hjorth_complexity -4.0*; F4-C4_beta_alpha_ratio +3.7 |
| 1/3 | chb08_13 | 4.3 | 0.53 | 0.57 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | transient | spiky/transient | FP1-F3_kurtosis +6.0*; P3-O1_kurtosis +5.0*; F4-C4_beta_alpha_ratio +3.9 |
| 1/3 | chb08_14 | 43.9 | 0.27 | 0.64 | ictal-like | interictal | 6.9 | 0.3 | transient | spiky/transient | FT10-T8_kurtosis +7.8*; C3-P3_kurtosis +5.7*; FP1-F3_kurtosis +4.0* |
| 1/3 | chb08_15 | 5.9 | 1.33 | 0.72 | ictal-like | file start | 6.5 | 0.7 | no input beyond normal variation | - | F3-C3_kurtosis +3.4; FZ-CZ_theta_beta_ratio +3.2; FZ-CZ_hjorth_complexity -3.2 |
| 1/3 | chb08_22 | 33.5 | 0.40 | 0.60 | ictal-like | post-seizure 10-60 min after offset | n/a | 8.2 | transient | amplitude,complexity,slowing | P4-O2_higuchi_fd -4.8*; P4-O2_hjorth_activity +4.1*; P3-O1_higuchi_fd -4.0* |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
