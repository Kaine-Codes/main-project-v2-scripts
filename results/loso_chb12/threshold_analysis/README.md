# Threshold analysis — chb12

Run: `results/loso_chb12` · folds 10 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.14 ± 0.11 | 3.7/27 | 22.7 | 0.43 ± 0.09 | 17 | 13.5 | 26.7 | 0.13 | 5,573 | 286 | 13,047 | 4,578 | 0.95 | 0.260 |
| 0.2 | 0.60 ± 0.11 | 16.3/27 | 9.0 | 1.25 ± 0.29 | 49 | 9.1 | 26.0 | 0.34 | 3,683 | 2,176 | 5,166 | 12,459 | 0.63 | 0.707 |
| 0.3 | 0.68 ± 0.09 | 18.3/27 | 6.0 | 1.23 ± 0.20 | 48 | 11.1 | 24.0 | 0.34 | 3,160 | 2,699 | 4,137 | 13,488 | 0.54 | 0.765 |
| 0.4 | 0.74 ± 0.06 | 20.0/27 | 3.0 | 1.12 ± 0.04 | 44 | 10.8 | 22.3 | 0.31 | 2,665 | 3,194 | 3,212 | 14,413 | 0.45 | 0.818 |
| **0.5** | **0.73 ± 0.08** | 19.7/27 | 1.3 | **1.05 ± 0.04** | 41 | 11.1 | 20.7 | 0.29 | 2,245 | 3,614 | 2,257 | 15,368 | 0.38 | 0.872 |
| 0.6 | 0.70 ± 0.04 | 19.0/27 | 1.3 | 0.89 ± 0.12 | 35 | 12.1 | 18.0 | 0.26 | 1,718 | 4,141 | 1,233 | 16,392 | 0.29 | 0.930 |
| 0.7 | 0.67 ± 0.00 | 18.0/27 | 0.3 | 0.77 ± 0.00 | 30 | 11.6 | 14.7 | 0.23 | 1,005 | 4,854 | 629 | 16,996 | 0.17 | 0.964 |
| 0.8 | 0.53 ± 0.08 | 14.3/27 | 0.0 | 0.54 ± 0.08 | 21 | 10.2 | 11.3 | 0.16 | 490 | 5,369 | 317 | 17,308 | 0.08 | 0.982 |
| 0.9 | 0.27 ± 0.02 | 7.3/27 | 0.3 | 0.26 ± 0.04 | 10 | 10.5 | 6.7 | 0.08 | 140 | 5,719 | 126 | 17,499 | 0.02 | 0.993 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb12_06 @ 1665 s | 3/3 (16′) | 3/3 (9′) | 3/3 (9′) | 2/3 (5′) | 2/3 (5′) | 2/3 (5′) | 2/3 (5′) | 1/3 (9′) | 0/3 |
| chb12_06 @ 3415 s | 0/3 | 2/3 (15′) | 2/3 (17′) | 3/3 (15′) | 3/3 (16′) | 3/3 (13′) | 3/3 (14′) | 3/3 (15′) | 3/3 (14′) |
| chb12_08 @ 1426 s | 0/3 | 1/3 (12′) | 2/3 (15′) | 2/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (18′) | 3/3 (18′) | 3/3 (16′) |
| chb12_08 @ 1591 s | 0/3 | 3/3 (7′) | 3/3 (6′) | 3/3 (2′) | 3/3 (2′) | 2/3 (17′) | 3/3 (18′) | 3/3 (19′) | 2/3 (18′) |
| chb12_08 @ 1957 s | 0/3 | 3/3 (12′) | 3/3 (9′) | 3/3 (9′) | 3/3 (8′) | 3/3 (7′) | 3/3 (5′) | 3/3 (4′) | 1/3 (1′) |
| chb12_08 @ 2798 s | 0/3 | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (19′) | 3/3 (18′) | 2/3 (14′) |
| chb12_09 @ 3082 s | 0/3 | 1/3 (1′) | 1/3 (8′) | 2/3 (9′) | 2/3 (13′) | 2/3 (16′) | 3/3 (15′) | 2/3 (2′) | 2/3 (0′) |
| chb12_09 @ 3503 s | 0/3 | 3/3 (5′) | 3/3 (6′) | 3/3 (11′) | 3/3 (14′) | 3/3 (14′) | 3/3 (16′) | 3/3 (9′) | 3/3 (7′) |
| chb12_10 @ 593 s | 0/3 | 0/3 | 0/3 | 1/3 (0′) | 1/3 (0′) | 1/3 (6′) | 2/3 (5′) | 1/3 (0′) | 0/3 |
| chb12_10 @ 811 s | 0/3 | 0/3 | 0/3 | 1/3 (4′) | 2/3 (4′) | 3/3 (5′) | 3/3 (7′) | 2/3 (2′) | 1/3 (3′) |
| chb12_11 @ 1085 s | 1/3 (12′) | 3/3 (7′) | 2/3 (7′) | 1/3 (7′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb12_23 @ 253 s | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb12_23 @ 425 s | 1/3 (2′) | 2/3 (2′) | 2/3 (2′) | 2/3 (2′) | 1/3 (2′) | 0/3 | 0/3 | 0/3 | 0/3 |
| chb12_23 @ 630 s | 1/3 (5′) | 3/3 (5′) | 3/3 (5′) | 3/3 (5′) | 3/3 (3′) | 3/3 (2′) | 0/3 | 0/3 | 0/3 |
| chb12_33 @ 2185 s | 0/3 | 1/3 (12′) | 1/3 (11′) | 1/3 (11′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb12_33 @ 2427 s | 0/3 | 3/3 (7′) | 3/3 (7′) | 2/3 (9′) | 1/3 (0′) | 0/3 | 0/3 | 0/3 | 0/3 |
| chb12_36 @ 653 s | 1/3 (7′) | 2/3 (6′) | 2/3 (3′) | 3/3 (4′) | 2/3 (3′) | 2/3 (2′) | 1/3 (0′) | 0/3 | 0/3 |
| chb12_38 @ 1548 s | 0/3 | 2/3 (9′) | 2/3 (6′) | 1/3 (10′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb12_38 @ 2798 s | 1/3 (19′) | 2/3 (19′) | 3/3 (20′) | 3/3 (19′) | 3/3 (16′) | 3/3 (16′) | 2/3 (19′) | 1/3 (19′) | 0/3 |
| chb12_38 @ 2966 s | 0/3 | 2/3 (19′) | 3/3 (19′) | 3/3 (13′) | 3/3 (14′) | 3/3 (13′) | 2/3 (4′) | 0/3 | 0/3 |
| chb12_38 @ 3146 s | 0/3 | 2/3 (10′) | 3/3 (19′) | 3/3 (16′) | 3/3 (14′) | 3/3 (13′) | 3/3 (6′) | 3/3 (3′) | 0/3 |
| chb12_38 @ 3364 s | 0/3 | 3/3 (9′) | 3/3 (16′) | 3/3 (19′) | 3/3 (18′) | 3/3 (17′) | 3/3 (9′) | 3/3 (6′) | 0/3 |
| chb12_42 @ 699 s | 1/3 (7′) | 1/3 (6′) | 2/3 (6′) | 2/3 (6′) | 3/3 (6′) | 3/3 (5′) | 3/3 (4′) | 1/3 (3′) | 0/3 |
| chb12_42 @ 945 s | 1/3 (11′) | 1/3 (10′) | 2/3 (11′) | 2/3 (10′) | 3/3 (10′) | 3/3 (9′) | 3/3 (8′) | 3/3 (5′) | 1/3 (3′) |
| chb12_42 @ 1170 s | 1/3 (15′) | 1/3 (14′) | 2/3 (14′) | 2/3 (14′) | 3/3 (14′) | 3/3 (13′) | 3/3 (12′) | 3/3 (9′) | 1/3 (7′) |
| chb12_42 @ 1676 s | 0/3 | 1/3 (0′) | 1/3 (17′) | 3/3 (10′) | 3/3 (11′) | 3/3 (18′) | 3/3 (18′) | 3/3 (17′) | 2/3 (12′) |
| chb12_42 @ 2213 s | 0/3 | 1/3 (9′) | 1/3 (9′) | 3/3 (14′) | 3/3 (17′) | 3/3 (19′) | 3/3 (19′) | 2/3 (17′) | 1/3 (17′) |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 15,802 (79%) | 2,430 (12%) | 161 (1%) | 1,578 (8%) | 19,971 |
| **Preictal** | 1,310 (42%) | 1,076 (34%) | 63 (2%) | 695 (22%) | 3,144 |
| **Ictal** | 329 (34%) | 236 (24%) | 242 (25%) | 162 (17%) | 969 |
| **Postictal** | 980 (50%) | 689 (35%) | 71 (4%) | 219 (11%) | 1,959 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 18,579 (85%) | 3,119 (14%) | 232 (1%) | 21,930 |
| **Preictal** | 2,005 (64%) | 1,076 (34%) | 63 (2%) | 3,144 |
| **Ictal** | 491 (51%) | 236 (24%) | 242 (25%) | 969 |

Macro-F1 per seed — 4-class: 42: 0.396, 123: 0.374, 2026: 0.373 · 3-class: 42: 0.502, 123: 0.480, 2026: 0.488

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 5,209 (78%) | 792 (12%) | 48 (1%) | 608 (9%) | 6,657 |
| **Preictal** | 402 (38%) | 369 (35%) | 18 (2%) | 259 (25%) | 1,048 |
| **Ictal** | 111 (34%) | 82 (25%) | 85 (26%) | 45 (14%) | 323 |
| **Postictal** | 312 (48%) | 219 (34%) | 19 (3%) | 103 (16%) | 653 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 5,290 (79%) | 944 (14%) | 51 (1%) | 372 (6%) | 6,657 |
| **Preictal** | 463 (44%) | 368 (35%) | 17 (2%) | 200 (19%) | 1,048 |
| **Ictal** | 109 (34%) | 83 (26%) | 77 (24%) | 54 (17%) | 323 |
| **Postictal** | 351 (54%) | 209 (32%) | 34 (5%) | 59 (9%) | 653 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 5,303 (80%) | 694 (10%) | 62 (1%) | 598 (9%) | 6,657 |
| **Preictal** | 445 (42%) | 339 (32%) | 28 (3%) | 236 (23%) | 1,048 |
| **Ictal** | 109 (34%) | 71 (22%) | 80 (25%) | 63 (20%) | 323 |
| **Postictal** | 317 (49%) | 261 (40%) | 18 (3%) | 57 (9%) | 653 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 2,245 | FN 3,614 |
| normal (outside every exclusion zone) | FP 2,257 | TN 15,368 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

41 counted false alarms over 3 seeds (13.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 35 (85%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 7 (17%) |
| short: ≤ 2 decisions (≤ 16 s) | 7 (17%) |
| still ON at the end of the file | 1 (2%) |
| category: pre-onset 20-60 min (just outside the warning window) | 24 (59%) |
| category: interictal (> 60 min from any seizure) | 9 (22%) |
| category: post-seizure 10-60 min after offset | 6 (15%) |
| category: file start (<= 5 min after the first decision) | 2 (5%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 5,875 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 30 (73%) | 28% | 69% |
| file-level state (the whole file differs from the fold) | 2 (5%) | 62% | 5% |
| no input beyond normal variation | 9 (22%) | 10% | 26% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 6 (15%) | 24% | 15% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 8 (20%) | 66% | 13% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 1 (2%) | 2% | 8% |
| flag: slowing (an input of that kind rises, \|z\| ≥ 4) | 1 (2%) | 43% | 2% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 16 (39%) | 33% | 63% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 6 (IQR 4–20); warnings that hit median 8 (IQR 3–26).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.73 | 1.05 |
| 2 | 0.74 | 1.07 |
| 3 | 0.69 | 1.07 |
| 4 | 0.65 | 1.00 |
| 5 | 0.67 | 0.97 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 27 | 10.9 | 2.47 |
| 04-08 | 13 | 8.5 | 1.53 |
| 08-12 | 1 | 8.6 | 0.12 |
| 12-16 | 0 | 4.7 | 0.00 |
| 16-20 | 0 | 0.0 | n/a |
| 20-24 | 0 | 6.4 | 0.00 |

**Files with most false alarms**: chb12_35 8, chb12_40 7, chb12_37 6, chb12_09 5, chb12_10 5, chb12_39 3, chb12_41 3, chb12_08 2

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| F4-C4_higuchi_fd | -1.73 | 0.12 | -2.75 | 0.19 | 0.014 |
| F4-C4_kurtosis | 1.66 | 0.02 | 1.33 | 0.09 | 0.132 |
| T7-FT9_kurtosis | 1.63 | 0.17 | 1.22 | 0.14 | 0.221 |
| FT10-T8_kurtosis | 1.57 | 0.12 | 0.09 | 0.00 | 0.218 |
| T7-FT9_theta_beta_ratio | 1.52 | 0.02 | 2.86 | 0.14 | 0.008 |
| T7-FT9_beta_alpha_ratio | -1.42 | 0.02 | -2.69 | 0.16 | 0.005 |
| F8-T8_beta_alpha_ratio | -1.42 | 0.00 | -2.25 | 0.05 | 0.004 |
| T7-P7_theta_beta_ratio | 1.29 | 0.00 | 2.65 | 0.31 | 0.011 |
| P8-O2_gamma_beta_ratio | -1.23 | 0.00 | -1.81 | 0.05 | 0.006 |
| T8-P8-0_beta_alpha_ratio | -1.21 | 0.00 | -2.00 | 0.24 | 0.000 |
| T7-P7_higuchi_fd | -1.20 | 0.02 | -2.73 | 0.19 | 0.025 |
| F8-T8_theta_beta_ratio | 1.18 | 0.00 | 2.39 | 0.10 | 0.005 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 85% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- 59% fall 20–60 min before a seizure: possibly real but too-early warnings. The pre-declared SOP-30 re-score (secondary) would show how many become hits.
- False-alarm rate depends on time of day (highest 00-04 h: 2.47/h, lowest 12-16 h: 0.00/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.69 @ 1.07 FA/h vs 0.73 @ 1.05 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb12_09 | 8.0 | 3.87 | 0.74 | preictal-like | pre-onset 20-60 min | 0.7 | 1.9 | transient | spiky/transient | T7-FT9_kurtosis +5.4*; F4-C4_kurtosis +3.9; T7-P7_hjorth_activity -2.4 |
| 3/3 | chb12_09 | 9.5 | 1.60 | 0.69 | preictal-like | pre-onset 20-60 min | 0.7 | 1.9 | transient | spiky/transient | F4-C4_kurtosis +7.8*; T8-P8-0_kurtosis +4.3*; F4-C4_theta_alpha_ratio +3.6 |
| 3/3 | chb12_09 | 29.5 | 22.67 | 0.99 | preictal-like | pre-onset 20-60 min | 0.4 | 2.3 | transient | complexity | P8-O2_hjorth_complexity +4.1*; F4-C4_beta_alpha_ratio -3.8; T7-P7_kurtosis +3.7 |
| 3/3 | chb12_10 | 33.5 | 1.73 | 0.64 | preictal-like | pre-onset 20-60 min | 0.8 | 3.4 | no input beyond normal variation | - | F4-C4_kurtosis +2.8; FP1-F7_gamma_beta_ratio -2.6; F8-T8_theta_alpha_ratio -2.5 |
| 3/3 | chb12_35 | 33.6 | 0.13 | 0.54 | preictal-like | pre-onset 20-60 min | 0.6 | 0.7 | transient | - | FP1-F7_kurtosis +2.5; F4-C4_zero_crossing_rate -2.1; T7-FT9_beta_alpha_ratio -2.0 |
| 3/3 | chb12_37 | 18.3 | 7.20 | 0.99 | ictal-like | interictal | 1.1 | 2.5 | no input beyond normal variation | - | FT10-T8_theta_beta_ratio +2.4; T8-P8-0_higuchi_fd -2.4; F4-C4_kurtosis +2.3 |
| 3/3 | chb12_39 | 51.8 | 1.60 | 0.58 | preictal-like | post-seizure 10-60 min after offset | 2.3 | 5.0 | transient | - | FT10-T8_theta_alpha_ratio +3.7; F8-T8_theta_alpha_ratio +3.6; F8-T8_theta_beta_ratio +3.4 |
| 3/3 | chb12_39 | 53.4 | 6.67 | 0.86 | preictal-like | post-seizure 10-60 min after offset | 2.3 | 5.1 | transient | complexity | F4-C4_higuchi_fd -4.0*; F4-C4_theta_beta_ratio +4.0; F4-C4_theta_alpha_ratio +3.3 |
| 3/3 | chb12_40 | 16.2 | 0.80 | 0.96 | ictal-like | interictal | 1.9 | 5.5 | transient | amplitude | P8-O2_hjorth_activity +5.0*; FT10-T8_hjorth_activity +4.9*; FP1-F7_zero_crossing_rate -4.7* |
| 3/3 | chb12_40 | 38.6 | 0.67 | 0.55 | preictal-like | interictal | 1.6 | 5.8 | transient | spiky/transient | T7-FT9_kurtosis +10.9*; FT10-T8_kurtosis +4.9*; P8-O2_zero_crossing_rate -3.0 |
| 3/3 | chb12_41 | 49.9 | 0.67 | 0.59 | preictal-like | pre-onset 20-60 min | 0.4 | 7.0 | transient | complexity,slowing | T7-FT9_higuchi_fd -10.7*; T8-P8-0_higuchi_fd -7.4*; T7-P7_higuchi_fd -6.9* |
| 2/3 | chb12_08 | 58.7 | 0.80 | 0.69 | preictal-like | pre-onset 20-60 min | 0.9 | 1.8 | file-level state | complexity | F4-C4_higuchi_fd -4.5*; T7-P7_beta_alpha_ratio -4.2*; FT10-T8_zero_crossing_rate -3.6 |
| 2/3 | chb12_10 | 27.9 | 0.67 | 0.53 | preictal-like | pre-onset 20-60 min | 0.8 | 3.3 | no input beyond normal variation | - | FP1-F7_gamma_beta_ratio -3.1; P8-O2_theta_alpha_ratio -2.6; P8-O2_hjorth_activity -2.3 |
| 2/3 | chb12_10 | 44.3 | 2.67 | 0.76 | preictal-like | pre-onset 20-60 min | 0.6 | 3.5 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +8.6*; T7-FT9_hjorth_activity +5.4*; FT10-T8_kurtosis +4.7* |
| 2/3 | chb12_10 | 52.3 | 1.33 | 0.51 | preictal-like | pre-onset 20-60 min | 0.4 | 3.7 | transient | - | F4-C4_beta_alpha_ratio +3.2; P8-O2_zero_crossing_rate -3.0; F8-T8_zero_crossing_rate -3.0 |
| 2/3 | chb12_35 | 15.6 | 0.13 | 0.50 | preictal-like | pre-onset 20-60 min | 0.9 | 0.4 | transient | spiky/transient | T7-P7_kurtosis +7.3*; T8-P8-0_kurtosis +6.1*; F8-T8_kurtosis +3.8 |
| 2/3 | chb12_35 | 28.8 | 0.67 | 0.58 | preictal-like | pre-onset 20-60 min | 0.7 | 0.7 | transient | - | T7-FT9_kurtosis +3.8; P8-O2_kurtosis +2.5; F4-C4_kurtosis +2.5 |
| 2/3 | chb12_35 | 46.4 | 0.67 | 0.56 | preictal-like | pre-onset 20-60 min | 0.4 | 0.9 | transient | spiky/transient | F8-T8_kurtosis +7.0*; FT10-T8_kurtosis +3.8; F4-C4_kurtosis +2.8 |
| 2/3 | chb12_35 | 49.8 | 0.27 | 0.63 | preictal-like | pre-onset 20-60 min | 0.3 | 1.0 | transient | - | F4-C4_kurtosis +3.6; FT10-T8_kurtosis +2.7; F8-T8_zero_crossing_rate -2.6 |
| 2/3 | chb12_37 | 4.8 | 5.07 | 0.83 | preictal-like | post-seizure 10-60 min after offset | 1.4 | 2.2 | transient | spiky/transient | T7-FT9_kurtosis +8.3*; T7-P7_kurtosis +7.8*; FT10-T8_kurtosis +5.0* |
| 2/3 | chb12_37 | 5.1 | 5.87 | 0.79 | preictal-like | post-seizure 10-60 min after offset | 1.4 | 2.3 | transient | spiky/transient | T7-FT9_kurtosis +8.3*; T7-P7_kurtosis +7.8*; FT10-T8_kurtosis +5.0* |
| 2/3 | chb12_37 | 15.1 | 0.93 | 0.69 | preictal-like | interictal | 1.2 | 2.4 | transient | amplitude,complexity,fast/EMG-like,spiky/transient | F8-T8_kurtosis +8.3*; T7-FT9_kurtosis +6.0*; FT10-T8_hjorth_activity +5.3* |
| 2/3 | chb12_40 | 4.7 | 1.20 | 0.89 | ictal-like | file start | 2.1 | 5.3 | no input beyond normal variation | - | FT10-T8_theta_alpha_ratio -3.5; F4-C4_theta_alpha_ratio -3.1; P8-O2_beta_alpha_ratio -2.8 |
| 2/3 | chb12_40 | 33.6 | 2.27 | 0.58 | preictal-like | interictal | 1.6 | 5.8 | no input beyond normal variation | - | T7-FT9_theta_alpha_ratio -3.0; F4-C4_beta_alpha_ratio -2.8; T8-P8-0_gamma_beta_ratio -2.6 |
| 2/3 | chb12_41 | 21.8 | 0.53 | 0.54 | preictal-like | pre-onset 20-60 min | 0.8 | 6.5 | no input beyond normal variation | - | FP1-F7_beta_alpha_ratio +2.6; FT10-T8_gamma_beta_ratio +2.3; F4-C4_kurtosis +2.1 |
| 1/3 | chb12_09 | 4.8 | 0.67 | 0.52 | preictal-like | pre-onset 20-60 min | 0.8 | 1.9 | transient | spiky/transient | T8-P8-0_kurtosis +5.6*; F4-C4_gamma_beta_ratio -2.4; FP1-F7_gamma_beta_ratio -2.0 |
| 1/3 | chb12_20 | 37.9 | 0.40 | 0.59 | ictal-like | interictal | 1.6 | 10.6 | transient | - | T7-FT9_kurtosis +3.2; T7-P7_beta_alpha_ratio -2.6; T7-P7_theta_alpha_ratio +2.4 |
| 1/3 | chb12_36 | 47.8 | 0.27 | 0.53 | preictal-like | post-seizure 10-60 min after offset | 1.6 | 2.0 | transient | spiky/transient | FT10-T8_kurtosis +26.8*; T7-P7_kurtosis +6.1*; P8-O2_kurtosis +5.0* |
| 1/3 | chb12_37 | 43.6 | 1.33 | 0.73 | preictal-like | pre-onset 20-60 min | 0.7 | 2.9 | no input beyond normal variation | - | T8-P8-0_higuchi_fd -3.4; T7-P7_higuchi_fd -3.4; T7-FT9_kurtosis +3.0 |
| 1/3 | chb12_37 | 56.7 | 0.40 | 0.60 | preictal-like | pre-onset 20-60 min | 0.5 | 3.1 | transient | spiky/transient | T7-FT9_kurtosis +5.6*; T8-P8-0_kurtosis +3.3; T7-P7_hjorth_activity +2.7 |
| 1/3 | chb12_41 | 11.5 | 0.27 | 0.52 | preictal-like | interictal | 1.0 | 6.4 | transient | spiky/transient | P8-O2_kurtosis +4.6*; FP1-F7_kurtosis +3.3; FT10-T8_zero_crossing_rate -2.7 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
