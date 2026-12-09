# Channel analysis report: chb09

Generated 2026-12-03 01:53. Window 4 s / hop 2 s, feature set F, pre-ictal 20 min, post-ictal 10 min.

## 1. Recordings used

| recording | rec_type | duration_s | n_win_interictal | n_win_preictal | n_win_ictal | n_win_postictal | excluded_straddles_zone_boundary | excluded_neighbour_file_zone | channels_missing | renamed_duplicates |
|---|---|---|---|---|---|---|---|---|---|---|
| chb09_06.edf | seizure | 14399.000 | 6249 | 598 | 30 | 298 | 8 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_08.edf | seizure | 14400.000 | 5306 | 1197 | 72 | 597 | 12 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_19.edf | seizure | 5700.000 | 2033 | 598 | 29 | 168 | 6 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_01.edf | normal | 8023.000 | 3995 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_02.edf | normal | 14399.000 | 7183 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_03.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_04.edf | normal | 14415.000 | 7191 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_05.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_07.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_09.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_10.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_11.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_12.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_13.edf | normal | 14405.000 | 7186 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_14.edf | normal | 14411.000 | 7189 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_15.edf | normal | 14421.000 | 7194 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_16.edf | normal | 13591.000 | 6779 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_17.edf | normal | 974.000 | 471 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb09_18.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |

## 2. Channel coverage / duplicates

| channel | coverage_normal | coverage_seizure |
|---|---|---|
| FP1-F7 | 1.000 | 1.000 |
| F7-T7 | 1.000 | 1.000 |
| T7-P7 | 1.000 | 1.000 |
| P7-O1 | 1.000 | 1.000 |
| FP1-F3 | 1.000 | 1.000 |
| F3-C3 | 1.000 | 1.000 |
| C3-P3 | 1.000 | 1.000 |
| P3-O1 | 1.000 | 1.000 |
| FP2-F4 | 1.000 | 1.000 |
| F4-C4 | 1.000 | 1.000 |
| C4-P4 | 1.000 | 1.000 |
| P4-O2 | 1.000 | 1.000 |
| FP2-F8 | 1.000 | 1.000 |
| F8-T8 | 1.000 | 1.000 |
| T8-P8-0 | 1.000 | 1.000 |
| P8-O2 | 1.000 | 1.000 |
| FZ-CZ | 1.000 | 1.000 |
| CZ-PZ | 1.000 | 1.000 |
| P7-T7 | 1.000 | 1.000 |
| T7-FT9 | 1.000 | 1.000 |
| FT9-FT10 | 1.000 | 1.000 |
| FT10-T8 | 1.000 | 1.000 |
| T8-P8-1 | 1.000 | 1.000 |

## 3. EXPLORATORY channel ranking (all seizure files; NOT unbiased)

| rank | channel | score_top | consistency_top | mean_abs_delta | n_features_exceeding_null | best_features | ictal_score_top | eligible |
|---|---|---|---|---|---|---|---|---|
| 1 | CZ-PZ | 0.040 | 0.111 | 0.110 | 0 | gamma_beta_ratio,hjorth_complexity,beta_alpha_ratio | 0.260 | True |
| 2 | FZ-CZ | 0.016 | 0.000 | 0.103 | 0 | hjorth_complexity,beta_alpha_ratio,gamma_beta_ratio | 0.209 | True |
| 3 | FP2-F8 | 0.000 | 0.000 | 0.149 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.249 | True |
| 4 | FP1-F7 | 0.000 | 0.000 | 0.145 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.231 | True |
| 5 | FT9-FT10 | 0.000 | 0.000 | 0.129 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.450 | True |
| 6 | FP2-F4 | 0.000 | 0.000 | 0.126 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.377 | True |
| 7 | C3-P3 | 0.000 | 0.000 | 0.123 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.346 | True |
| 8 | FP1-F3 | 0.000 | 0.000 | 0.120 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.335 | True |
| 9 | F7-T7 | 0.000 | 0.000 | 0.114 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.362 | True |
| 10 | C4-P4 | 0.000 | 0.000 | 0.102 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.212 | True |
| 11 | F8-T8 | 0.000 | 0.000 | 0.096 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.338 | True |
| 12 | FT10-T8 | 0.000 | 0.000 | 0.094 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.309 | True |
| 13 | T8-P8-0 | 0.000 | 0.000 | 0.091 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.201 | True |
| 14 | T8-P8-1 | 0.000 | 0.000 | 0.091 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.201 | True |
| 15 | T7-P7 | 0.000 | 0.000 | 0.090 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.376 | True |
| 16 | P7-T7 | 0.000 | 0.000 | 0.090 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.376 | True |
| 17 | P3-O1 | 0.000 | 0.111 | 0.088 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.357 | True |
| 18 | P8-O2 | 0.000 | 0.000 | 0.086 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.308 | True |
| 19 | T7-FT9 | 0.000 | 0.000 | 0.081 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.381 | True |
| 20 | P7-O1 | 0.000 | 0.000 | 0.079 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.373 | True |
| 21 | F4-C4 | 0.000 | 0.000 | 0.077 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.256 | True |
| 22 | P4-O2 | 0.000 | 0.111 | 0.073 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.349 | True |
| 23 | F3-C3 | 0.000 | 0.000 | 0.070 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.265 | True |

## 4. Per-seizure consistency (mean over each channel's best features of sign-aligned Cliff's delta; + = same direction as the aggregate)

| channel | best_features | chb09_06 | chb09_08 | chb09_19 | mean | n_files_positive |
|---|---|---|---|---|---|---|
| CZ-PZ | gamma_beta_ratio,hjorth_complexity,beta_alpha_ratio | 0.429 | 0.131 | 0.097 | 0.219 | 3 |
| FZ-CZ | hjorth_complexity,beta_alpha_ratio,gamma_beta_ratio | 0.306 | 0.198 | 0.119 | 0.207 | 3 |
| FP2-F8 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.212 | 0.223 | 0.014 | 0.150 | 3 |
| FP1-F7 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.128 | 0.149 | 0.041 | 0.106 | 3 |
| FT9-FT10 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.243 | -0.014 | 0.094 | 0.108 | 2 |
| FP2-F4 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.124 | 0.029 | 0.202 | 0.118 | 3 |
| C3-P3 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.252 | 0.048 | -0.002 | 0.099 | 2 |
| FP1-F3 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.078 | 0.113 | 0.055 | 0.082 | 3 |
| F7-T7 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.082 | 0.055 | -0.038 | 0.033 | 2 |
| C4-P4 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.355 | -0.112 | 0.156 | 0.133 | 2 |
| F8-T8 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.355 | -0.017 | 0.026 | 0.121 | 2 |
| FT10-T8 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.392 | 0.041 | 0.010 | 0.148 | 3 |

## 5. Candidate channel sets (EXPLORATORY)

| set | channels | n_electrodes | mean_score_top | mean_consistency | n_ch_above_null | mean_pair_|r| | max_pair_|r| | overlap_with_set_c |
|---|---|---|---|---|---|---|---|---|
| top8_effect | CZ-PZ, FZ-CZ, FP2-F8, FP1-F7, FT9-FT10, FP2-F4, C3-P3, FP1-F3 | 13 | 0.007 | 0.014 | 0 | 0.532 | 0.753 | 1 |
| top8_consistency | CZ-PZ, P3-O1, P4-O2, FZ-CZ, FP2-F8, FP1-F7, FT9-FT10, FP2-F4 | 14 | 0.007 | 0.042 | 0 | 0.515 | 0.714 | 1 |
| top8_diverse | CZ-PZ, FZ-CZ, FP2-F8, FP1-F7, FT9-FT10, FP2-F4, C3-P3, F7-T7 | 13 | 0.007 | 0.014 | 0 | 0.514 | 0.689 | 1 |
| current_set_c_8ch | FT10-T8, T7-FT9, T8-P8-0, T7-P7, F8-T8, P8-O2, FP1-F7, F4-C4 | 12 | 0.000 | 0.000 | 0 | 0.533 | 0.747 | 8 |
| current_set_a_5ch | FP1-F7, F7-T7, FP2-F8, F8-T8, FZ-CZ | 8 | 0.003 | 0.000 | 0 | 0.526 | 0.635 | 2 |
| current_set_b_5ch | FP1-F7, F8-T8, FT10-T8, T8-P8-0, T7-FT9 | 8 | 0.000 | 0.000 | 0 | 0.550 | 0.747 | 5 |

## Caveats

- Only 5 seizures: rankings are descriptive; a one- or two-seizure difference is not evidence.
- Exploratory results use all seizure files; they must not be reported as unbiased performance.
- Window-level autocorrelation: no p-values reported; use spread across recordings.
- Within-file interictal baseline is confounded by drift/sleep; the timing-matched null quantifies this.
- High-frequency features in frontal/temporal channels can reflect muscle/eye artefact.
- Whole-window labelling here differs from the centre-based soft labels used for training.
- Channel quality of the CHB-MIT bipolar montage does not transfer 1:1 to ADS1299 wiring (shared electrodes need multiple inputs); n_distinct_electrodes is reported per set.
