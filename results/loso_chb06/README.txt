LOSO experiment loso_chb06  patient=chb06
folds=7 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb06_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.67+-0.15 (+0.0 early-persisting) FA/h 0.93+-0.14 lead 12.2 min over 6.7 detected/seed
[raw] val@0.25: strict sens 0.17+-0.06 (+5.0 early-persisting) FA/h 0.27+-0.09 lead 9.2 min over 1.7 detected/seed
[raw] val@0.5: strict sens 0.20+-0.00 (+1.3 early-persisting) FA/h 0.46+-0.09 lead 10.3 min over 2.0 detected/seed
[raw] val@1: strict sens 0.50+-0.20 (+0.0 early-persisting) FA/h 0.87+-0.02 lead 10.3 min over 5.0 detected/seed
[ens] 0.5: strict sens 0.60+-0.00 (+0.0 early-persisting) FA/h 0.82+-0.00 lead 12.7 min over 6.0 detected/seed
[ens] val@0.25: strict sens 0.10+-0.00 (+0.0 early-persisting) FA/h 0.30+-0.00 lead 7.1 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.10+-0.00 (+1.0 early-persisting) FA/h 0.39+-0.00 lead 7.1 min over 1.0 detected/seed
[ens] val@1: strict sens 0.50+-0.00 (+0.0 early-persisting) FA/h 0.87+-0.00 lead 11.9 min over 5.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.06+-0.04 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.03+-0.06 (+0.3 early-persisting) FA/h 0.08+-0.03 lead 13.8 min over 0.3 detected/seed
[prior] val@0.5: strict sens 0.03+-0.06 (+0.3 early-persisting) FA/h 0.09+-0.04 lead 13.8 min over 0.3 detected/seed
[prior] val@1: strict sens 0.03+-0.06 (+0.3 early-persisting) FA/h 0.09+-0.04 lead 13.8 min over 0.3 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        68,559      10,809         275       4,648     0.81
Preictal           1,483         276          11          63     0.15
Ictal                201          42          15          27     0.05
Postictal            588         132          11       1,336     0.65

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            75,131      10,941         286     0.87
Preictal           1,546         276          11     0.15
Ictal                228          42          15     0.05

seed 42 (4 classes)  macro-F1 4-class 0.345  3-class 0.348
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        23,339       3,285         124       1,349     0.83
Preictal             490         101           4          16     0.17
Ictal                 70          11           8           6     0.08
Postictal            181          35           6         467     0.68

seed 123 (4 classes)  macro-F1 4-class 0.331  3-class 0.336
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        22,783       3,911          88       1,315     0.81
Preictal             521          75           5          10     0.12
Ictal                 68          12           6           9     0.06
Postictal            199          62           3         425     0.62

seed 2026 (4 classes)  macro-F1 4-class 0.303  3-class 0.326
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        22,437       3,613          63       1,984     0.80
Preictal             472         100           2          37     0.16
Ictal                 63          19           1          12     0.01
Postictal            208          35           2         444     0.64

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    3789       6     76714       5321  1.00  0.065
  0.2    2360    1435     28483      53552  0.62  0.653
  0.3    1568    2227     21283      60752  0.41  0.741
  0.4     969    2826     16022      66013  0.26  0.805
  0.5     509    3286     11883      70152  0.13  0.855
  0.6     268    3527      8421      73614  0.07  0.897
  0.7      87    3708      5191      76844  0.02  0.937
  0.8      26    3769      2614      79421  0.01  0.968
  0.9       3    3792       921      81114  0.00  0.989
Full threshold analysis: results/loso_chb06\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
