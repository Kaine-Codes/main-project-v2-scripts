LOSO experiment loso_chb10_chb10top  patient=chb10
folds=7 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb10_chb10top_noraw
features: 80 inputs, e.g. F3-C3_hjorth_activity ... T7-P7_kurtosis
[raw] 0.5: strict sens 0.62+-0.08 (+0.7 early-persisting) FA/h 0.72+-0.07 lead 12.6 min over 4.3 detected/seed
[raw] val@0.25: strict sens 0.38+-0.08 (+0.3 early-persisting) FA/h 0.31+-0.03 lead 13.6 min over 2.7 detected/seed
[raw] val@0.5: strict sens 0.43+-0.29 (+2.3 early-persisting) FA/h 0.54+-0.14 lead 17.0 min over 3.0 detected/seed
[raw] val@1: strict sens 0.38+-0.33 (+2.0 early-persisting) FA/h 0.63+-0.19 lead 14.8 min over 2.7 detected/seed
[ens] 0.5: strict sens 0.43+-0.00 (+1.0 early-persisting) FA/h 0.56+-0.00 lead 13.4 min over 3.0 detected/seed
[ens] val@0.25: strict sens 0.29+-0.00 (+1.0 early-persisting) FA/h 0.25+-0.00 lead 17.0 min over 2.0 detected/seed
[ens] val@0.5: strict sens 0.29+-0.00 (+2.0 early-persisting) FA/h 0.29+-0.00 lead 18.7 min over 2.0 detected/seed
[ens] val@1: strict sens 0.29+-0.00 (+1.0 early-persisting) FA/h 0.49+-0.00 lead 18.7 min over 2.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.01+-0.03 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.01+-0.01 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+0.3 early-persisting) FA/h 0.03+-0.03 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+0.3 early-persisting) FA/h 0.03+-0.03 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        55,219       4,056         328       2,503     0.89
Preictal             939         476           1           0     0.34
Ictal                122          55         143           1     0.45
Postictal            623           1           4         818     0.57

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            59,163       4,057         332     0.93
Preictal             939         476           1     0.34
Ictal                123          55         143     0.45

seed 42 (4 classes)  macro-F1 4-class 0.452  3-class 0.507
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,204       1,478          84         936     0.88
Preictal             308         164           0           0     0.35
Ictal                 39          18          50           0     0.47
Postictal            210           1           1         270     0.56

seed 123 (4 classes)  macro-F1 4-class 0.439  3-class 0.470
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,397       1,418         163         724     0.89
Preictal             314         158           0           0     0.33
Ictal                 45          13          49           0     0.46
Postictal            207           0           2         273     0.57

seed 2026 (4 classes)  macro-F1 4-class 0.456  3-class 0.503
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,618       1,160          81         843     0.90
Preictal             317         154           1           0     0.33
Ictal                 38          24          44           1     0.41
Postictal            206           0           1         275     0.57

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    2943     360     47942      12415  0.89  0.206
  0.2    1837    1466     10028      50329  0.56  0.834
  0.3    1565    1738      7187      53170  0.47  0.881
  0.4    1333    1970      5396      54961  0.40  0.911
  0.5    1098    2205      4030      56327  0.33  0.933
  0.6     880    2423      2912      57445  0.27  0.952
  0.7     641    2662      2027      58330  0.19  0.966
  0.8     328    2975       911      59446  0.10  0.985
  0.9     104    3199       216      60141  0.03  0.996
Full threshold analysis: results/loso_chb10_chb10top\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
