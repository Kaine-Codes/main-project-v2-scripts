LOSO experiment loso_chb10  patient=chb10
folds=7 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb10_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.81+-0.08 (+0.0 early-persisting) FA/h 0.89+-0.03 lead 14.4 min over 5.7 detected/seed
[raw] val@0.25: strict sens 0.43+-0.25 (+0.7 early-persisting) FA/h 0.39+-0.06 lead 14.2 min over 3.0 detected/seed
[raw] val@0.5: strict sens 0.52+-0.22 (+2.0 early-persisting) FA/h 0.63+-0.07 lead 14.3 min over 3.7 detected/seed
[raw] val@1: strict sens 0.71+-0.14 (+0.7 early-persisting) FA/h 0.82+-0.01 lead 15.3 min over 5.0 detected/seed
[ens] 0.5: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.81+-0.00 lead 14.4 min over 5.0 detected/seed
[ens] val@0.25: strict sens 0.43+-0.00 (+0.0 early-persisting) FA/h 0.40+-0.00 lead 16.5 min over 3.0 detected/seed
[ens] val@0.5: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.67+-0.00 lead 14.0 min over 5.0 detected/seed
[ens] val@1: strict sens 0.86+-0.00 (+0.0 early-persisting) FA/h 0.74+-0.00 lead 14.8 min over 6.0 detected/seed
[prior] 0.5: strict sens 0.05+-0.08 (+0.0 early-persisting) FA/h 0.07+-0.06 lead 1.7 min over 0.3 detected/seed
[prior] val@0.25: strict sens 0.05+-0.08 (+1.0 early-persisting) FA/h 0.13+-0.08 lead 1.7 min over 0.3 detected/seed
[prior] val@0.5: strict sens 0.05+-0.08 (+1.0 early-persisting) FA/h 0.13+-0.07 lead 1.7 min over 0.3 detected/seed
[prior] val@1: strict sens 0.05+-0.08 (+1.0 early-persisting) FA/h 0.13+-0.07 lead 1.7 min over 0.3 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        53,526       4,761         209       3,610     0.86
Preictal             879         521          12           4     0.37
Ictal                141          42         133           5     0.41
Postictal            695           7           0         744     0.51

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            58,575       4,768         209     0.92
Preictal             883         521          12     0.37
Ictal                146          42         133     0.41

seed 42 (4 classes)  macro-F1 4-class 0.454  3-class 0.518
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,031       1,613          59         999     0.87
Preictal             291         179           1           1     0.38
Ictal                 39          18          48           2     0.45
Postictal            222           5           0         255     0.53

seed 123 (4 classes)  macro-F1 4-class 0.422  3-class 0.493
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        17,666       1,700          75       1,261     0.85
Preictal             286         183           0           3     0.39
Ictal                 53          11          42           1     0.39
Postictal            230           2           0         250     0.52

seed 2026 (4 classes)  macro-F1 4-class 0.415  3-class 0.490
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        17,829       1,448          75       1,350     0.86
Preictal             302         159          11           0     0.34
Ictal                 49          13          43           2     0.40
Postictal            243           0           0         239     0.50

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    3088     215     44967      15390  0.93  0.255
  0.2    1876    1427     12786      47571  0.57  0.788
  0.3    1582    1721      9213      51144  0.48  0.847
  0.4    1384    1919      6692      53665  0.42  0.889
  0.5    1162    2141      4687      55670  0.35  0.922
  0.6     962    2341      3004      57353  0.29  0.950
  0.7     700    2603      1747      58610  0.21  0.971
  0.8     383    2920       663      59694  0.12  0.989
  0.9      82    3221       118      60239  0.02  0.998
Full threshold analysis: results/loso_chb10\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
