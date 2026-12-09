# Threshold analysis — chb08

Run: `results/loso_chb08_seq60` · folds 5 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/5 | 5.0 | 0.76 ± 0.09 | 38 | n/a | 5.0 | 0.22 | 2,595 | 0 | 12,456 | 9,999 | 1.00 | 0.445 |
| 0.2 | 0.87 ± 0.12 | 4.3/5 | 0.7 | 1.10 ± 0.40 | 55 | 14.9 | 5.0 | 0.31 | 1,932 | 663 | 5,685 | 16,770 | 0.74 | 0.747 |
| 0.3 | 0.93 ± 0.12 | 4.7/5 | 0.3 | 1.16 ± 0.14 | 58 | 16.6 | 5.0 | 0.32 | 1,593 | 1,002 | 4,640 | 17,815 | 0.61 | 0.793 |
| 0.4 | 0.93 ± 0.12 | 4.7/5 | 0.3 | 1.12 ± 0.28 | 56 | 15.4 | 5.0 | 0.31 | 1,305 | 1,290 | 3,626 | 18,829 | 0.50 | 0.839 |
| **0.5** | **0.80 ± 0.00** | 4.0/5 | 0.0 | **1.00 ± 0.07** | 50 | 14.6 | 5.0 | 0.28 | 965 | 1,630 | 2,588 | 19,867 | 0.37 | 0.885 |
| 0.6 | 0.73 ± 0.12 | 3.7/5 | 0.0 | 0.70 ± 0.03 | 35 | 14.5 | 5.0 | 0.21 | 604 | 1,991 | 1,522 | 20,933 | 0.23 | 0.932 |
| 0.7 | 0.47 ± 0.12 | 2.3/5 | 0.0 | 0.60 ± 0.10 | 30 | 13.4 | 5.0 | 0.18 | 341 | 2,254 | 596 | 21,859 | 0.13 | 0.973 |
| 0.8 | 0.13 ± 0.12 | 0.7/5 | 0.0 | 0.38 ± 0.09 | 19 | 6.8 | 4.7 | 0.12 | 250 | 2,345 | 163 | 22,292 | 0.10 | 0.993 |
| 0.9 | 0.00 ± 0.00 | 0.0/5 | 0.0 | 0.08 ± 0.09 | 4 | n/a | 4.7 | 0.03 | 221 | 2,374 | 33 | 22,422 | 0.09 | 0.999 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb08_02 @ 2670 s | 0/3 | 2/3 (12′) | 2/3 (12′) | 3/3 (12′) | 2/3 (16′) | 2/3 (13′) | 1/3 (11′) | 0/3 | 0/3 |
| chb08_05 @ 2856 s | 0/3 | 3/3 (15′) | 3/3 (16′) | 3/3 (17′) | 3/3 (15′) | 3/3 (14′) | 3/3 (13′) | 2/3 (7′) | 0/3 |
| chb08_11 @ 2988 s | 0/3 | 3/3 (11′) | 3/3 (17′) | 2/3 (16′) | 1/3 (20′) | 1/3 (18′) | 1/3 (16′) | 0/3 | 0/3 |
| chb08_13 @ 2417 s | 0/3 | 2/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (18′) | 3/3 (16′) | 2/3 (15′) | 0/3 | 0/3 |
| chb08_21 @ 2083 s | 0/3 | 3/3 (17′) | 3/3 (17′) | 3/3 (13′) | 3/3 (9′) | 2/3 (13′) | 0/3 | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 19,801 (84%) | 2,346 (10%) | 150 (1%) | 1,283 (5%) | 23,580 |
| **Preictal** | 688 (68%) | 312 (31%) | 1 (0%) | 7 (1%) | 1,008 |
| **Ictal** | 105 (23%) | 28 (6%) | 275 (60%) | 54 (12%) | 462 |
| **Postictal** | 350 (33%) | 2 (0%) | 82 (8%) | 625 (59%) | 1,059 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 22,059 (90%) | 2,348 (10%) | 232 (1%) | 24,639 |
| **Preictal** | 695 (69%) | 312 (31%) | 1 (0%) | 1,008 |
| **Ictal** | 159 (34%) | 28 (6%) | 275 (60%) | 462 |

Macro-F1 per seed — 4-class: 42: 0.521, 123: 0.485, 2026: 0.533 · 3-class: 42: 0.577, 123: 0.528, 2026: 0.572

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,479 (82%) | 867 (11%) | 29 (0%) | 485 (6%) | 7,860 |
| **Preictal** | 234 (70%) | 100 (30%) | 0 (0%) | 2 (1%) | 336 |
| **Ictal** | 40 (26%) | 5 (3%) | 98 (64%) | 11 (7%) | 154 |
| **Postictal** | 121 (34%) | 1 (0%) | 19 (5%) | 212 (60%) | 353 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,630 (84%) | 738 (9%) | 94 (1%) | 398 (5%) | 7,860 |
| **Preictal** | 202 (60%) | 129 (38%) | 0 (0%) | 5 (1%) | 336 |
| **Ictal** | 31 (20%) | 14 (9%) | 86 (56%) | 23 (15%) | 154 |
| **Postictal** | 113 (32%) | 1 (0%) | 52 (15%) | 187 (53%) | 353 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,692 (85%) | 741 (9%) | 27 (0%) | 400 (5%) | 7,860 |
| **Preictal** | 252 (75%) | 83 (25%) | 1 (0%) | 0 (0%) | 336 |
| **Ictal** | 34 (22%) | 9 (6%) | 91 (59%) | 20 (13%) | 154 |
| **Postictal** | 116 (33%) | 0 (0%) | 11 (3%) | 226 (64%) | 353 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 965 | FN 1,630 |
| normal (outside every exclusion zone) | FP 2,588 | TN 19,867 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

50 counted false alarms over 3 seeds (16.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 40 (80%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 6 (12%) |
| short: ≤ 2 decisions (≤ 16 s) | 14 (28%) |
| still ON at the end of the file | 2 (4%) |
| category: pre-onset 20-60 min (just outside the warning window) | 21 (42%) |
| category: interictal (> 60 min from any seizure) | 18 (36%) |
| category: post-seizure 10-60 min after offset | 6 (12%) |
| category: file start (<= 5 min after the first decision) | 4 (8%) |
| category: file end (last 2 min) | 1 (2%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 7,485 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 45 (90%) | 86% | 71% |
| file-level state (the whole file differs from the fold) | 3 (6%) | 7% | 6% |
| no input beyond normal variation | 2 (4%) | 7% | 23% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 4 (8%) | 5% | 2% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 7 (14%) | 31% | 8% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 7 (14%) | 17% | 5% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 43 (86%) | 79% | 66% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 5 (IQR 2–8); warnings that hit median 7 (IQR 3–20).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.80 | 1.00 |
| 2 | 0.73 | 0.86 |
| 3 | 0.73 | 0.78 |
| 4 | 0.73 | 0.82 |
| 5 | 0.73 | 0.70 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 2 | 11.6 | 0.17 |
| 04-08 | 8 | 9.8 | 0.81 |
| 08-12 | 8 | 7.7 | 1.04 |
| 12-16 | 12 | 11.3 | 1.07 |
| 16-20 | 3 | 1.1 | 2.85 |
| 20-24 | 17 | 8.4 | 2.01 |

**Files with most false alarms**: chb08_10 7, chb08_12 7, chb08_29 7, chb08_24 6, chb08_20 5, chb08_05 3, chb08_13 3, chb08_21 3

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| P8-O2_kurtosis | 5.35 | 0.54 | 3.65 | 0.28 | 0.173 |
| T8-P8-0_kurtosis | 4.62 | 0.42 | 3.14 | 0.29 | 0.195 |
| T7-FT9_kurtosis | 4.44 | 0.32 | 2.86 | 0.21 | 0.210 |
| F4-C4_kurtosis | 3.26 | 0.28 | 4.82 | 0.43 | 0.167 |
| FP1-F7_kurtosis | 2.73 | 0.24 | 4.55 | 0.45 | 0.162 |
| FT10-T8_kurtosis | 2.66 | 0.16 | 7.52 | 0.34 | 0.181 |
| F8-T8_kurtosis | 2.40 | 0.18 | 2.98 | 0.21 | 0.151 |
| F4-C4_hjorth_complexity | -2.14 | 0.04 | -3.06 | 0.29 | 0.042 |
| F4-C4_beta_alpha_ratio | 2.01 | 0.10 | 2.54 | 0.07 | 0.019 |
| F4-C4_hjorth_mobility | 1.83 | 0.04 | 2.37 | 0.09 | 0.022 |
| F4-C4_theta_beta_ratio | -1.83 | 0.08 | -2.64 | 0.03 | 0.019 |
| P8-O2_gamma_beta_ratio | 1.81 | 0.04 | 1.35 | 0.00 | 0.007 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 80% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- 42% fall 20–60 min before a seizure: possibly real but too-early warnings. The pre-declared SOP-30 re-score (secondary) would show how many become hits.
- False-alarm rate depends on time of day (highest 20-24 h: 2.01/h, lowest 00-04 h: 0.17/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.73 @ 0.78 FA/h vs 0.80 @ 1.00 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb08_05 | 21.9 | 2.67 | 0.80 | preictal-like | pre-onset 20-60 min | 0.4 | 15.8 | file-level state | spiky/transient | F4-C4_kurtosis +4.8*; F8-T8_kurtosis +4.1*; F4-C4_hjorth_complexity -3.5 |
| 3/3 | chb08_10 | 20.8 | 0.27 | 0.55 | preictal-like | interictal | 1.5 | 20.0 | transient | spiky/transient | T8-P8-0_kurtosis +24.2*; P8-O2_kurtosis +12.7*; FP1-F7_hjorth_complexity -3.1 |
| 3/3 | chb08_10 | 21.6 | 0.53 | 0.52 | preictal-like | interictal | 1.5 | 20.0 | no input beyond normal variation | - | FP1-F7_hjorth_complexity -2.9; FP1-F7_hjorth_mobility +2.8; FP1-F7_theta_beta_ratio -2.6 |
| 3/3 | chb08_10 | 57.6 | 0.93 | 0.59 | preictal-like | pre-onset 20-60 min | 0.9 | 20.6 | transient | complexity,spiky/transient | P8-O2_kurtosis +13.8*; T7-FT9_kurtosis +13.4*; T8-P8-0_kurtosis +4.1* |
| 3/3 | chb08_12 | 50.7 | 1.87 | 0.72 | preictal-like | pre-onset 20-60 min | 0.8 | 22.5 | transient | spiky/transient | T7-P7_kurtosis +8.2*; T8-P8-0_theta_alpha_ratio -2.8; FP1-F7_kurtosis +2.5 |
| 3/3 | chb08_12 | 51.2 | 2.27 | 0.86 | preictal-like | pre-onset 20-60 min | 0.8 | 22.5 | transient | - | F4-C4_beta_alpha_ratio +3.9; F4-C4_hjorth_complexity -3.4; F4-C4_theta_beta_ratio -2.9 |
| 3/3 | chb08_13 | 6.7 | 0.27 | 0.54 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | transient | spiky/transient | F4-C4_kurtosis +6.1*; P8-O2_kurtosis +4.9*; F4-C4_hjorth_complexity -3.0 |
| 3/3 | chb08_20 | 30.3 | 11.87 | 0.72 | preictal-like | interictal | 1.1 | 6.1 | transient | spiky/transient | FP1-F7_kurtosis +13.8*; FT10-T8_kurtosis +9.4*; F8-T8_kurtosis +4.1* |
| 3/3 | chb08_20 | 47.9 | 0.80 | 0.62 | preictal-like | pre-onset 20-60 min | 0.8 | 6.4 | transient | fast/EMG-like,spiky/transient | T7-FT9_kurtosis +27.5*; F4-C4_beta_alpha_ratio +5.0*; F4-C4_kurtosis +4.9* |
| 3/3 | chb08_21 | 9.1 | 1.47 | 0.69 | preictal-like | pre-onset 20-60 min | 0.4 | 6.8 | transient | amplitude,spiky/transient | F4-C4_kurtosis +9.7*; T7-FT9_kurtosis +6.3*; F4-C4_hjorth_activity +5.1* |
| 3/3 | chb08_24 | 17.5 | 3.07 | 0.66 | preictal-like | interictal | n/a | 9.9 | transient | spiky/transient | P8-O2_kurtosis +6.8*; T8-P8-0_kurtosis +4.3*; F4-C4_kurtosis +3.6 |
| 3/3 | chb08_24 | 44.8 | 0.67 | 0.65 | preictal-like | interictal | n/a | 10.4 | transient | spiky/transient | T7-FT9_kurtosis +10.0*; T8-P8-0_kurtosis +3.7; FP1-F7_kurtosis +2.8 |
| 3/3 | chb08_24 | 57.1 | 2.93 | 0.74 | preictal-like | interictal | n/a | 10.6 | transient | spiky/transient | T7-FT9_kurtosis +7.7*; T7-P7_kurtosis +4.1*; FP1-F7_kurtosis +3.7 |
| 3/3 | chb08_29 | 4.2 | 0.93 | 0.73 | preictal-like | file start | n/a | 13.9 | transient | spiky/transient | T8-P8-0_kurtosis +17.4*; P8-O2_kurtosis +11.4*; F4-C4_kurtosis +3.7 |
| 3/3 | chb08_29 | 28.6 | 0.53 | 0.55 | preictal-like | interictal | n/a | 14.3 | transient | spiky/transient | FT10-T8_kurtosis +4.9*; P8-O2_kurtosis +3.3; P8-O2_gamma_beta_ratio +3.2 |
| 2/3 | chb08_02 | 9.6 | 1.60 | 0.91 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +10.1*; P8-O2_kurtosis +9.7*; T8-P8-0_hjorth_activity +5.6* |
| 2/3 | chb08_10 | 37.1 | 0.80 | 0.60 | preictal-like | interictal | 1.2 | 20.2 | transient | spiky/transient | T8-P8-0_kurtosis +14.6*; P8-O2_kurtosis +8.5*; F8-T8_kurtosis +7.7* |
| 2/3 | chb08_11 | 28.8 | 0.67 | 0.56 | preictal-like | pre-onset 20-60 min | 0.3 | 21.1 | transient | complexity,fast/EMG-like,spiky/transient | T8-P8-0_hjorth_complexity -7.6*; P8-O2_kurtosis +6.9*; T7-FT9_hjorth_complexity -6.6* |
| 2/3 | chb08_12 | 25.6 | 1.20 | 0.68 | preictal-like | post-seizure 10-60 min after offset | 1.2 | 22.1 | transient | spiky/transient | P8-O2_kurtosis +15.3*; T8-P8-0_kurtosis +9.6*; T7-FT9_kurtosis +6.1* |
| 2/3 | chb08_12 | 38.4 | 0.40 | 0.54 | preictal-like | post-seizure 10-60 min after offset | 1.0 | 22.3 | transient | spiky/transient | FT10-T8_kurtosis +8.1*; P8-O2_kurtosis +5.4*; FP1-F7_kurtosis +3.5 |
| 2/3 | chb08_12 | 39.2 | 0.27 | 0.52 | preictal-like | post-seizure 10-60 min after offset | 1.0 | 22.3 | transient | spiky/transient | P8-O2_kurtosis +14.0*; F4-C4_kurtosis +13.8*; T7-FT9_kurtosis +9.7* |
| 2/3 | chb08_13 | 3.2 | 0.67 | 0.55 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | transient | fast/EMG-like,spiky/transient | P8-O2_kurtosis +13.8*; T8-P8-0_kurtosis +10.4*; FP1-F7_kurtosis +4.4* |
| 2/3 | chb08_15 | 17.9 | 0.27 | 0.67 | ictal-like | interictal | 6.3 | 0.9 | transient | spiky/transient | T8-P8-0_kurtosis +6.4*; P8-O2_kurtosis +4.3*; F4-C4_theta_alpha_ratio +2.8 |
| 2/3 | chb08_20 | 42.8 | 0.13 | 0.52 | preictal-like | pre-onset 20-60 min | 0.9 | 6.3 | transient | spiky/transient | T7-FT9_kurtosis +17.9*; FP1-F7_kurtosis +7.0*; F4-C4_kurtosis +4.9* |
| 2/3 | chb08_24 | 11.6 | 0.93 | 0.72 | preictal-like | interictal | n/a | 9.8 | transient | fast/EMG-like,spiky/transient | F4-C4_kurtosis +7.6*; P8-O2_gamma_beta_ratio +4.5*; T7-P7_kurtosis +3.4 |
| 1/3 | chb08_02 | 7.5 | 0.53 | 0.57 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | no input beyond normal variation | - | FP1-F7_kurtosis +3.8; F8-T8_kurtosis +3.2; F4-C4_kurtosis +3.2 |
| 1/3 | chb08_10 | 5.9 | 1.07 | 0.54 | preictal-like | file start | 1.7 | 19.7 | transient | complexity | FP1-F7_hjorth_complexity -4.4*; FP1-F7_theta_beta_ratio -4.2*; FP1-F7_hjorth_mobility +3.9 |
| 1/3 | chb08_10 | 54.0 | 0.67 | 0.57 | preictal-like | pre-onset 20-60 min | 0.9 | 20.5 | file-level state | spiky/transient | FP1-F7_kurtosis +5.2*; FT10-T8_kurtosis +2.8; F8-T8_kurtosis +2.8 |
| 1/3 | chb08_11 | 13.2 | 0.27 | 0.54 | preictal-like | pre-onset 20-60 min | 0.6 | 20.8 | file-level state | complexity,fast/EMG-like,spiky/transient | FP1-F7_kurtosis +7.8*; T8-P8-0_hjorth_complexity -7.2*; F4-C4_hjorth_complexity -6.6* |
| 1/3 | chb08_14 | 9.4 | 0.13 | 0.51 | preictal-like | post-seizure 10-60 min after offset | 7.4 | 23.8 | transient | spiky/transient | FT10-T8_kurtosis +22.6*; F4-C4_kurtosis +14.5*; P8-O2_kurtosis +14.3* |
| 1/3 | chb08_15 | 15.4 | 0.13 | 0.59 | ictal-like | interictal | 6.3 | 0.9 | transient | spiky/transient | T7-FT9_kurtosis +5.2*; FT10-T8_kurtosis +3.7; T7-P7_kurtosis +3.5 |
| 1/3 | chb08_22 | 33.2 | 0.67 | 0.51 | ictal-like | post-seizure 10-60 min after offset | n/a | 8.2 | transient | amplitude,complexity | P8-O2_higuchi_fd -5.0*; P8-O2_hjorth_activity +4.7*; F4-C4_kurtosis +3.1 |
| 1/3 | chb08_23 | 17.6 | 0.53 | 0.60 | ictal-like | interictal | n/a | 8.9 | transient | complexity | P8-O2_higuchi_fd -5.0*; F4-C4_theta_alpha_ratio +3.9; P8-O2_hjorth_activity +3.6 |
| 1/3 | chb08_29 | 18.7 | 1.07 | 0.69 | preictal-like | interictal | n/a | 14.2 | transient | spiky/transient | F8-T8_kurtosis +9.5*; F4-C4_kurtosis +5.6*; FP1-F7_kurtosis +4.4* |
| 1/3 | chb08_29 | 60.3 | 0.13 | 0.51 | preictal-like | file end | n/a | 14.9 | transient | spiky/transient | T7-FT9_kurtosis +7.8*; T8-P8-0_kurtosis +3.2; FP1-F7_hjorth_complexity -2.8 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
