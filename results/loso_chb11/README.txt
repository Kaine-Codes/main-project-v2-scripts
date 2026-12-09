LOSO experiment loso_chb11  patient=chb11
folds=3 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb11_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.50+-0.00 (+0.7 early-persisting) FA/h 0.88+-0.25 lead 19.8 min over 1.0 detected/seed
[raw] val@0.25: strict sens 0.33+-0.29 (+0.7 early-persisting) FA/h 0.23+-0.10 lead 2.7 min over 0.7 detected/seed
[raw] val@0.5: strict sens 0.33+-0.29 (+0.7 early-persisting) FA/h 0.41+-0.22 lead 12.9 min over 0.7 detected/seed
[raw] val@1: strict sens 0.33+-0.29 (+0.7 early-persisting) FA/h 0.49+-0.13 lead 19.2 min over 0.7 detected/seed
[ens] 0.5: strict sens 0.50+-0.00 (+1.0 early-persisting) FA/h 0.44+-0.00 lead 19.8 min over 1.0 detected/seed
[ens] val@0.25: strict sens 0.00+-0.00 (+1.0 early-persisting) FA/h 0.05+-0.00 lead nan min over 0.0 detected/seed
[ens] val@0.5: strict sens 0.50+-0.00 (+1.0 early-persisting) FA/h 0.20+-0.00 lead 4.6 min over 1.0 detected/seed
[ens] val@1: strict sens 0.50+-0.00 (+1.0 early-persisting) FA/h 0.39+-0.00 lead 4.6 min over 1.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.00+-0.00 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.00+-0.00 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+0.3 early-persisting) FA/h 0.16+-0.28 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+0.3 early-persisting) FA/h 0.16+-0.28 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        26,153         943         107         511     0.94
Preictal              68         120           2          14     0.59
Ictal                140          31          33         132     0.10
Postictal            368          51          17          14     0.03

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            27,046         994         124     0.96
Preictal              82         120           2     0.59
Ictal                272          31          33     0.10

seed 42 (4 classes)  macro-F1 4-class 0.329  3-class 0.441
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         8,719         227          81         211     0.94
Preictal              10          50           1           7     0.74
Ictal                 18           9           8          77     0.07
Postictal            127          15           7           1     0.01

seed 123 (4 classes)  macro-F1 4-class 0.372  3-class 0.488
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         8,807         241          22         168     0.95
Preictal              17          43           1           7     0.63
Ictal                 39          14          21          38     0.19
Postictal            121          15           7           7     0.05

seed 2026 (4 classes)  macro-F1 4-class 0.287  3-class 0.373
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         8,627         475           4         132     0.93
Preictal              41          27           0           0     0.40
Ictal                 83           8           4          17     0.04
Postictal            120          21           3           6     0.04

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1     762       0     22278       5214  1.00  0.190
  0.2     555     207      4923      22569  0.73  0.821
  0.3     486     276      2665      24827  0.64  0.903
  0.4     383     379      1274      26218  0.50  0.954
  0.5     265     497       677      26815  0.35  0.975
  0.6     189     573       319      27173  0.25  0.988
  0.7     115     647       158      27334  0.15  0.994
  0.8      49     713        66      27426  0.06  0.998
  0.9      11     751         3      27489  0.01  1.000
Full threshold analysis: results/loso_chb11\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
