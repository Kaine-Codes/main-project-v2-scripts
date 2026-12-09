# Channel analysis report: chb07

Generated 2026-12-03 01:09. Window 4 s / hop 2 s, feature set F, pre-ictal 20 min, post-ictal 10 min.

## 1. Recordings used

| recording | rec_type | duration_s | n_win_interictal | n_win_preictal | n_win_ictal | n_win_postictal | excluded_straddles_zone_boundary | excluded_neighbour_file_zone | channels_missing | renamed_duplicates |
|---|---|---|---|---|---|---|---|---|---|---|
| chb07_12.edf | seizure | 14400.000 | 6240 | 599 | 42 | 299 | 4 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_13.edf | seizure | 3726.000 | 1026 | 598 | 46 | 171 | 6 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_19.edf | seizure | 14411.000 | 6228 | 599 | 70 | 288 | 4 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_01.edf | normal | 14411.000 | 7189 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_02.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_03.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_04.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_05.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_06.edf | normal | 4920.000 | 2444 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_07.edf | normal | 4660.000 | 2314 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_08.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_09.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_10.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_11.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_14.edf | normal | 14400.000 | 7081 | 0 | 0 | 0 | 0 | 103 |  | T8-P8-0;T8-P8-1 |
| chb07_15.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_16.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_17.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb07_18.edf | normal | 12060.000 | 6014 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |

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
| 1 | T7-P7 | 0.084 | 0.000 | 0.283 | 0 | hjorth_activity,zero_crossing_rate,beta_alpha_ratio | 0.234 | True |
| 2 | P7-T7 | 0.084 | 0.000 | 0.283 | 0 | hjorth_activity,zero_crossing_rate,beta_alpha_ratio | 0.234 | True |
| 3 | P7-O1 | 0.033 | 0.000 | 0.158 | 0 | kurtosis,hjorth_activity,gamma_beta_ratio | 0.328 | True |
| 4 | P3-O1 | 0.028 | 0.000 | 0.142 | 0 | kurtosis,hjorth_activity,gamma_beta_ratio | 0.449 | True |
| 5 | T8-P8-0 | 0.021 | 0.000 | 0.213 | 0 | beta_alpha_ratio,theta_beta_ratio,gamma_beta_ratio | 0.391 | True |
| 6 | T8-P8-1 | 0.021 | 0.000 | 0.213 | 0 | beta_alpha_ratio,theta_beta_ratio,gamma_beta_ratio | 0.391 | True |
| 7 | P8-O2 | 0.016 | 0.000 | 0.181 | 0 | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.314 | True |
| 8 | F8-T8 | 0.015 | 0.000 | 0.160 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.422 | True |
| 9 | F4-C4 | 0.014 | 0.000 | 0.182 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.380 | True |
| 10 | FT10-T8 | 0.009 | 0.000 | 0.159 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.469 | True |
| 11 | FZ-CZ | 0.005 | 0.000 | 0.135 | 0 | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.506 | True |
| 12 | T7-FT9 | 0.005 | 0.000 | 0.180 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.267 | True |
| 13 | CZ-PZ | 0.004 | 0.000 | 0.126 | 0 | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.457 | True |
| 14 | F3-C3 | 0.000 | 0.000 | 0.162 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.390 | True |
| 15 | F7-T7 | 0.000 | 0.000 | 0.149 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.284 | True |
| 16 | P4-O2 | 0.000 | 0.000 | 0.123 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.367 | True |
| 17 | C3-P3 | 0.000 | 0.000 | 0.119 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.346 | True |
| 18 | FT9-FT10 | 0.000 | 0.000 | 0.112 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.372 | True |
| 19 | C4-P4 | 0.000 | 0.000 | 0.069 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.438 | True |
| 20 | FP2-F4 | 0.000 | 0.000 | 0.063 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.367 | True |
| 21 | FP1-F7 | 0.000 | 0.000 | 0.059 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.408 | True |
| 22 | FP1-F3 | 0.000 | 0.000 | 0.057 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.357 | True |
| 23 | FP2-F8 | 0.000 | 0.000 | 0.055 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.406 | True |

## 4. Per-seizure consistency (mean over each channel's best features of sign-aligned Cliff's delta; + = same direction as the aggregate)

| channel | best_features | chb07_12 | chb07_13 | chb07_19 | mean | n_files_positive |
|---|---|---|---|---|---|---|
| T7-P7 | hjorth_activity,zero_crossing_rate,beta_alpha_ratio | 0.376 | 0.182 | 0.574 | 0.377 | 3 |
| P7-T7 | hjorth_activity,zero_crossing_rate,beta_alpha_ratio | 0.376 | 0.182 | 0.574 | 0.377 | 3 |
| P7-O1 | kurtosis,hjorth_activity,gamma_beta_ratio | 0.313 | 0.155 | 0.214 | 0.227 | 3 |
| P3-O1 | kurtosis,hjorth_activity,gamma_beta_ratio | 0.223 | 0.163 | 0.269 | 0.218 | 3 |
| T8-P8-0 | beta_alpha_ratio,theta_beta_ratio,gamma_beta_ratio | 0.223 | 0.251 | 0.350 | 0.275 | 3 |
| T8-P8-1 | beta_alpha_ratio,theta_beta_ratio,gamma_beta_ratio | 0.223 | 0.251 | 0.350 | 0.275 | 3 |
| P8-O2 | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.305 | 0.131 | 0.184 | 0.207 | 3 |
| F8-T8 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.296 | 0.146 | 0.320 | 0.254 | 3 |
| F4-C4 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.248 | 0.139 | 0.329 | 0.239 | 3 |
| FT10-T8 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.084 | 0.296 | 0.303 | 0.227 | 3 |
| FZ-CZ | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.216 | 0.087 | 0.094 | 0.132 | 3 |
| T7-FT9 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.217 | -0.013 | 0.418 | 0.207 | 2 |

## 5. Candidate channel sets (EXPLORATORY)

| set | channels | n_electrodes | mean_score_top | mean_consistency | n_ch_above_null | mean_pair_|r| | max_pair_|r| | overlap_with_set_c |
|---|---|---|---|---|---|---|---|---|
| top8_effect | T7-P7, P7-T7, P7-O1, P3-O1, T8-P8-0, T8-P8-1, P8-O2, F8-T8 | 8 | 0.038 | 0.000 | 0 | 0.561 | 1.000 | 4 |
| top8_consistency | T7-P7, P7-T7, P7-O1, P3-O1, T8-P8-0, T8-P8-1, P8-O2, F8-T8 | 8 | 0.038 | 0.000 | 0 | 0.561 | 1.000 | 4 |
| top8_diverse | T7-P7, P7-O1, P3-O1, T8-P8-0, P8-O2, F8-T8, F4-C4, FT10-T8 | 11 | 0.027 | 0.000 | 0 | 0.505 | 0.711 | 6 |
| current_set_c_8ch | FT10-T8, T7-FT9, T8-P8-0, T7-P7, F8-T8, P8-O2, FP1-F7, F4-C4 | 12 | 0.020 | 0.000 | 0 | 0.511 | 0.689 | 8 |
| current_set_a_5ch | FP1-F7, F7-T7, FP2-F8, F8-T8, FZ-CZ | 8 | 0.004 | 0.000 | 0 | 0.585 | 0.771 | 2 |
| current_set_b_5ch | FP1-F7, F8-T8, FT10-T8, T8-P8-0, T7-FT9 | 8 | 0.010 | 0.000 | 0 | 0.552 | 0.689 | 5 |

## Caveats

- Only 5 seizures: rankings are descriptive; a one- or two-seizure difference is not evidence.
- Exploratory results use all seizure files; they must not be reported as unbiased performance.
- Window-level autocorrelation: no p-values reported; use spread across recordings.
- Within-file interictal baseline is confounded by drift/sleep; the timing-matched null quantifies this.
- High-frequency features in frontal/temporal channels can reflect muscle/eye artefact.
- Whole-window labelling here differs from the centre-based soft labels used for training.
- Channel quality of the CHB-MIT bipolar montage does not transfer 1:1 to ADS1299 wiring (shared electrodes need multiple inputs); n_distinct_electrodes is reported per set.
