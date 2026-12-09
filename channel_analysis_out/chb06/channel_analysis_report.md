# Channel analysis report: chb06

Generated 2026-12-03 02:01. Window 4 s / hop 2 s, feature set F, pre-ictal 20 min, post-ictal 10 min.

## 1. Recordings used

| recording | rec_type | duration_s | n_win_interictal | n_win_preictal | n_win_ictal | n_win_postictal | excluded_straddles_zone_boundary | excluded_neighbour_file_zone | channels_missing | renamed_duplicates |
|---|---|---|---|---|---|---|---|---|---|---|
| chb06_01.edf | seizure | 14427.000 | 4471 | 1795 | 18 | 897 | 16 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_04.edf | seizure | 13261.000 | 5243 | 745 | 16 | 596 | 14 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_09.edf | seizure | 14400.000 | 6275 | 599 | 7 | 299 | 4 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_10.edf | seizure | 14400.000 | 6276 | 598 | 4 | 298 | 8 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_13.edf | seizure | 14400.000 | 6639 | 237 | 5 | 298 | 5 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_18.edf | seizure | 7928.000 | 3283 | 598 | 4 | 57 | 6 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_24.edf | seizure | 14400.000 | 6274 | 598 | 6 | 298 | 8 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_02.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_03.edf | normal | 14400.000 | 6752 | 0 | 0 | 0 | 0 | 432 |  | T8-P8-0;T8-P8-1 |
| chb06_05.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_06.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_07.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_08.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_12.edf | normal | 14400.000 | 6842 | 0 | 0 | 0 | 0 | 342 |  | T8-P8-0;T8-P8-1 |
| chb06_14.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_15.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_16.edf | normal | 3030.000 | 1499 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |
| chb06_17.edf | normal | 14400.000 | 7184 | 0 | 0 | 0 | 0 | 0 |  | T8-P8-0;T8-P8-1 |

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
| 1 | FZ-CZ | 0.036 | 0.095 | 0.087 | 0 | hjorth_complexity,hjorth_activity,gamma_beta_ratio | 0.365 | True |
| 2 | C4-P4 | 0.025 | 0.143 | 0.073 | 0 | hjorth_activity,hjorth_complexity,gamma_beta_ratio | 0.515 | True |
| 3 | F3-C3 | 0.024 | 0.190 | 0.146 | 0 | hjorth_activity,hjorth_complexity,gamma_beta_ratio | 0.435 | True |
| 4 | C3-P3 | 0.017 | 0.095 | 0.063 | 0 | hjorth_activity,beta_alpha_ratio,gamma_beta_ratio | 0.424 | True |
| 5 | F4-C4 | 0.015 | 0.095 | 0.104 | 0 | hjorth_complexity,beta_alpha_ratio,gamma_beta_ratio | 0.603 | True |
| 6 | P4-O2 | 0.007 | 0.095 | 0.083 | 0 | kurtosis,hjorth_activity,gamma_beta_ratio | 0.518 | True |
| 7 | P3-O1 | 0.003 | 0.048 | 0.079 | 0 | hjorth_activity,beta_alpha_ratio,gamma_beta_ratio | 0.466 | True |
| 8 | P7-O1 | 0.002 | 0.095 | 0.135 | 0 | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.655 | True |
| 9 | FT10-T8 | 0.000 | 0.095 | 0.203 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.528 | True |
| 10 | T7-FT9 | 0.000 | 0.143 | 0.202 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.447 | True |
| 11 | T8-P8-0 | 0.000 | 0.143 | 0.202 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.568 | True |
| 12 | T8-P8-1 | 0.000 | 0.143 | 0.202 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.568 | True |
| 13 | F7-T7 | 0.000 | 0.143 | 0.188 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.428 | True |
| 14 | T7-P7 | 0.000 | 0.143 | 0.187 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.430 | True |
| 15 | P7-T7 | 0.000 | 0.143 | 0.187 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.430 | True |
| 16 | F8-T8 | 0.000 | 0.143 | 0.170 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.643 | True |
| 17 | FP1-F3 | 0.000 | 0.190 | 0.122 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.567 | True |
| 18 | P8-O2 | 0.000 | 0.095 | 0.120 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.612 | True |
| 19 | FP2-F4 | 0.000 | 0.048 | 0.108 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.490 | True |
| 20 | FP1-F7 | 0.000 | 0.048 | 0.098 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.458 | True |
| 21 | FT9-FT10 | 0.000 | 0.000 | 0.095 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.492 | True |
| 22 | FP2-F8 | 0.000 | 0.000 | 0.087 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.700 | True |
| 23 | CZ-PZ | 0.000 | 0.143 | 0.066 | 0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.588 | True |

## 4. Per-seizure consistency (mean over each channel's best features of sign-aligned Cliff's delta; + = same direction as the aggregate)

| channel | best_features | chb06_01 | chb06_04 | chb06_09 | chb06_10 | chb06_13 | chb06_18 | chb06_24 | mean | n_files_positive |
|---|---|---|---|---|---|---|---|---|---|---|
| FZ-CZ | hjorth_complexity,hjorth_activity,gamma_beta_ratio | 0.167 | 0.102 | 0.134 | 0.067 | 0.121 | 0.047 | 0.402 | 0.149 | 7 |
| C4-P4 | hjorth_activity,hjorth_complexity,gamma_beta_ratio | 0.090 | 0.266 | 0.136 | 0.035 | 0.076 | 0.060 | 0.324 | 0.141 | 7 |
| F3-C3 | hjorth_activity,hjorth_complexity,gamma_beta_ratio | 0.152 | 0.263 | 0.361 | 0.158 | 0.092 | 0.053 | 0.329 | 0.201 | 7 |
| C3-P3 | hjorth_activity,beta_alpha_ratio,gamma_beta_ratio | 0.053 | 0.429 | 0.025 | 0.258 | 0.059 | -0.041 | -0.213 | 0.081 | 5 |
| F4-C4 | hjorth_complexity,beta_alpha_ratio,gamma_beta_ratio | 0.057 | -0.010 | 0.382 | 0.043 | 0.082 | 0.092 | 0.380 | 0.147 | 6 |
| P4-O2 | kurtosis,hjorth_activity,gamma_beta_ratio | 0.123 | 0.198 | 0.126 | 0.011 | 0.047 | 0.011 | 0.192 | 0.101 | 7 |
| P3-O1 | hjorth_activity,beta_alpha_ratio,gamma_beta_ratio | 0.157 | -0.143 | 0.200 | -0.119 | 0.147 | 0.040 | 0.263 | 0.078 | 5 |
| P7-O1 | kurtosis,beta_alpha_ratio,gamma_beta_ratio | 0.094 | 0.025 | 0.499 | -0.010 | 0.092 | 0.095 | 0.399 | 0.171 | 6 |
| FT10-T8 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.158 | 0.052 | 0.775 | 0.214 | 0.075 | 0.030 | 0.455 | 0.251 | 7 |
| T7-FT9 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.189 | -0.121 | 0.783 | 0.234 | 0.197 | 0.098 | 0.592 | 0.282 | 6 |
| T8-P8-0 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.190 | 0.069 | 0.801 | 0.158 | 0.169 | 0.073 | 0.502 | 0.280 | 7 |
| T8-P8-1 | beta_alpha_ratio,gamma_beta_ratio,higuchi_fd | 0.190 | 0.069 | 0.801 | 0.158 | 0.169 | 0.073 | 0.502 | 0.280 | 7 |

## 5. Candidate channel sets (EXPLORATORY)

| set | channels | n_electrodes | mean_score_top | mean_consistency | n_ch_above_null | mean_pair_|r| | max_pair_|r| | overlap_with_set_c |
|---|---|---|---|---|---|---|---|---|
| top8_effect | FZ-CZ, C4-P4, F3-C3, C3-P3, F4-C4, P4-O2, P3-O1, P7-O1 | 11 | 0.016 | 0.107 | 0 | 0.470 | 0.637 | 1 |
| top8_consistency | F3-C3, FP1-F3, C4-P4, T7-FT9, T8-P8-0, T8-P8-1, F7-T7, T7-P7 | 11 | 0.006 | 0.155 | 0 | 0.546 | 1.000 | 3 |
| top8_diverse | FZ-CZ, C4-P4, F3-C3, C3-P3, F4-C4, P4-O2, P3-O1, P7-O1 | 11 | 0.016 | 0.107 | 0 | 0.470 | 0.637 | 1 |
| current_set_c_8ch | FT10-T8, T7-FT9, T8-P8-0, T7-P7, F8-T8, P8-O2, FP1-F7, F4-C4 | 12 | 0.002 | 0.113 | 0 | 0.536 | 0.782 | 8 |
| current_set_a_5ch | FP1-F7, F7-T7, FP2-F8, F8-T8, FZ-CZ | 8 | 0.007 | 0.086 | 0 | 0.463 | 0.621 | 2 |
| current_set_b_5ch | FP1-F7, F8-T8, FT10-T8, T8-P8-0, T7-FT9 | 8 | 0.000 | 0.114 | 0 | 0.586 | 0.782 | 5 |

## Caveats

- Only 5 seizures: rankings are descriptive; a one- or two-seizure difference is not evidence.
- Exploratory results use all seizure files; they must not be reported as unbiased performance.
- Window-level autocorrelation: no p-values reported; use spread across recordings.
- Within-file interictal baseline is confounded by drift/sleep; the timing-matched null quantifies this.
- High-frequency features in frontal/temporal channels can reflect muscle/eye artefact.
- Whole-window labelling here differs from the centre-based soft labels used for training.
- Channel quality of the CHB-MIT bipolar montage does not transfer 1:1 to ADS1299 wiring (shared electrodes need multiple inputs); n_distinct_electrodes is reported per set.
