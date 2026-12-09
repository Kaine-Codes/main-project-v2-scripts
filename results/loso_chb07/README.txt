LOSO experiment loso_chb07  patient=chb07
folds=3 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb07_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.44+-0.19 (+0.0 early-persisting) FA/h 0.63+-0.14 lead 14.5 min over 1.3 detected/seed
[raw] val@0.25: strict sens 0.11+-0.19 (+0.0 early-persisting) FA/h 0.32+-0.01 lead 19.6 min over 0.3 detected/seed
[raw] val@0.5: strict sens 0.33+-0.33 (+0.0 early-persisting) FA/h 0.46+-0.17 lead 19.4 min over 1.0 detected/seed
[raw] val@1: strict sens 0.44+-0.19 (+0.0 early-persisting) FA/h 0.78+-0.09 lead 12.5 min over 1.3 detected/seed
[ens] 0.5: strict sens 0.33+-0.00 (+0.0 early-persisting) FA/h 0.62+-0.00 lead 15.1 min over 1.0 detected/seed
[ens] val@0.25: strict sens 0.33+-0.00 (+0.0 early-persisting) FA/h 0.33+-0.00 lead 19.9 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.33+-0.00 (+0.0 early-persisting) FA/h 0.42+-0.00 lead 19.9 min over 1.0 detected/seed
[ens] val@1: strict sens 0.67+-0.00 (+0.0 early-persisting) FA/h 0.90+-0.00 lead 11.9 min over 2.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.09+-0.02 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.09+-0.02 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.09+-0.02 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.09+-0.02 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        76,592       5,501       2,579       2,781     0.88
Preictal             515          53           1          37     0.09
Ictal                 75           6          70          35     0.38
Postictal            229           8          12         324     0.57

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            79,926       5,509       2,591     0.91
Preictal             552          53           1     0.09
Ictal                110           6          70     0.38

seed 42 (4 classes)  macro-F1 4-class 0.309  3-class 0.364
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        25,817       1,966         371         997     0.89
Preictal             165          24           0          13     0.12
Ictal                 26           1          27           8     0.44
Postictal             72           4           7         108     0.57

seed 123 (4 classes)  macro-F1 4-class 0.293  3-class 0.323
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        25,300       1,273       1,912         666     0.87
Preictal             179           4           1          18     0.02
Ictal                 22           0          24          16     0.39
Postictal             77           2           3         109     0.57

seed 2026 (4 classes)  macro-F1 4-class 0.299  3-class 0.357
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        25,475       2,262         296       1,118     0.87
Preictal             171          25           0           6     0.12
Ictal                 27           5          19          11     0.31
Postictal             80           2           2         107     0.56

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    1473       0     81101       5671  1.00  0.065
  0.2     622     851     24509      62263  0.42  0.718
  0.3     478     995     17986      68786  0.32  0.793
  0.4     325    1148     12225      74547  0.22  0.859
  0.5     239    1234      7761      79011  0.16  0.911
  0.6     178    1295      5054      81718  0.12  0.942
  0.7     106    1367      3293      83479  0.07  0.962
  0.8      46    1427      2242      84530  0.03  0.974
  0.9      34    1439      1713      85059  0.02  0.980
Full threshold analysis: results/loso_chb07\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
