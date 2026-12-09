LOSO experiment loso_chb08_chb08top  patient=chb08
folds=5 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb08_chb08top_noraw
features: 80 inputs, e.g. P3-O1_hjorth_activity ... T7-FT9_kurtosis
[raw] 0.5: strict sens 0.60+-0.00 (+0.0 early-persisting) FA/h 0.77+-0.04 lead 14.0 min over 3.0 detected/seed
[raw] val@0.25: strict sens 0.27+-0.12 (+0.0 early-persisting) FA/h 0.29+-0.10 lead 8.1 min over 1.3 detected/seed
[raw] val@0.5: strict sens 0.27+-0.12 (+0.0 early-persisting) FA/h 0.48+-0.10 lead 12.7 min over 1.3 detected/seed
[raw] val@1: strict sens 0.67+-0.12 (+0.0 early-persisting) FA/h 0.75+-0.11 lead 10.9 min over 3.3 detected/seed
[ens] 0.5: strict sens 0.60+-0.00 (+0.0 early-persisting) FA/h 0.63+-0.00 lead 13.7 min over 3.0 detected/seed
[ens] val@0.25: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.25+-0.00 lead 12.8 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.31+-0.00 lead 14.0 min over 1.0 detected/seed
[ens] val@1: strict sens 0.60+-0.00 (+0.0 early-persisting) FA/h 0.69+-0.00 lead 13.7 min over 3.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.02+-0.04 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.7 early-persisting) FA/h 0.13+-0.11 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.07+-0.12 (+0.7 early-persisting) FA/h 0.40+-0.04 lead 6.1 min over 0.3 detected/seed
[prior] val@1: strict sens 0.07+-0.12 (+0.7 early-persisting) FA/h 0.40+-0.04 lead 6.1 min over 0.3 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        19,739       1,645         165       1,131     0.87
Preictal             745         255           1           7     0.25
Ictal                 95          32         287          48     0.62
Postictal            321           1          82         655     0.62

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            21,846       1,646         247     0.92
Preictal             752         255           1     0.25
Ictal                143          32         287     0.62

seed 42 (4 classes)  macro-F1 4-class 0.507  3-class 0.543
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,518         588          58         396     0.86
Preictal             243          88           0           5     0.26
Ictal                 32          10          94          18     0.61
Postictal             88           0          54         211     0.60

seed 123 (4 classes)  macro-F1 4-class 0.533  3-class 0.577
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,576         545          44         395     0.87
Preictal             256          78           1           1     0.23
Ictal                 32          10          96          16     0.62
Postictal            125           1          11         216     0.61

seed 2026 (4 classes)  macro-F1 4-class 0.543  3-class 0.572
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,645         512          63         340     0.88
Preictal             246          89           0           1     0.26
Ictal                 31          12          97          14     0.63
Postictal            108           0          17         228     0.65

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    2595       0     11854       9701  1.00  0.450
  0.2    1746     849      4567      16988  0.67  0.788
  0.3    1352    1243      3432      18123  0.52  0.841
  0.4    1098    1497      2626      18929  0.42  0.878
  0.5     813    1782      1951      19604  0.31  0.909
  0.6     545    2050      1216      20339  0.21  0.944
  0.7     386    2209       548      21007  0.15  0.975
  0.8     276    2319       178      21377  0.11  0.992
  0.9     228    2367        21      21534  0.09  0.999
Full threshold analysis: results/loso_chb08_chb08top\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
