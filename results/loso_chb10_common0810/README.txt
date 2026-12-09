LOSO experiment loso_chb10_common0810  patient=chb10
folds=7 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb10_common0810_noraw
features: 80 inputs, e.g. P3-O1_hjorth_activity ... FP1-F3_kurtosis
[raw] 0.5: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.72+-0.07 lead 15.9 min over 5.0 detected/seed
[raw] val@0.25: strict sens 0.29+-0.00 (+1.3 early-persisting) FA/h 0.31+-0.16 lead 13.8 min over 2.0 detected/seed
[raw] val@0.5: strict sens 0.43+-0.00 (+1.7 early-persisting) FA/h 0.45+-0.09 lead 14.7 min over 3.0 detected/seed
[raw] val@1: strict sens 0.48+-0.08 (+1.3 early-persisting) FA/h 0.63+-0.02 lead 18.0 min over 3.3 detected/seed
[ens] 0.5: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.51+-0.00 lead 15.1 min over 5.0 detected/seed
[ens] val@0.25: strict sens 0.29+-0.00 (+1.0 early-persisting) FA/h 0.25+-0.00 lead 13.0 min over 2.0 detected/seed
[ens] val@0.5: strict sens 0.43+-0.00 (+1.0 early-persisting) FA/h 0.34+-0.00 lead 17.0 min over 3.0 detected/seed
[ens] val@1: strict sens 0.43+-0.00 (+1.0 early-persisting) FA/h 0.47+-0.00 lead 17.0 min over 3.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.04+-0.01 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+1.0 early-persisting) FA/h 0.10+-0.01 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+1.3 early-persisting) FA/h 0.10+-0.01 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+1.3 early-persisting) FA/h 0.10+-0.01 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        52,889       4,560         396       4,261     0.85
Preictal             780         588          48           0     0.42
Ictal                155          41         121           4     0.38
Postictal            680           2           8         756     0.52

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            58,586       4,562         404     0.92
Preictal             780         588          48     0.42
Ictal                159          41         121     0.38

seed 42 (4 classes)  macro-F1 4-class 0.421  3-class 0.484
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        17,954       1,427         110       1,211     0.87
Preictal             271         188          13           0     0.40
Ictal                 53          10          44           0     0.41
Postictal            216           0           3         263     0.55

seed 123 (4 classes)  macro-F1 4-class 0.400  3-class 0.460
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        17,897       1,471         149       1,185     0.86
Preictal             256         206          10           0     0.44
Ictal                 56          12          36           3     0.34
Postictal            228           0           4         250     0.52

seed 2026 (4 classes)  macro-F1 4-class 0.377  3-class 0.459
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        17,038       1,662         137       1,865     0.82
Preictal             253         194          25           0     0.41
Ictal                 46          19          41           1     0.38
Postictal            236           2           1         243     0.50

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    2970     333     49759      10598  0.90  0.176
  0.2    2094    1209     11222      49135  0.63  0.814
  0.3    1904    1399      8153      52204  0.58  0.865
  0.4    1652    1651      6131      54226  0.50  0.898
  0.5    1338    1965      4612      55745  0.41  0.924
  0.6    1059    2244      3391      56966  0.32  0.944
  0.7     780    2523      2221      58136  0.24  0.963
  0.8     404    2899      1202      59155  0.12  0.980
  0.9     116    3187       313      60044  0.04  0.995
Full threshold analysis: results/loso_chb10_common0810\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
