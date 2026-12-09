# Threshold analysis — chb08

Run: `results/loso_chb08_chb08top` · folds 5 · seeds [42, 123, 2026] · smooth_k 3 · persist_n 1 · SOP 20 min · SPH 0 min · hysteresis 0.1 · cross-file zones on

> **Reporting rule:** primary = fixed threshold 0.5, secondary = val@1. This sweep is diagnostic — it shows the trade-off; do not report the best-looking row as a result (that would be choosing on test).

![sweep](fig_threshold_sweep.png)

## 1. Threshold sweep (strict event metric, mean ± SD over seeds)

| thr | strict sens | hits/seed | +early-pers. | FA/h | FAs (all seeds) | lead (min) | ictal det./seed | chance sens | dec. TP | dec. FN | dec. FP | dec. TN | dec. sens | dec. spec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.00 ± 0.00 | 0.0/5 | 5.0 | 0.73 ± 0.10 | 35 | n/a | 5.0 | 0.22 | 2,595 | 0 | 11,854 | 9,701 | 1.00 | 0.450 |
| 0.2 | 0.73 ± 0.12 | 3.7/5 | 1.3 | 1.29 ± 0.07 | 62 | 16.2 | 5.0 | 0.35 | 1,746 | 849 | 4,567 | 16,988 | 0.67 | 0.788 |
| 0.3 | 0.87 ± 0.23 | 4.3/5 | 0.3 | 1.21 ± 0.13 | 58 | 13.2 | 5.0 | 0.33 | 1,352 | 1,243 | 3,432 | 18,123 | 0.52 | 0.841 |
| 0.4 | 0.67 ± 0.12 | 3.3/5 | 0.3 | 0.98 ± 0.20 | 47 | 15.7 | 5.0 | 0.28 | 1,098 | 1,497 | 2,626 | 18,929 | 0.42 | 0.878 |
| **0.5** | **0.60 ± 0.00** | 3.0/5 | 0.0 | **0.77 ± 0.04** | 37 | 14.0 | 5.0 | 0.23 | 813 | 1,782 | 1,951 | 19,604 | 0.31 | 0.909 |
| 0.6 | 0.53 ± 0.12 | 2.7/5 | 0.0 | 0.71 ± 0.10 | 34 | 12.5 | 5.0 | 0.21 | 545 | 2,050 | 1,216 | 20,339 | 0.21 | 0.944 |
| 0.7 | 0.33 ± 0.12 | 1.7/5 | 0.0 | 0.54 ± 0.04 | 26 | 9.8 | 5.0 | 0.17 | 386 | 2,209 | 548 | 21,007 | 0.15 | 0.975 |
| 0.8 | 0.20 ± 0.20 | 1.0/5 | 0.0 | 0.44 ± 0.00 | 21 | 5.7 | 5.0 | 0.14 | 276 | 2,319 | 178 | 21,377 | 0.11 | 0.992 |
| 0.9 | 0.00 ± 0.00 | 0.0/5 | 0.0 | 0.13 ± 0.06 | 6 | n/a | 5.0 | 0.04 | 228 | 2,367 | 21 | 21,534 | 0.09 | 0.999 |

*chance sens* = 1 − exp(−FA/h × window length): what random alarms at the same rate would score. *dec.* columns = decision-level confusion (every 8-s decision; positive = inside [onset − SOP, offset], negative = outside every exclusion zone), summed over seeds.

Note: at thr 0.1 the OFF level (thr − hysteresis 0.1) is ≤ 0, so once ON an alarm never switches off: each file gives at most one alarm edge, and none if the state is already ON at the first decision (rule 4). Read those rows as degenerate, not as 'the model fails at low thresholds' — the same reason 0 and 1 are not swept.

## 2. Per seizure (warned in how many seeds; mean lead in minutes)

| seizure | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| chb08_02 @ 2670 s | 0/3 | 2/3 (17′) | 3/3 (15′) | 3/3 (17′) | 2/3 (16′) | 2/3 (15′) | 0/3 | 0/3 | 0/3 |
| chb08_05 @ 2856 s | 0/3 | 2/3 (17′) | 2/3 (16′) | 2/3 (15′) | 3/3 (12′) | 3/3 (14′) | 3/3 (12′) | 2/3 (7′) | 0/3 |
| chb08_11 @ 2988 s | 0/3 | 2/3 (16′) | 2/3 (13′) | 1/3 (20′) | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| chb08_13 @ 2417 s | 0/3 | 2/3 (18′) | 3/3 (18′) | 3/3 (18′) | 3/3 (18′) | 3/3 (9′) | 2/3 (2′) | 1/3 (3′) | 0/3 |
| chb08_21 @ 2083 s | 0/3 | 3/3 (14′) | 3/3 (5′) | 1/3 (4′) | 1/3 (4′) | 0/3 | 0/3 | 0/3 | 0/3 |

## 3. Confusion matrices (best checkpoints, test folds, argmax — threshold-free)

![confusion](fig_confusion.png)

**4 classes, summed over 3 seeds**

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 19,739 (87%) | 1,645 (7%) | 165 (1%) | 1,131 (5%) | 22,680 |
| **Preictal** | 745 (74%) | 255 (25%) | 1 (0%) | 7 (1%) | 1,008 |
| **Ictal** | 95 (21%) | 32 (7%) | 287 (62%) | 48 (10%) | 462 |
| **Postictal** | 321 (30%) | 1 (0%) | 82 (8%) | 655 (62%) | 1,059 |

**3 classes (Normal = Interictal + Postictal), summed over seeds**

| true \ predicted | Normal | Preictal | Ictal | total |
|---|---|---|---|---|
| **Normal** | 21,846 (92%) | 1,646 (7%) | 247 (1%) | 23,739 |
| **Preictal** | 752 (75%) | 255 (25%) | 1 (0%) | 1,008 |
| **Ictal** | 143 (31%) | 32 (7%) | 287 (62%) | 462 |

Macro-F1 per seed — 4-class: 42: 0.507, 123: 0.533, 2026: 0.543 · 3-class: 42: 0.543, 123: 0.577, 2026: 0.572

<details><summary>seed 42 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,518 (86%) | 588 (8%) | 58 (1%) | 396 (5%) | 7,560 |
| **Preictal** | 243 (72%) | 88 (26%) | 0 (0%) | 5 (1%) | 336 |
| **Ictal** | 32 (21%) | 10 (6%) | 94 (61%) | 18 (12%) | 154 |
| **Postictal** | 88 (25%) | 0 (0%) | 54 (15%) | 211 (60%) | 353 |

</details>

<details><summary>seed 123 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,576 (87%) | 545 (7%) | 44 (1%) | 395 (5%) | 7,560 |
| **Preictal** | 256 (76%) | 78 (23%) | 1 (0%) | 1 (0%) | 336 |
| **Ictal** | 32 (21%) | 10 (6%) | 96 (62%) | 16 (10%) | 154 |
| **Postictal** | 125 (35%) | 1 (0%) | 11 (3%) | 216 (61%) | 353 |

</details>

<details><summary>seed 2026 (4 classes)</summary>

| true \ predicted | Interictal | Preictal | Ictal | Postictal | total |
|---|---|---|---|---|---|
| **Interictal** | 6,645 (88%) | 512 (7%) | 63 (1%) | 340 (4%) | 7,560 |
| **Preictal** | 246 (73%) | 89 (26%) | 0 (0%) | 1 (0%) | 336 |
| **Ictal** | 31 (20%) | 12 (8%) | 97 (63%) | 14 (9%) | 154 |
| **Postictal** | 108 (31%) | 0 (0%) | 17 (5%) | 228 (65%) | 353 |

</details>

**Decision-level alarm confusion at thr 0.5 (summed over seeds)**

| | alarm ON | alarm OFF |
|---|---|---|
| warning-worthy (pre-onset window + seizure) | TP 813 | FN 1,782 |
| normal (outside every exclusion zone) | FP 1,951 | TN 19,604 |

## 4. False-alarm context at threshold 0.5

![false alarms](fig_false_alarms.png)

37 counted false alarms over 3 seeds (12.3 per seed).

| aspect | count (share) |
|---|---|
| systematic: same place (±2 min) in ≥ 2 seeds | 30 (81%) |
| driven by P(Ictal) > P(Preictal) ('ictal-like') | 6 (16%) |
| short: ≤ 2 decisions (≤ 16 s) | 12 (32%) |
| still ON at the end of the file | 0 (0%) |
| category: interictal (> 60 min from any seizure) | 21 (57%) |
| category: pre-onset 20-60 min (just outside the warning window) | 13 (35%) |
| category: post-seizure 10-60 min after offset | 2 (5%) |
| category: file start (<= 5 min after the first decision) | 1 (3%) |

**Input features around the alarm onset** — compare each share with the same rule applied to 7,185 random moments of normal EEG (*background*); only a share well above background means something. Hits = alarms that were correct warnings.

| features | false alarms | hits | background |
|---|---|---|---|
| transient (differs from the rest of its own file) | 31 (84%) | 73% | 71% |
| file-level state (the whole file differs from the fold) | 1 (3%) | 22% | 5% |
| no input beyond normal variation | 5 (14%) | 6% | 24% |
| flag: amplitude (an input of that kind rises, \|z\| ≥ 4) | 5 (14%) | 6% | 3% |
| flag: complexity (an input of that kind rises, \|z\| ≥ 4) | 8 (22%) | 39% | 10% |
| flag: fast/EMG-like (an input of that kind rises, \|z\| ≥ 4) | 4 (11%) | 12% | 5% |
| flag: spiky/transient (an input of that kind rises, \|z\| ≥ 4) | 29 (78%) | 80% | 66% |

*Deviating* input = robust z ≥ 4 (median/IQR of normal decisions; log scale for strictly positive inputs such as powers and ratios; most extreme value within ±2 decisions of the alarm onset). '*' in the episode table marks such inputs. *Transient* = deviates from its own file's normal EEG; *file-level state* = deviates only from the fold's.

Alarm duration (decisions of 8 s): false alarms median 5 (IQR 2–23); warnings that hit median 5 (IQR 3–12).

**Persistence re-score on TEST (diagnostic only — choose N on validation before using it):**

| persist_n | strict sens | FA/h |
|---|---|---|
| 1 | 0.60 | 0.77 |
| 2 | 0.53 | 0.77 |
| 3 | 0.53 | 0.77 |
| 4 | 0.47 | 0.75 |
| 5 | 0.47 | 0.69 |

**By clock time of day** (rate = false alarms / hours of normal EEG recorded in that slot)

| hours | false alarms | exposure (h, all seeds) | FA/h |
|---|---|---|---|
| 00-04 | 1 | 11.2 | 0.09 |
| 04-08 | 3 | 9.4 | 0.32 |
| 08-12 | 10 | 7.5 | 1.33 |
| 12-16 | 12 | 10.8 | 1.12 |
| 16-20 | 1 | 0.9 | 1.05 |
| 20-24 | 10 | 8.0 | 1.24 |

**Files with most false alarms**: chb08_24 8, chb08_29 5, chb08_02 4, chb08_10 4, chb08_05 3, chb08_12 3, chb08_13 3, chb08_20 3

**Inputs that deviate most at false alarms** (mean robust z vs normal decisions of the same fold; compare with true warnings)

| feature | FA mean z | FA share deviating | hit mean z | hit share deviating | background share deviating |
|---|---|---|---|---|---|
| C4-P4_kurtosis | 9.05 | 0.30 | 1.95 | 0.16 | 0.150 |
| P4-O2_kurtosis | 4.81 | 0.27 | 1.71 | 0.10 | 0.130 |
| FT10-T8_kurtosis | 3.44 | 0.30 | 4.88 | 0.29 | 0.177 |
| P3-O1_kurtosis | 3.41 | 0.24 | 1.79 | 0.12 | 0.135 |
| T7-FT9_kurtosis | 3.32 | 0.32 | 2.71 | 0.20 | 0.212 |
| T8-P8-0_kurtosis | 3.24 | 0.27 | 4.01 | 0.43 | 0.194 |
| F4-C4_kurtosis | 3.07 | 0.32 | 4.80 | 0.37 | 0.168 |
| F4-C4_hjorth_complexity | -2.19 | 0.05 | -3.18 | 0.25 | 0.042 |
| C4-P4_hjorth_complexity | -1.87 | 0.16 | -3.05 | 0.24 | 0.038 |
| F4-C4_beta_alpha_ratio | 1.73 | 0.03 | 2.66 | 0.12 | 0.019 |
| F4-C4_theta_beta_ratio | -1.71 | 0.00 | -2.80 | 0.02 | 0.018 |
| P3-O1_hjorth_complexity | -1.69 | 0.05 | -2.51 | 0.06 | 0.008 |

**Hypotheses to check (generated from the numbers above; nothing here is tuned on test):**

- 81% recur at the same place across seeds → caused by the data at those times, not by training noise; inspect those files first (table below).
- 35% fall 20–60 min before a seizure: possibly real but too-early warnings. The pre-declared SOP-30 re-score (secondary) would show how many become hits.
- False-alarm rate depends on time of day (highest 08-12 h: 1.33/h, lowest 00-04 h: 0.09/h) → consistent with a sleep/wake effect (hypothesis).
- Test-set diagnostic: persist_n 3 would give sens 0.53 @ 0.77 FA/h vs 0.60 @ 0.77 now.

**False-alarm episodes (most systematic first, max 40)**

| seeds | file | min | dur (min) | peak | driver | category | h to next sz | clock h | type | flags | top deviating inputs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/3 | chb08_02 | 7.9 | 1.20 | 0.62 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | spiky/transient | FT10-T8_kurtosis +7.3*; F4-C4_kurtosis +6.9*; T8-P8-0_kurtosis +3.8 |
| 3/3 | chb08_02 | 9.5 | 2.13 | 0.90 | preictal-like | pre-onset 20-60 min | 0.6 | 12.6 | transient | amplitude,complexity,fast/EMG-like,spiky/transient | C4-P4_kurtosis +29.8*; P4-O2_kurtosis +17.8*; T8-P8-0_kurtosis +10.1* |
| 3/3 | chb08_05 | 24.0 | 1.73 | 0.76 | preictal-like | pre-onset 20-60 min | 0.4 | 15.9 | transient | complexity,spiky/transient | T7-FT9_kurtosis +14.4*; C4-P4_kurtosis +13.1*; P4-O2_kurtosis +10.1* |
| 3/3 | chb08_10 | 27.2 | 0.53 | 0.54 | preictal-like | interictal | 1.4 | 20.1 | no input beyond normal variation | - | F4-C4_hjorth_complexity -3.2; P4-O2_beta_alpha_ratio +2.2; FT10-T8_theta_alpha_ratio -2.2 |
| 3/3 | chb08_12 | 46.3 | 0.80 | 0.81 | preictal-like | pre-onset 20-60 min | 0.9 | 22.4 | transient | spiky/transient | P3-O1_kurtosis +5.0*; T8-P8-0_kurtosis +3.2; P4-O2_kurtosis +3.2 |
| 3/3 | chb08_13 | 15.6 | 3.07 | 0.70 | preictal-like | pre-onset 20-60 min | 0.4 | 22.9 | no input beyond normal variation | - | F4-C4_hjorth_mobility +3.1; F4-C4_zero_crossing_rate +3.1; F4-C4_hjorth_complexity -3.0 |
| 3/3 | chb08_20 | 31.9 | 7.47 | 0.83 | preictal-like | interictal | 1.1 | 6.2 | transient | spiky/transient | C4-P4_kurtosis +13.3*; T7-FT9_kurtosis +8.8*; P3-O1_kurtosis +7.8* |
| 3/3 | chb08_24 | 17.5 | 5.47 | 0.87 | preictal-like | interictal | n/a | 9.9 | transient | complexity,spiky/transient | C4-P4_kurtosis +8.2*; T8-P8-0_kurtosis +4.3*; C4-P4_hjorth_complexity -4.1* |
| 3/3 | chb08_24 | 37.0 | 6.53 | 0.90 | preictal-like | interictal | n/a | 10.3 | transient | spiky/transient | P3-O1_kurtosis +26.3*; FT10-T8_kurtosis +12.0*; C4-P4_kurtosis +11.6* |
| 3/3 | chb08_24 | 37.1 | 6.27 | 0.92 | preictal-like | interictal | n/a | 10.3 | transient | spiky/transient | FT10-T8_kurtosis +12.0*; T7-FT9_kurtosis +6.2*; P7-O1_kurtosis +4.6* |
| 3/3 | chb08_29 | 26.7 | 0.27 | 0.52 | preictal-like | interictal | n/a | 14.3 | transient | complexity,spiky/transient | C4-P4_kurtosis +144.3*; P4-O2_kurtosis +46.3*; F4-C4_kurtosis +5.6* |
| 3/3 | chb08_29 | 28.7 | 0.27 | 0.56 | ictal-like | interictal | n/a | 14.3 | transient | spiky/transient | T7-FT9_kurtosis +11.9*; P3-O1_kurtosis +7.0*; C4-P4_theta_alpha_ratio +2.7 |
| 3/3 | chb08_29 | 50.3 | 0.67 | 0.70 | preictal-like | interictal | n/a | 14.7 | transient | spiky/transient | C4-P4_kurtosis +6.0*; P4-O2_kurtosis +5.6*; T7-FT9_kurtosis +4.7* |
| 2/3 | chb08_02 | 21.6 | 0.13 | 0.54 | preictal-like | pre-onset 20-60 min | 0.4 | 12.8 | transient | spiky/transient | F4-C4_kurtosis +13.4*; T7-FT9_kurtosis +6.5*; FT10-T8_kurtosis +5.9* |
| 2/3 | chb08_10 | 57.5 | 1.73 | 0.67 | preictal-like | pre-onset 20-60 min | 0.9 | 20.6 | transient | - | F4-C4_hjorth_complexity -4.0; T8-P8-0_kurtosis +3.9; P7-O1_kurtosis +3.5 |
| 2/3 | chb08_12 | 40.3 | 0.27 | 0.72 | preictal-like | post-seizure 10-60 min after offset | 1.0 | 22.3 | transient | spiky/transient | C4-P4_kurtosis +22.0*; P4-O2_kurtosis +21.6*; T8-P8-0_kurtosis +7.5* |
| 2/3 | chb08_13 | 4.2 | 4.80 | 0.71 | preictal-like | pre-onset 20-60 min | 0.6 | 22.7 | transient | spiky/transient | P3-O1_kurtosis +5.0*; F4-C4_beta_alpha_ratio +3.9; F4-C4_hjorth_mobility +3.3 |
| 2/3 | chb08_23 | 17.1 | 0.40 | 0.52 | ictal-like | interictal | n/a | 8.9 | transient | amplitude,spiky/transient | C4-P4_hjorth_activity +4.7*; FT10-T8_kurtosis +4.6*; F4-C4_hjorth_activity +4.0* |
| 2/3 | chb08_24 | 50.3 | 1.33 | 0.64 | preictal-like | interictal | n/a | 10.5 | transient | spiky/transient | C4-P4_kurtosis +7.7*; T8-P8-0_kurtosis +6.6*; P3-O1_kurtosis +5.6* |
| 2/3 | chb08_29 | 24.8 | 0.27 | 0.56 | ictal-like | interictal | n/a | 14.3 | transient | - | C4-P4_kurtosis +3.8; F4-C4_hjorth_activity +3.3; P7-O1_hjorth_activity +2.9 |
| 1/3 | chb08_05 | 19.8 | 0.40 | 0.54 | preictal-like | pre-onset 20-60 min | 0.5 | 15.8 | transient | complexity,spiky/transient | FT10-T8_kurtosis +21.0*; P4-O2_kurtosis +8.6*; F4-C4_kurtosis +7.8* |
| 1/3 | chb08_10 | 14.3 | 0.27 | 0.55 | preictal-like | interictal | 1.6 | 19.9 | transient | amplitude,spiky/transient | T7-FT9_kurtosis +7.0*; T7-FT9_hjorth_activity +4.7*; F4-C4_hjorth_complexity -3.6 |
| 1/3 | chb08_11 | 29.0 | 0.27 | 0.55 | preictal-like | pre-onset 20-60 min | 0.3 | 21.1 | transient | complexity,fast/EMG-like,spiky/transient | T8-P8-0_hjorth_complexity -8.0*; T7-FT9_hjorth_complexity -6.5*; T8-P8-0_kurtosis +6.5* |
| 1/3 | chb08_12 | 23.5 | 3.87 | 0.66 | preictal-like | post-seizure 10-60 min after offset | 1.3 | 22.0 | no input beyond normal variation | - | F4-C4_kurtosis +3.1; C4-P4_kurtosis +2.3; P3-O1_kurtosis +2.3 |
| 1/3 | chb08_15 | 15.2 | 0.27 | 0.64 | ictal-like | interictal | 6.3 | 0.9 | transient | spiky/transient | T7-FT9_kurtosis +5.3*; FT10-T8_kurtosis +3.8; C4-P4_hjorth_activity +3.0 |
| 1/3 | chb08_24 | 11.6 | 0.27 | 0.58 | preictal-like | interictal | n/a | 9.8 | transient | spiky/transient | F4-C4_kurtosis +7.4*; P3-O1_kurtosis +4.9*; C4-P4_gamma_beta_ratio +3.5 |
| 1/3 | chb08_29 | 5.4 | 0.53 | 0.58 | preictal-like | file start | n/a | 13.9 | file-level state | spiky/transient | P4-O2_kurtosis +4.5*; T7-FT9_kurtosis +3.3; P3-O1_kurtosis +3.0 |

Files: `sweep.csv`, `per_seizure.csv`, `false_alarms.csv` (every threshold), `false_alarm_context.csv`, `false_alarm_features.csv`, `confusion.json`, `summary.json`.
