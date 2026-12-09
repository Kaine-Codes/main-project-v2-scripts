LOSO experiment loso_chb05  patient=chb05
folds=5 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=/content/drive/MyDrive/shine/features/chb05
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.40+-0.20 (+0.7 early-persisting) FA/h 1.06+-0.18 lead 8.3 min over 2.0 detected/seed
[raw] val@0.25: strict sens 0.13+-0.12 (+0.7 early-persisting) FA/h 0.38+-0.26 lead 2.2 min over 0.7 detected/seed
[raw] val@0.5: strict sens 0.27+-0.12 (+0.7 early-persisting) FA/h 0.65+-0.08 lead 4.1 min over 1.3 detected/seed
[raw] val@1: strict sens 0.53+-0.12 (+1.0 early-persisting) FA/h 0.93+-0.24 lead 5.9 min over 2.7 detected/seed
[ens] 0.5: strict sens 0.60+-0.00 (+0.0 early-persisting) FA/h 0.94+-0.00 lead 5.5 min over 3.0 detected/seed
[ens] val@0.25: strict sens 0.20+-0.00 (+1.0 early-persisting) FA/h 0.47+-0.00 lead 2.2 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.38+-0.00 lead 2.2 min over 1.0 detected/seed
[ens] val@1: strict sens 0.40+-0.00 (+0.0 early-persisting) FA/h 0.74+-0.00 lead 3.9 min over 2.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.03+-0.00 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.01+-0.02 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.02+-0.02 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.03+-0.00 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        38,597       5,717         271       2,191     0.83
Preictal             755         156           9           1     0.17
Ictal                110          28         185           1     0.57
Postictal            201           4           1         919     0.82

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            41,908       5,721         272     0.87
Preictal             756         156           9     0.17
Ictal                111          28         185     0.57

seed 42 (4 classes)  macro-F1 4-class 0.489  3-class 0.492
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        13,454       1,570          47         521     0.86
Preictal             278          25           3           1     0.08
Ictal                 42          11          55           0     0.51
Postictal             71           4           1         299     0.80

seed 123 (4 classes)  macro-F1 4-class 0.456  3-class 0.467
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        12,913       1,849         139         691     0.83
Preictal             250          54           3           0     0.18
Ictal                 32           8          68           0     0.63
Postictal             64           0           0         311     0.83

seed 2026 (4 classes)  macro-F1 4-class 0.445  3-class 0.483
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        12,230       2,298          85         979     0.78
Preictal             227          77           3           0     0.25
Ictal                 36           9          62           1     0.57
Postictal             66           0           0         309     0.82

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    1196     748     39266       6481  0.62  0.142
  0.2     910    1034     18140      27607  0.47  0.603
  0.3     770    1174     12117      33630  0.40  0.735
  0.4     586    1358      8690      37057  0.30  0.810
  0.5     444    1500      6292      39455  0.23  0.862
  0.6     334    1610      4333      41414  0.17  0.905
  0.7     249    1695      2520      43227  0.13  0.945
  0.8     176    1768      1114      44633  0.09  0.976
  0.9     137    1807       262      45485  0.07  0.994
Full threshold analysis: /content/drive/MyDrive/shine/results/loso_chb05/threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
