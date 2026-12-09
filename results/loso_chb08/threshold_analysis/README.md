# Threshold analysis — chb08

Run: `results/loso_chb08` · folds 5 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/5 | 5.0 | 0.77 ± 0.10 | 37 | n/a | 5.0 | 0.23 | 2,595 | 0 | 11,696 | 9,859 | 1.00 | 0.457 |
| 0.2 | 0.80 ± 0.20 | 4.0/5 | 1.0 | 1.23 ± 0.30 | 59 | 15.8 | 5.0 | 0.34 | 1,815 | 780 | 5,301 | 16,254 | 0.70 | 0.754 |
| 0.3 | 0.80 ± 0.20 | 4.0/5 | 0.3 | 1.09 ± 0.20 | 52 | 16.0 | 5.0 | 0.30 | 1,445 | 1,150 | 4,196 | 17,359 | 0.56 | 0.805 |
| 0.4 | 0.87 ± 0.23 | 4.3/5 | 0.0 | 1.04 ± 0.10 | 50 | 14.4 | 5.0 | 0.29 | 1,103 | 1,492 | 3,166 | 18,389 | 0.43 | 0.853 |
| **0.5** | **0.73 ± 0.12** | 3.7/5 | 0.0 | **0.86 ± 0.07** | 41 | 15.6 | 5.0 | 0.25 | 766 | 1,829 | 2,266 | 19,289 | 0.30 | 0.895 |
| 0.6 | 0.53 ± 0.12 | 2.7/5 | 0.0 | 0.67 ± 0.10 | 32 | 12.0 | 5.0 | 0.20 | 504 | 2,091 | 1,348 | 20,207 | 0.19 | 0.937 |
| 0.7 | 0.47 ± 0.12 | 2.3/5 | 0.0 | 0.52 ± 0.10 | 25 | 11.6 | 5.0 | 0.16 | 330 | 2,265 | 608 | 20,947 | 0.13 | 0.972 |
| 0.8 | 0.20 ± 0.20 | 1.0/5 | 0.0 | 0.29 ± 0.07 | 14 | 11.2 | 5.0 | 0.09 | 254 | 2,341 | 133 | 21,422 | 0.10 | 0.994 |
| 0.9 | 0.07 ± 0.12 | 0.3/5 | 0.0 | 0.02 ± 0.04 | 1 | 1.4 | 5.0 | 0.01 | 227 | 2,368 | 2 | 21,553 | 0.09 | 1.000 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb08_02 @ 2670 s | 0/3 | 3/3 (15′) | 2/3 (15′) | 2/3 (15′) | 1/3 (14′) | 1/3 (12′) | 1/3 (12′) | 1/3 (11′) | 0/3 |
| chb08_05 @ 2856 s | 0/3 | 1/3 (19′) | 3/3 (16′) | 3/3 (15′) | 3/3 (17′) | 3/3 (11′) | 3/3 (9′) | 1/3 (6′) | 0/3 |
| chb08_11 @ 2988 s | 0/3 | 3/3 (14′) | 2/3 (13′) | 2/3 (12′) | 2/3 (15′) | 1/3 (18′) | 1/3 (15′) | 0/3 | 0/3 |
| chb08_13 @ 2417 s | 0/3 | 2/3 (17′) | 2/3 (19′) | 3/3 (17′) | 3/3 (15′) | 2/3 (15′) | 2/3 (14′) | 1/3 (14′) | 1/3 (1′) |
| chb08_21 @ 2083 s | 0/3 | 3/3 (17′) | 3/3 (16′) | 3/3 (11′) | 2/3 (15′) | 1/3 (5′) | 0/3 | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 19,469 (86%) | 1,971 (9%) | 132 (1%) | 1,108 (5%) | 22,680 |
| **Preictal** | 762 (76%) | 227 (23%) | 7 (1%) | 12 (1%) | 1,008 |
| **Ictal** | 108 (23%) | 24 (5%) | 276 (60%) | 54 (12%) | 462 |
| **Postictal** | 264 (25%) | 1 (0%) | 105 (10%) | 689 (65%) | 1,059 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 21,530 (91%) | 1,972 (8%) | 237 (1%) | 23,739 |
| **Preictal** | 774 (77%) | 227 (23%) | 7 (1%) | 1,008 |
| **Ictal** | 162 (35%) | 24 (5%) | 276 (60%) | 462 |

Macro-F1 per seed — 4-class: 42: 0.514, 123: 0.504, 2026: 0.540 · 3-class: 42: 0.545, 123: 0.519, 2026: 0.574

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,429 (85%) | 679 (9%) | 43 (1%) | 409 (5%) | 7,560 |
| **Preictal** | 234 (70%) | 90 (27%) | 3 (1%) | 9 (3%) | 336 |
| **Ictal** | 34 (22%) | 10 (6%) | 95 (62%) | 15 (10%) | 154 |
| **Postictal** | 66 (19%) | 1 (0%) | 55 (16%) | 231 (65%) | 353 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,565 (87%) | 604 (8%) | 59 (1%) | 332 (4%) | 7,560 |
| **Preictal** | 280 (83%) | 51 (15%) | 2 (1%) | 3 (1%) | 336 |
| **Ictal** | 40 (26%) | 4 (3%) | 92 (60%) | 18 (12%) | 154 |
| **Postictal** | 81 (23%) | 0 (0%) | 45 (13%) | 227 (64%) | 353 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,475 (86%) | 688 (9%) | 30 (0%) | 367 (5%) | 7,560 |
| **Preictal** | 248 (74%) | 86 (26%) | 2 (1%) | 0 (0%) | 336 |
| **Ictal** | 34 (22%) | 10 (6%) | 89 (58%) | 21 (14%) | 154 |
| **Postictal** | 117 (33%) | 0 (0%) | 5 (1%) | 231 (65%) | 353 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 766 | FN 1,829 |
| normal (outside every exclusion zone) | FP 2,266 | TN 19,289 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

41 counted false alarms over 3 seeds (13.7 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 30 (73%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 3 (7%) |
| short: ≤ 2 decisions (≤ 16 s) | 9 (22%) |
| still ON at the end of the file | 1 (2%) |
| category: interictal (> 60 min from any seizure) | 19 (46%) |
| category: pre-onset 20-60 min (just outside the warning window) | 17 (41%) |
| category: post-seizure 10-60 min after offset | 3 (7%) |
| category: file start (<= 5 min after the first decision) | 1 (2%) |
| category: file end (last 2 min) | 1 (2%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 7,185 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 30 (73%) | 85% | 71% |
| file-level state (the whole file differs from the fold) | 6 (15%) | 6% | 6% |
| no input beyond normal variation | 5 (12%) | 9% | 23% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 4 (10%) | 2% | 2% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 4 (10%) | 32% | 8% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 4 (10%) | 17% | 5% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 35 (85%) | 83% | 66% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 4 (IQR 3–6); warnings that hit median 4 (IQR 3–14).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.73 | 0.86 |
| 2 | 0.67 | 0.84 |
| 3 | 0.60 | 0.79 |
| 4 | 0.60 | 0.73 |
| 5 | 0.53 | 0.71 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 0 | 11.2 | 0.00 |
| 04-08 | 5 | 9.4 | 0.53 |
| 08-12 | 6 | 7.5 | 0.80 |
| 12-16 | 12 | 10.8 | 1.12 |
| 16-20 | 2 | 0.9 | 2.10 |
| 20-24 | 16 | 8.0 | 1.99 |

**Files with most false alarms**: chb08_10 7, chb08_29 7, chb08_24 6, chb08_12 5, chb08_20 4, chb08_05 3, chb08_13 3, chb08_02 2

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| T7-FT9_kurtosis | 5.32 | 0.32 | 4.25 | 0.26 | 0.212 |
| P8-O2_kurtosis | 5.31 | 0.54 | 3.58 | 0.30 | 0.171 |
| T8-P8-0_kurtosis | 3.75 | 0.34 | 3.44 | 0.32 | 0.194 |
| FP1-F7_kurtosis | 3.27 | 0.29 | 4.00 | 0.34 | 0.162 |
| FT10-T8_kurtosis | 2.64 | 0.15 | 4.99 | 0.32 | 0.177 |
| F4-C4_kurtosis | 2.35 | 0.24 | 5.61 | 0.51 | 0.168 |
| F8-T8_kurtosis | 2.23 | 0.20 | 3.55 | 0.36 | 0.147 |
| F4-C4_beta_alpha_ratio | 2.10 | 0.05 | 2.45 | 0.06 | 0.019 |
| F4-C4_theta_beta_ratio | -1.99 | 0.02 | -2.72 | 0.09 | 0.018 |
| F4-C4_hjorth_complexity | -1.98 | 0.07 | -3.21 | 0.30 | 0.042 |
| F4-C4_hjorth_mobility | 1.81 | 0.02 | 2.53 | 0.06 | 0.023 |
| T7-P7_kurtosis | 1.61 | 0.07 | 1.57 | 0.13 | 0.162 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 73% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- 41% fall 20–60 min before a seizure: possibly real but too-early warnings. The pre-declared SOP-30 re-score (secondary) would show how many become hits.
- False-alarm rate depends on time of day (highest 20-24 h: 1.99/h, lowest 00-04 h: 0.00/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.60 @ 0.79 FA/h vs 0.73 @ 0.86 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb08_05 | 21.9 | 0.40 | 0.59 | preictal-like | pre-onset 20-60 min | 0.4 | 15.8 | file-level state | spiky/transient | F4-C4_kurtosis +4.8*; F8-T8_kurtosis +4.2*; F4-C4_hjorth_complexity -3.4 |
| 3/3 | chb08_05 | 23.2 | 0.80 | 0.64 | preictal-like | pre-onset 20-60 min | 0.4 | 15.9 | file-level state | complexity,spiky/transient | FT10-T8_kurtosis +5.8*; F4-C4_kurtosis +5.2*; FP1-F7_kurtosis +4.2* |
| 3/3 | chb08_10 | 25.5 | 0.27 | 0.51 | preictal-like | interictal | 1.4 | 20.0 | transient | spiky/transient | F4-C4_kurtosis +5.1*; P8-O2_kurtosis +4.9*; F8-T8_kurtosis +4.5* |
| 3/3 | chb08_10 | 40.4 | 0.40 | 0.65 | preictal-like | interictal | 1.2 | 20.3 | no input beyond normal variation | - | FP1-F7_theta_beta_ratio -3.1; P8-O2_theta_alpha_ratio -2.4; FP1-F7_beta_alpha_ratio +2.3 |
| 3/3 | chb08_10 | 41.6 | 9.20 | 0.80 | preictal-like | interictal | 1.1 | 20.3 | no input beyond normal variation | - | FP1-F7_kurtosis +2.7; F4-C4_hjorth_complexity -2.5; FP1-F7_hjorth_activity +2.4 |
| 3/3 | chb08_10 | 57.6 | 0.67 | 0.66 | preictal-like | pre-onset 20-60 min | 0.9 | 20.6 | transient | complexity,spiky/transient | P8-O2_kurtosis +13.8*; T7-FT9_kurtosis +13.5*; T8-P8-0_kurtosis +4.1* |
| 3/3 | chb08_12 | 51.6 | 2.00 | 0.74 | preictal-like | pre-onset 20-60 min | 0.8 | 22.5 | transient | spiky/transient | T7-P7_kurtosis +4.1*; FP1-F7_kurtosis +4.0; F4-C4_beta_alpha_ratio +3.9 |
| 3/3 | chb08_13 | 7.4 | 0.40 | 0.57 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | transient | - | T8-P8-0_kurtosis +3.9; F4-C4_hjorth_complexity -3.6; F4-C4_hjorth_mobility +3.5 |
| 3/3 | chb08_20 | 31.4 | 13.20 | 0.73 | preictal-like | interictal | 1.1 | 6.2 | transient | spiky/transient | T7-FT9_kurtosis +45.5*; FT10-T8_kurtosis +13.1*; F4-C4_kurtosis +4.9* |
| 3/3 | chb08_24 | 17.5 | 0.67 | 0.62 | preictal-like | interictal | n/a | 9.9 | transient | spiky/transient | P8-O2_kurtosis +6.8*; T8-P8-0_kurtosis +4.3*; F4-C4_kurtosis +3.6 |
| 3/3 | chb08_24 | 33.2 | 0.27 | 0.53 | preictal-like | interictal | n/a | 10.2 | transient | spiky/transient | T8-P8-0_kurtosis +7.3*; F4-C4_kurtosis +6.6*; P8-O2_kurtosis +4.9* |
| 3/3 | chb08_24 | 45.9 | 4.80 | 0.69 | preictal-like | interictal | n/a | 10.4 | no input beyond normal variation | - | T7-P7_kurtosis +3.0; F8-T8_kurtosis +2.7; FP1-F7_theta_alpha_ratio +2.6 |
| 2/3 | chb08_02 | 9.6 | 0.80 | 0.82 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | amplitude,spiky/transient | T8-P8-0_kurtosis +10.1*; P8-O2_kurtosis +9.7*; T8-P8-0_hjorth_activity +5.6* |
| 2/3 | chb08_10 | 21.9 | 0.67 | 0.64 | preictal-like | interictal | 1.5 | 20.0 | no input beyond normal variation | - | FP1-F7_hjorth_complexity -3.0; FP1-F7_hjorth_activity +2.9; FP1-F7_hjorth_mobility +2.8 |
| 2/3 | chb08_13 | 4.3 | 1.33 | 0.59 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | file-level state | spiky/transient | FP1-F7_kurtosis +7.6*; F4-C4_beta_alpha_ratio +3.9; FP1-F7_theta_beta_ratio -3.4 |
| 2/3 | chb08_20 | 45.8 | 6.67 | 0.71 | preictal-like | pre-onset 20-60 min | 0.8 | 6.4 | transient | spiky/transient | T8-P8-0_kurtosis +12.3*; P8-O2_kurtosis +12.2*; T7-FT9_kurtosis +7.6* |
| 2/3 | chb08_29 | 9.1 | 0.40 | 0.57 | preictal-like | interictal | n/a | 14.0 | transient | spiky/transient | T7-FT9_kurtosis +8.3*; T7-FT9_hjorth_activity +3.9; FP1-F7_hjorth_complexity -2.9 |
| 2/3 | chb08_29 | 27.9 | 1.87 | 0.70 | preictal-like | interictal | n/a | 14.3 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +7.9*; T7-FT9_hjorth_activity +4.2*; T7-P7_kurtosis +3.3 |
| 2/3 | chb08_29 | 60.3 | 0.13 | 0.62 | preictal-like | file end | n/a | 14.9 | transient | spiky/transient | T7-FT9_kurtosis +7.8*; T8-P8-0_kurtosis +3.2; FP1-F7_gamma_beta_ratio +2.8 |
| 1/3 | chb08_10 | 13.8 | 0.13 | 0.54 | preictal-like | interictal | 1.6 | 19.8 | transient | amplitude,spiky/transient | P8-O2_kurtosis +12.8*; T7-FT9_kurtosis +10.0*; T7-FT9_hjorth_activity +5.2* |
| 1/3 | chb08_11 | 13.2 | 0.27 | 0.55 | preictal-like | pre-onset 20-60 min | 0.6 | 20.8 | file-level state | complexity,fast/EMG-like,spiky/transient | FP1-F7_kurtosis +7.8*; T8-P8-0_hjorth_complexity -7.4*; F4-C4_hjorth_complexity -6.7* |
| 1/3 | chb08_11 | 26.3 | 0.53 | 0.52 | preictal-like | pre-onset 20-60 min | 0.4 | 21.1 | file-level state | complexity,fast/EMG-like,spiky/transient | T8-P8-0_hjorth_complexity -7.8*; T7-FT9_hjorth_complexity -6.2*; FP1-F7_kurtosis +6.1* |
| 1/3 | chb08_12 | 12.4 | 0.40 | 0.62 | ictal-like | post-seizure 10-60 min after offset | 1.5 | 21.8 | transient | spiky/transient | P8-O2_kurtosis +5.4*; F4-C4_hjorth_complexity +3.5; FT10-T8_kurtosis +3.3 |
| 1/3 | chb08_12 | 38.2 | 0.67 | 0.60 | preictal-like | post-seizure 10-60 min after offset | 1.0 | 22.2 | transient | spiky/transient | FT10-T8_kurtosis +8.2*; P8-O2_kurtosis +5.4*; FP1-F7_kurtosis +3.5 |
| 1/3 | chb08_14 | 9.5 | 0.13 | 0.56 | ictal-like | post-seizure 10-60 min after offset | 7.4 | 23.8 | transient | spiky/transient | P8-O2_kurtosis +14.3*; T8-P8-0_kurtosis +5.8*; F4-C4_hjorth_complexity -2.5 |
| 1/3 | chb08_21 | 9.6 | 1.47 | 0.70 | preictal-like | pre-onset 20-60 min | 0.4 | 6.8 | transient | spiky/transient | T7-P7_kurtosis +4.5*; F4-C4_kurtosis +4.3*; P8-O2_kurtosis +4.1* |
| 1/3 | chb08_24 | 13.8 | 0.40 | 0.59 | preictal-like | interictal | n/a | 9.9 | transient | spiky/transient | T7-FT9_kurtosis +9.7*; P8-O2_kurtosis +8.6*; F8-T8_kurtosis +3.8 |
| 1/3 | chb08_29 | 4.7 | 0.40 | 0.56 | preictal-like | file start | n/a | 13.9 | transient | spiky/transient | T7-FT9_kurtosis +9.7*; FT10-T8_theta_alpha_ratio +3.1; F4-C4_kurtosis +3.0 |
| 1/3 | chb08_29 | 21.5 | 0.53 | 0.68 | preictal-like | interictal | n/a | 14.2 | transient | spiky/transient | P8-O2_kurtosis +7.0*; FT10-T8_kurtosis +5.9*; T8-P8-0_kurtosis +5.1* |
| 1/3 | chb08_29 | 23.6 | 0.67 | 0.59 | preictal-like | interictal | n/a | 14.2 | no input beyond normal variation | - | T7-FT9_kurtosis +3.2; F8-T8_kurtosis +2.2; FT10-T8_kurtosis +2.0 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
