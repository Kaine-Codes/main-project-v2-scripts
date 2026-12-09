LOSO experiment loso_chb08  patient=chb08
folds=5 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb08_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.73+-0.12 (+0.0 early-persisting) FA/h 0.86+-0.07 lead 15.6 min over 3.7 detected/seed
[raw] val@0.25: strict sens 0.27+-0.12 (+0.0 early-persisting) FA/h 0.25+-0.13 lead 10.4 min over 1.3 detected/seed
[raw] val@0.5: strict sens 0.33+-0.12 (+0.0 early-persisting) FA/h 0.50+-0.06 lead 14.3 min over 1.7 detected/seed
[raw] val@1: strict sens 0.53+-0.12 (+0.3 early-persisting) FA/h 0.77+-0.04 lead 14.0 min over 2.7 detected/seed
[ens] 0.5: strict sens 0.40+-0.00 (+0.0 early-persisting) FA/h 0.63+-0.00 lead 15.9 min over 2.0 detected/seed
[ens] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.19+-0.00 lead nan min over 0.0 detected/seed
[ens] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.31+-0.00 lead 17.4 min over 1.0 detected/seed
[ens] val@1: strict sens 0.40+-0.00 (+0.0 early-persisting) FA/h 0.56+-0.00 lead 15.9 min over 2.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.00+-0.00 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.07+-0.12 (+0.3 early-persisting) FA/h 0.08+-0.10 lead 6.2 min over 0.3 detected/seed
[prior] val@0.5: strict sens 0.07+-0.12 (+0.3 early-persisting) FA/h 0.15+-0.13 lead 6.2 min over 0.3 detected/seed
[prior] val@1: strict sens 0.07+-0.12 (+0.3 early-persisting) FA/h 0.15+-0.13 lead 6.2 min over 0.3 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        19,469       1,971         132       1,108     0.86
Preictal             762         227           7          12     0.23
Ictal                108          24         276          54     0.60
Postictal            264           1         105         689     0.65

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            21,530       1,972         237     0.91
Preictal             774         227           7     0.23
Ictal                162          24         276     0.60

seed 42 (4 classes)  macro-F1 4-class 0.514  3-class 0.545
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,429         679          43         409     0.85
Preictal             234          90           3           9     0.27
Ictal                 34          10          95          15     0.62
Postictal             66           1          55         231     0.65

seed 123 (4 classes)  macro-F1 4-class 0.504  3-class 0.519
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,565         604          59         332     0.87
Preictal             280          51           2           3     0.15
Ictal                 40           4          92          18     0.60
Postictal             81           0          45         227     0.64

seed 2026 (4 classes)  macro-F1 4-class 0.540  3-class 0.574
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,475         688          30         367     0.86
Preictal             248          86           2           0     0.26
Ictal                 34          10          89          21     0.58
Postictal            117           0           5         231     0.65

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    2595       0     11696       9859  1.00  0.457
  0.2    1815     780      5301      16254  0.70  0.754
  0.3    1445    1150      4196      17359  0.56  0.805
  0.4    1103    1492      3166      18389  0.43  0.853
  0.5     766    1829      2266      19289  0.30  0.895
  0.6     504    2091      1348      20207  0.19  0.937
  0.7     330    2265       608      20947  0.13  0.972
  0.8     254    2341       133      21422  0.10  0.994
  0.9     227    2368         2      21553  0.09  1.000
Full threshold analysis: results/loso_chb08\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
