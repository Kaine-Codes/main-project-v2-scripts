# Threshold analysis — chb06

Run: `results/loso_chb06` · folds 7 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.10 ± 0.00 | 1.0/10 | 9.0 | 0.16 ± 0.03 | 29 | 1.1 | 10.0 | 0.05 | 3,789 | 6 | 76,714 | 5,321 | 1.00 | 0.065 |
| 0.2 | 0.87 ± 0.06 | 8.7/10 | 0.3 | 1.31 ± 0.07 | 238 | 13.3 | 8.7 | 0.35 | 2,360 | 1,435 | 28,483 | 53,552 | 0.62 | 0.653 |
| 0.3 | 0.87 ± 0.06 | 8.7/10 | 0.3 | 1.18 ± 0.11 | 216 | 13.0 | 7.3 | 0.33 | 1,568 | 2,227 | 21,283 | 60,752 | 0.41 | 0.741 |
| 0.4 | 0.80 ± 0.10 | 8.0/10 | 0.0 | 1.04 ± 0.04 | 189 | 12.6 | 5.7 | 0.29 | 969 | 2,826 | 16,022 | 66,013 | 0.26 | 0.805 |
| **0.5** | **0.67 ± 0.15** | 6.7/10 | 0.0 | **0.93 ± 0.14** | 169 | 12.2 | 4.7 | 0.27 | 509 | 3,286 | 11,883 | 70,152 | 0.13 | 0.855 |
| 0.6 | 0.40 ± 0.10 | 4.0/10 | 0.3 | 0.71 ± 0.12 | 130 | 12.1 | 3.3 | 0.21 | 268 | 3,527 | 8,421 | 73,614 | 0.07 | 0.897 |
| 0.7 | 0.27 ± 0.15 | 2.7/10 | 0.0 | 0.54 ± 0.09 | 99 | 8.2 | 1.0 | 0.17 | 87 | 3,708 | 5,191 | 76,844 | 0.02 | 0.937 |
| 0.8 | 0.17 ± 0.06 | 1.7/10 | 0.0 | 0.33 ± 0.03 | 60 | 8.4 | 0.7 | 0.10 | 26 | 3,769 | 2,614 | 79,421 | 0.01 | 0.968 |
| 0.9 | 0.03 ± 0.06 | 0.3/10 | 0.0 | 0.22 ± 0.05 | 40 | 6.3 | 0.0 | 0.07 | 3 | 3,792 | 921 | 81,114 | 0.00 | 0.989 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb06_01 @ 1724 s | 0/3 | 3/3 (12′) | 3/3 (15′) | 3/3 (18′) | 3/3 (13′) | 1/3 (20′) | 0/3 | 0/3 | 0/3 |
| chb06_01 @ 7461 s | 0/3 | 3/3 (16′) | 3/3 (15′) | 3/3 (9′) | 1/3 (7′) | 0/3 | 0/3 | 0/3 | 0/3 |
| chb06_01 @ 13525 s | 0/3 | 3/3 (15′) | 3/3 (16′) | 3/3 (13′) | 2/3 (11′) | 2/3 (11′) | 0/3 | 0/3 | 0/3 |
| chb06_04 @ 327 s | 3/3 (1′) | 2/3 (1′) | 2/3 (1′) | 1/3 (1′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb06_04 @ 6211 s | 0/3 | 3/3 (18′) | 3/3 (19′) | 3/3 (19′) | 3/3 (18′) | 3/3 (16′) | 2/3 (14′) | 2/3 (14′) | 0/3 |
| chb06_09 @ 12500 s | 0/3 | 3/3 (14′) | 3/3 (11′) | 3/3 (10′) | 3/3 (9′) | 2/3 (8′) | 2/3 (4′) | 0/3 | 0/3 |
| chb06_10 @ 10833 s | 0/3 | 1/3 (10′) | 1/3 (9′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb06_13 @ 506 s | 0/3 | 2/3 (4′) | 2/3 (3′) | 2/3 (3′) | 2/3 (3′) | 0/3 | 0/3 | 0/3 | 0/3 |
| chb06_18 @ 7799 s | 0/3 | 3/3 (19′) | 3/3 (18′) | 3/3 (17′) | 3/3 (16′) | 1/3 (18′) | 1/3 (15′) | 0/3 | 0/3 |
| chb06_24 @ 9387 s | 0/3 | 3/3 (15′) | 3/3 (12′) | 3/3 (11′) | 3/3 (10′) | 3/3 (7′) | 3/3 (6′) | 3/3 (5′) | 1/3 (6′) |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 68,559 (81%) | 10,809 (13%) | 275 (0%) | 4,648 (6%) | 84,291 |
| **Preictal** | 1,483 (81%) | 276 (15%) | 11 (1%) | 63 (3%) | 1,833 |
| **Ictal** | 201 (71%) | 42 (15%) | 15 (5%) | 27 (9%) | 285 |
| **Postictal** | 588 (28%) | 132 (6%) | 11 (1%) | 1,336 (65%) | 2,067 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 75,131 (87%) | 10,941 (13%) | 286 (0%) | 86,358 |
| **Preictal** | 1,546 (84%) | 276 (15%) | 11 (1%) | 1,833 |
| **Ictal** | 228 (80%) | 42 (15%) | 15 (5%) | 285 |

Macro-F1 per seed — 4-class: 42: 0.345, 123: 0.331, 2026: 0.303 · 3-class: 42: 0.348, 123: 0.336, 2026: 0.326

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 23,339 (83%) | 3,285 (12%) | 124 (0%) | 1,349 (5%) | 28,097 |
| **Preictal** | 490 (80%) | 101 (17%) | 4 (1%) | 16 (3%) | 611 |
| **Ictal** | 70 (74%) | 11 (12%) | 8 (8%) | 6 (6%) | 95 |
| **Postictal** | 181 (26%) | 35 (5%) | 6 (1%) | 467 (68%) | 689 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 22,783 (81%) | 3,911 (14%) | 88 (0%) | 1,315 (5%) | 28,097 |
| **Preictal** | 521 (85%) | 75 (12%) | 5 (1%) | 10 (2%) | 611 |
| **Ictal** | 68 (72%) | 12 (13%) | 6 (6%) | 9 (9%) | 95 |
| **Postictal** | 199 (29%) | 62 (9%) | 3 (0%) | 425 (62%) | 689 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 22,437 (80%) | 3,613 (13%) | 63 (0%) | 1,984 (7%) | 28,097 |
| **Preictal** | 472 (77%) | 100 (16%) | 2 (0%) | 37 (6%) | 611 |
| **Ictal** | 63 (66%) | 19 (20%) | 1 (1%) | 12 (13%) | 95 |
| **Postictal** | 208 (30%) | 35 (5%) | 2 (0%) | 444 (64%) | 689 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 509 | FN 3,286 |
| normal (outside every exclusion zone) | FP 11,883 | TN 70,152 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

169 counted false alarms over 3 seeds (56.3 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 129 (76%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 8 (5%) |
| short: ≤ 2 decisions (≤ 16 s) | 50 (30%) |
| still ON at the end of the file | 1 (1%) |
| category: interictal (> 60 min from any seizure) | 125 (74%) |
| category: pre-onset 20-60 min (just outside the warning window) | 25 (15%) |
| category: post-seizure 10-60 min after offset | 11 (7%) |
| category: file start (<= 5 min after the first decision) | 7 (4%) |
| category: file end (last 2 min) | 1 (1%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 13,144 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 104 (62%) | 72% | 62% |
| file-level state (the whole file differs from the fold) | 4 (2%) | 1% | 5% |
| no input beyond normal variation | 61 (36%) | 27% | 32% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 3 (2%) | 1% | 2% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 4 (2%) | 4% | 3% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 3 (2%) | 6% | 2% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 93 (55%) | 58% | 58% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 4 (IQR 2–9); warnings that hit median 4 (IQR 2–8).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.67 | 0.93 |
| 2 | 0.53 | 0.82 |
| 3 | 0.43 | 0.81 |
| 4 | 0.33 | 0.78 |
| 5 | 0.30 | 0.75 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 17 | 35.4 | 0.48 |
| 04-08 | 4 | 32.2 | 0.12 |
| 08-12 | 44 | 38.3 | 1.15 |
| 12-16 | 28 | 20.9 | 1.34 |
| 16-20 | 34 | 23.1 | 1.47 |
| 20-24 | 42 | 32.3 | 1.30 |

**Files with most false alarms**: chb06_12 24, chb06_05 16, chb06_14 15, chb06_17 15, chb06_07 14, chb06_13 12, chb06_06 11, chb06_18 11

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T7-FT9_kurtosis | 2.98 | 0.21 | 3.95 | 0.23 | 0.190 |
| FP1-F7_kurtosis | 2.94 | 0.24 | 3.32 | 0.31 | 0.143 |
| T7-P7_kurtosis | 1.93 | 0.13 | 2.65 | 0.20 | 0.171 |
| T7-FT9_beta_alpha_ratio | 1.63 | 0.01 | 1.79 | 0.06 | 0.005 |
| P8-O2_kurtosis | 1.60 | 0.08 | 1.72 | 0.11 | 0.143 |
| FT10-T8_kurtosis | 1.55 | 0.12 | 1.42 | 0.07 | 0.204 |
| T7-FT9_theta_beta_ratio | -1.39 | 0.01 | -1.50 | 0.00 | 0.002 |
| F8-T8_kurtosis | 1.36 | 0.07 | 0.99 | 0.10 | 0.134 |
| F8-T8_beta_alpha_ratio | 1.31 | 0.00 | 1.38 | 0.00 | 0.000 |
| T7-P7_beta_alpha_ratio | 1.29 | 0.00 | 1.32 | 0.00 | 0.000 |
| F4-C4_higuchi_fd | 1.27 | 0.00 | 1.32 | 0.00 | 0.000 |
| F4-C4_kurtosis | 1.20 | 0.04 | 1.34 | 0.08 | 0.115 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 76% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- False-alarm rate depends on time of day (highest 16-20 h: 1.47/h, lowest 04-08 h: 0.12/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.43 @ 0.81 FA/h vs 0.67 @ 0.93 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb06_01 | 4.2 | 0.53 | 0.55 | preictal-like | pre-onset 20-60 min | 0.4 | 19.2 | transient | spiky/transient | T7-FT9_kurtosis +19.7*; T7-P7_kurtosis +6.5*; T7-FT9_theta_beta_ratio -3.8 |
| 3/3 | chb06_01 | 5.1 | 1.07 | 0.69 | preictal-like | pre-onset 20-60 min | 0.4 | 19.2 | transient | spiky/transient | FT10-T8_kurtosis +7.9*; F4-C4_kurtosis +5.7*; T7-P7_kurtosis +5.1* |
| 3/3 | chb06_04 | 130.2 | 5.20 | 0.95 | preictal-like | post-seizure 10-60 min after offset | 21.0 | 9.3 | transient | spiky/transient | T7-P7_kurtosis +13.9*; FP1-F7_kurtosis +9.7*; FT10-T8_kurtosis +7.9* |
| 3/3 | chb06_04 | 166.7 | 1.20 | 0.70 | preictal-like | interictal | 20.4 | 9.9 | file-level state | spiky/transient | FT10-T8_kurtosis +5.5*; FP1-F7_kurtosis +3.9; F8-T8_kurtosis +3.1 |
| 3/3 | chb06_05 | 15.4 | 0.40 | 0.74 | preictal-like | interictal | 19.2 | 11.1 | no input beyond normal variation | - | F8-T8_theta_alpha_ratio -2.7; P8-O2_beta_alpha_ratio +2.5; T7-P7_beta_alpha_ratio +2.5 |
| 3/3 | chb06_05 | 26.4 | 10.27 | 0.91 | preictal-like | interictal | 19.0 | 11.3 | no input beyond normal variation | - | F4-C4_higuchi_fd +2.2; P8-O2_beta_alpha_ratio +2.1; FP1-F7_theta_alpha_ratio -2.1 |
| 3/3 | chb06_05 | 50.6 | 0.40 | 0.62 | preictal-like | interictal | 18.6 | 11.7 | no input beyond normal variation | - | F4-C4_hjorth_complexity -3.0; P8-O2_gamma_beta_ratio +2.6; F4-C4_beta_alpha_ratio +2.5 |
| 3/3 | chb06_05 | 63.5 | 0.27 | 0.62 | preictal-like | interictal | 18.4 | 11.9 | transient | spiky/transient | FT10-T8_kurtosis +34.4*; F8-T8_kurtosis +27.1*; FP1-F7_kurtosis +24.2* |
| 3/3 | chb06_05 | 83.9 | 0.40 | 0.56 | preictal-like | interictal | 18.1 | 12.2 | no input beyond normal variation | - | T7-P7_hjorth_activity +2.3; P8-O2_beta_alpha_ratio +2.3; F8-T8_hjorth_activity +2.2 |
| 3/3 | chb06_05 | 114.4 | 2.80 | 0.76 | preictal-like | interictal | 17.6 | 12.8 | transient | spiky/transient | FP1-F7_kurtosis +7.2*; F4-C4_kurtosis +3.5; F4-C4_hjorth_complexity +2.0 |
| 3/3 | chb06_05 | 115.1 | 1.47 | 0.65 | preictal-like | interictal | 17.6 | 12.8 | no input beyond normal variation | - | P8-O2_kurtosis +3.6; FP1-F7_kurtosis +2.3; F4-C4_hjorth_complexity +2.0 |
| 3/3 | chb06_06 | 113.6 | 9.87 | 0.79 | preictal-like | interictal | 13.6 | 16.8 | no input beyond normal variation | - | T7-P7_kurtosis +2.7; FT10-T8_kurtosis +2.3; T8-P8-0_hjorth_activity +2.1 |
| 3/3 | chb06_06 | 124.4 | 0.27 | 0.51 | preictal-like | interictal | 13.4 | 16.9 | transient | spiky/transient | T7-FT9_kurtosis +4.5*; T7-P7_kurtosis +3.3; FP1-F7_kurtosis +3.3 |
| 3/3 | chb06_06 | 135.2 | 0.67 | 0.51 | preictal-like | interictal | 13.2 | 17.1 | transient | spiky/transient | P8-O2_kurtosis +4.8*; FP1-F7_kurtosis +3.0; F4-C4_hjorth_complexity +2.4 |
| 3/3 | chb06_06 | 172.6 | 4.80 | 0.77 | preictal-like | interictal | 12.6 | 17.7 | no input beyond normal variation | - | FP1-F7_kurtosis +2.8; F4-C4_hjorth_activity -1.8; P8-O2_kurtosis +1.7 |
| 3/3 | chb06_06 | 225.0 | 0.27 | 0.59 | preictal-like | interictal | 11.7 | 18.6 | transient | - | T8-P8-0_kurtosis +3.5; T8-P8-0_hjorth_activity +2.1; P8-O2_kurtosis +1.9 |
| 3/3 | chb06_07 | 4.6 | 4.13 | 0.92 | preictal-like | file start | 11.4 | 18.9 | transient | spiky/transient | FP1-F7_kurtosis +4.4*; T7-FT9_theta_beta_ratio -3.8; T7-FT9_beta_alpha_ratio +3.8 |
| 3/3 | chb06_07 | 29.9 | 2.13 | 0.75 | preictal-like | interictal | 11.0 | 19.4 | transient | spiky/transient | FT10-T8_kurtosis +9.4*; T7-P7_kurtosis +5.0*; FP1-F7_kurtosis +4.3* |
| 3/3 | chb06_07 | 176.6 | 0.53 | 0.58 | preictal-like | interictal | 8.5 | 21.8 | no input beyond normal variation | - | T7-P7_kurtosis +2.8; T7-FT9_theta_beta_ratio -2.7; T7-FT9_beta_alpha_ratio +2.7 |
| 3/3 | chb06_07 | 229.9 | 0.80 | 0.65 | preictal-like | interictal | 7.6 | 22.7 | no input beyond normal variation | - | P8-O2_beta_alpha_ratio -2.6; F8-T8_hjorth_activity +2.3; T8-P8-0_theta_alpha_ratio -2.2 |
| 3/3 | chb06_08 | 41.8 | 0.80 | 0.61 | preictal-like | interictal | 6.8 | 23.6 | no input beyond normal variation | - | T8-P8-0_hjorth_activity +2.8; T7-FT9_beta_alpha_ratio +2.5; F4-C4_zero_crossing_rate +2.5 |
| 3/3 | chb06_12 | 41.9 | 0.13 | 0.51 | ictal-like | interictal | 3.4 | 15.6 | transient | spiky/transient | FP1-F7_kurtosis +21.0*; F4-C4_theta_beta_ratio -2.2; F4-C4_kurtosis +1.9 |
| 3/3 | chb06_12 | 64.0 | 5.07 | 0.80 | preictal-like | interictal | 3.1 | 15.9 | transient | spiky/transient | FP1-F7_kurtosis +4.7*; T7-P7_kurtosis +3.9; F4-C4_hjorth_activity -2.7 |
| 3/3 | chb06_12 | 65.8 | 0.13 | 0.52 | preictal-like | interictal | 3.0 | 16.0 | no input beyond normal variation | - | F4-C4_beta_alpha_ratio -2.7; F4-C4_theta_beta_ratio +2.7; F4-C4_hjorth_complexity +2.5 |
| 3/3 | chb06_12 | 93.5 | 0.13 | 0.51 | preictal-like | interictal | 2.6 | 16.4 | no input beyond normal variation | - | FP1-F7_hjorth_complexity +3.0; F4-C4_kurtosis +2.5; P8-O2_hjorth_complexity +2.2 |
| 3/3 | chb06_12 | 116.0 | 0.40 | 0.60 | preictal-like | interictal | 2.2 | 16.8 | transient | spiky/transient | T7-FT9_kurtosis +25.8*; T7-P7_kurtosis +7.4*; P8-O2_kurtosis +2.6 |
| 3/3 | chb06_12 | 158.3 | 0.40 | 0.51 | preictal-like | interictal | 1.5 | 17.5 | transient | - | FT10-T8_hjorth_activity +3.3; F4-C4_theta_beta_ratio +2.1; F4-C4_kurtosis +1.9 |
| 3/3 | chb06_12 | 213.2 | 0.67 | 0.65 | preictal-like | pre-onset 20-60 min | 0.6 | 18.4 | transient | - | P8-O2_hjorth_complexity -3.4; FP1-F7_kurtosis +3.4; F4-C4_theta_beta_ratio -2.9 |
| 3/3 | chb06_13 | 160.6 | 0.67 | 0.58 | preictal-like | interictal | 16.4 | 21.6 | transient | spiky/transient | FP1-F7_kurtosis +4.4*; P8-O2_beta_alpha_ratio +3.7; T7-FT9_beta_alpha_ratio +3.6 |
| 3/3 | chb06_13 | 161.1 | 2.27 | 0.70 | preictal-like | interictal | 16.4 | 21.6 | transient | spiky/transient | F8-T8_kurtosis +4.4*; F4-C4_theta_beta_ratio -3.1; F4-C4_beta_alpha_ratio +2.5 |
| 3/3 | chb06_14 | 16.3 | 0.53 | 0.57 | preictal-like | interictal | 14.8 | 23.1 | transient | amplitude,spiky/transient | FP1-F7_kurtosis +14.3*; FP1-F7_hjorth_activity +4.3*; F4-C4_hjorth_complexity +3.1 |
| 3/3 | chb06_14 | 47.0 | 4.00 | 0.74 | preictal-like | interictal | 14.3 | 23.7 | transient | spiky/transient | FT10-T8_kurtosis +10.3*; F4-C4_hjorth_mobility +3.8; FT10-T8_theta_alpha_ratio -3.0 |
| 3/3 | chb06_14 | 142.3 | 0.93 | 0.65 | preictal-like | interictal | 12.7 | 1.2 | transient | spiky/transient | T7-FT9_kurtosis +11.8*; FP1-F7_kurtosis +3.0; F8-T8_theta_alpha_ratio -2.4 |
| 3/3 | chb06_17 | 106.7 | 26.40 | 0.96 | preictal-like | interictal | 4.4 | 9.5 | transient | spiky/transient | FT10-T8_kurtosis +4.7*; F4-C4_beta_alpha_ratio +3.3; FP1-F7_hjorth_complexity +2.5 |
| 3/3 | chb06_17 | 107.2 | 0.13 | 0.51 | ictal-like | interictal | 4.4 | 9.6 | no input beyond normal variation | - | T7-FT9_kurtosis +2.9; FP1-F7_hjorth_complexity +2.5; FP1-F7_theta_alpha_ratio +2.4 |
| 3/3 | chb06_17 | 131.6 | 0.13 | 0.52 | preictal-like | interictal | 4.0 | 10.0 | transient | complexity,spiky/transient | F4-C4_hjorth_complexity +5.7*; FP1-F7_kurtosis +4.4*; F8-T8_hjorth_activity +3.4 |
| 3/3 | chb06_17 | 133.2 | 17.33 | 0.94 | preictal-like | interictal | 4.0 | 10.0 | transient | spiky/transient | T7-FT9_kurtosis +11.1*; F4-C4_hjorth_mobility +2.9; F4-C4_beta_alpha_ratio +2.9 |
| 3/3 | chb06_17 | 150.3 | 20.53 | 0.96 | preictal-like | interictal | 3.7 | 10.3 | transient | spiky/transient | T7-FT9_kurtosis +6.8*; F4-C4_hjorth_complexity +2.5; FP1-F7_kurtosis +2.4 |
| 3/3 | chb06_17 | 205.8 | 0.40 | 0.61 | preictal-like | interictal | 2.7 | 11.2 | transient | spiky/transient | P8-O2_kurtosis +8.9*; FP1-F7_kurtosis +5.2*; T8-P8-0_hjorth_activity +3.7 |
| 3/3 | chb06_18 | 9.9 | 0.67 | 0.64 | preictal-like | interictal | 2.0 | 11.9 | transient | spiky/transient | T7-FT9_kurtosis +41.8*; FP1-F7_theta_alpha_ratio -3.6; FP1-F7_kurtosis +3.1 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
