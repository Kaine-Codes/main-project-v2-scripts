# Channel analysis report: chb08

Generated 2026-12-08 00:34. Window 4 s / hop 2 s, feature set F, pre-ictal 20 min, post-ictal 10 min.

## 1. Recordings used

| recording | rec_type | duration_s | n_win_interictal | n_win_preictal | n_win_ictal | n_win_postictal | excluded_straddles_zone_boundary | excluded_neighbour_file_zone | channels_missing | renamed_duplicates |
|---|---|---|---|---|---|---|---|---|---|---|
| chb08_02.edf | seizure | 3600.000 | 797 | 599 | 84 | 298 | 6 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_05.edf | seizure | 3600.000 | 812 | 599 | 94 | 276 | 3 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_11.edf | seizure | 3600.000 | 878 | 599 | 66 | 238 | 3 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_13.edf | seizure | 3600.000 | 802 | 598 | 78 | 298 | 8 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_21.edf | seizure | 3600.000 | 750 | 598 | 130 | 298 | 8 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_03.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_04.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_10.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_12.edf | normal | 3600.000 | 1741 | 0 | 0 | 0 | 0 | 43 |  | T8-P8-0;T8-P8-1 |
| chb08_14.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_15.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_16.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_17.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_18.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_19.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_20.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_22.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_23.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_24.edf | normal | 3600.000 | 1784 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb08_29.edf | normal | 3623.000 | 1795 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |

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
| 1 | P3-O1 | 0.078 | 0.000 | 0.297 | 0 | zero_crossing_rate,hjorth_complexity,hjorth_mobility | 0.341 | True |
| 2 | P4-O2 | 0.049 | 0.000 | 0.247 | 0 | zero_crossing_rate,higuchi_fd,hjorth_mobility | 0.450 | True |
| 3 | FT10-T8 | 0.034 | 0.067 | 0.208 | 0 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.283 | True |
| 4 | C4-P4 | 0.025 | 0.133 | 0.222 | 0 | zero_crossing_rate,hjorth_complexity,theta_beta_ratio | 0.430 | True |
| 5 | P7-O1 | 0.024 | 0.000 | 0.181 | 0 | theta_alpha_ratio,beta_alpha_ratio,gamma_beta_ratio | 0.382 | True |
| 6 | T8-P8-0 | 0.023 | 0.067 | 0.194 | 0 | theta_alpha_ratio,beta_alpha_ratio,gamma_beta_ratio | 0.332 | True |
| 7 | T8-P8-1 | 0.023 | 0.067 | 0.194 | 0 | theta_alpha_ratio,beta_alpha_ratio,gamma_beta_ratio | 0.332 | True |
| 8 | F4-C4 | 0.020 | 0.267 | 0.193 | 0 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.450 | True |
| 9 | T7-FT9 | 0.017 | 0.067 | 0.166 | 0 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.306 | True |
| 10 | T7-P7 | 0.009 | 0.000 | 0.167 | 0 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.396 | True |
| 11 | P7-T7 | 0.009 | 0.000 | 0.167 | 0 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.396 | True |
| 12 | P8-O2 | 0.000 | 0.000 | 0.221 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.339 | True |
| 13 | F8-T8 | 0.000 | 0.000 | 0.156 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.383 | True |
| 14 | C3-P3 | 0.000 | 0.200 | 0.152 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.332 | True |
| 15 | F7-T7 | 0.000 | 0.000 | 0.143 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.358 | True |
| 16 | FZ-CZ | 0.000 | 0.000 | 0.119 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.411 | True |
| 17 | CZ-PZ | 0.000 | 0.000 | 0.114 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.457 | True |
| 18 | F3-C3 | 0.000 | 0.000 | 0.101 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.314 | True |
| 19 | FP2-F4 | 0.000 | 0.000 | 0.084 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.342 | True |
| 20 | FT9-FT10 | 0.000 | 0.000 | 0.051 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.330 | True |
| 21 | FP1-F3 | 0.000 | 0.000 | 0.051 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.218 | True |
| 22 | FP2-F8 | 0.000 | 0.000 | 0.043 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.197 | True |
| 23 | FP1-F7 | 0.000 | 0.000 | 0.034 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.216 | True |

## 4. Per-seizure consistency (mean over each channel's best features of sign-aligned Cliff's delta; + = same direction as the aggregate)

| channel | best_features | chb08_02 | chb08_05 | chb08_11 | chb08_13 | chb08_21 | mean | n_files_positive |
|---|---|---|---|---|---|---|---|---|
| P3-O1 | zero_crossing_rate,hjorth_complexity,hjorth_mobility | 0.169 | 0.585 | 0.489 | 0.354 | 0.430 | 0.406 | 5 |
| P4-O2 | zero_crossing_rate,higuchi_fd,hjorth_mobility | -0.007 | 0.672 | 0.321 | 0.476 | 0.466 | 0.386 | 4 |
| FT10-T8 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.271 | 0.579 | -0.000 | 0.056 | 0.223 | 0.226 | 4 |
| C4-P4 | zero_crossing_rate,hjorth_complexity,theta_beta_ratio | 0.358 | 0.714 | -0.080 | 0.152 | 0.381 | 0.305 | 4 |
| P7-O1 | theta_alpha_ratio,beta_alpha_ratio,gamma_beta_ratio | 0.118 | 0.536 | -0.009 | 0.008 | 0.197 | 0.170 | 4 |
| T8-P8-0 | theta_alpha_ratio,beta_alpha_ratio,gamma_beta_ratio | 0.200 | 0.558 | -0.097 | 0.096 | 0.197 | 0.191 | 4 |
| T8-P8-1 | theta_alpha_ratio,beta_alpha_ratio,gamma_beta_ratio | 0.200 | 0.558 | -0.097 | 0.096 | 0.197 | 0.191 | 4 |
| F4-C4 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.325 | 0.547 | -0.266 | -0.065 | 0.456 | 0.199 | 3 |
| T7-FT9 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.074 | 0.642 | 0.016 | -0.059 | 0.262 | 0.187 | 4 |
| T7-P7 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.177 | 0.558 | 0.031 | -0.004 | 0.236 | 0.200 | 4 |
| P7-T7 | theta_alpha_ratio,hjorth_complexity,gamma_beta_ratio | 0.177 | 0.558 | 0.031 | -0.004 | 0.236 | 0.200 | 4 |
| P8-O2 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.111 | 0.496 | -0.120 | 0.237 | 0.287 | 0.202 | 4 |

## 5. Candidate channel sets (EXPLORATORY)

| set | channels | n_electrodes | mean_score_top | mean_consistency | n_ch_above_null | mean_pair_|r| | max_pair_|r| | overlap_with_set_c |
|---|---|---|---|---|---|---|---|---|
| top8_effect | P3-O1, P4-O2, FT10-T8, C4-P4, P7-O1, T8-P8-0, T8-P8-1, F4-C4 | 10 | 0.034 | 0.075 | 0 | 0.469 | 1.000 | 3 |
| top8_consistency | F4-C4, C3-P3, C4-P4, FT10-T8, T8-P8-0, T8-P8-1, T7-FT9, P3-O1 | 11 | 0.027 | 0.108 | 0 | 0.452 | 1.000 | 4 |
| top8_diverse | P3-O1, P4-O2, FT10-T8, C4-P4, P7-O1, T8-P8-0, F4-C4, T7-FT9 | 12 | 0.034 | 0.075 | 0 | 0.431 | 0.612 | 4 |
| current_set_c_8ch | FT10-T8, T7-FT9, T8-P8-0, T7-P7, F8-T8, P8-O2, FP1-F7, F4-C4 | 12 | 0.013 | 0.058 | 0 | 0.435 | 0.758 | 8 |
| current_set_a_5ch | FP1-F7, F7-T7, FP2-F8, F8-T8, FZ-CZ | 8 | 0.000 | 0.000 | 0 | 0.362 | 0.542 | 2 |
| current_set_b_5ch | FP1-F7, F8-T8, FT10-T8, T8-P8-0, T7-FT9 | 8 | 0.015 | 0.040 | 0 | 0.474 | 0.758 | 5 |

## Caveats

- Only 5 seizures: rankings are descriptive; a one- or two-seizure difference is not evidence.
- Exploratory results use all seizure files; they must not be reported as unbiased performance.
- Window-level autocorrelation: no p-values reported; use spread across recordings.
- Within-file interictal baseline is confounded by drift/sleep; the timing-matched null quantifies this.
- High-frequency features in frontal/temporal channels can reflect muscle/eye artefact.
- Whole-window labelling here differs from the centre-based soft labels used for training.
- Channel quality of the CHB-MIT bipolar montage does not transfer 1:1 to ADS1299 wiring (shared electrodes need multiple inputs); n_distinct_electrodes is reported per set.
