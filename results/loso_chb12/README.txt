LOSO experiment loso_chb12  patient=chb12
folds=10 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb12_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.73+-0.08 (+1.3 early-persisting) FA/h 1.05+-0.04 lead 11.1 min over 19.7 detected/seed
[raw] val@0.25: strict sens 0.60+-0.14 (+7.0 early-persisting) FA/h 0.61+-0.20 lead 11.1 min over 16.3 detected/seed
[raw] val@0.5: strict sens 0.60+-0.14 (+7.0 early-persisting) FA/h 0.61+-0.20 lead 11.1 min over 16.3 detected/seed
[raw] val@1: strict sens 0.62+-0.12 (+6.0 early-persisting) FA/h 0.74+-0.09 lead 11.1 min over 16.7 detected/seed
[ens] 0.5: strict sens 0.70+-0.00 (+2.0 early-persisting) FA/h 0.77+-0.00 lead 10.6 min over 19.0 detected/seed
[ens] val@0.25: strict sens 0.63+-0.00 (+6.0 early-persisting) FA/h 0.54+-0.00 lead 10.1 min over 17.0 detected/seed
[ens] val@0.5: strict sens 0.63+-0.00 (+6.0 early-persisting) FA/h 0.54+-0.00 lead 10.1 min over 17.0 detected/seed
[ens] val@1: strict sens 0.63+-0.00 (+6.0 early-persisting) FA/h 0.61+-0.00 lead 10.7 min over 17.0 detected/seed
[prior] 0.5: strict sens 0.58+-0.08 (+0.0 early-persisting) FA/h 0.49+-0.04 lead 9.9 min over 15.7 detected/seed
[prior] val@0.25: strict sens 0.64+-0.08 (+2.0 early-persisting) FA/h 0.64+-0.12 lead 9.9 min over 17.3 detected/seed
[prior] val@0.5: strict sens 0.64+-0.08 (+2.0 early-persisting) FA/h 0.64+-0.12 lead 9.9 min over 17.3 detected/seed
[prior] val@1: strict sens 0.65+-0.11 (+2.0 early-persisting) FA/h 0.69+-0.08 lead 10.2 min over 17.7 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        15,802       2,430         161       1,578     0.79
Preictal           1,310       1,076          63         695     0.34
Ictal                329         236         242         162     0.25
Postictal            980         689          71         219     0.11

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            18,579       3,119         232     0.85
Preictal           2,005       1,076          63     0.34
Ictal                491         236         242     0.25

seed 42 (4 classes)  macro-F1 4-class 0.396  3-class 0.502
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         5,209         792          48         608     0.78
Preictal             402         369          18         259     0.35
Ictal                111          82          85          45     0.26
Postictal            312         219          19         103     0.16

seed 123 (4 classes)  macro-F1 4-class 0.374  3-class 0.480
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         5,290         944          51         372     0.79
Preictal             463         368          17         200     0.35
Ictal                109          83          77          54     0.24
Postictal            351         209          34          59     0.09

seed 2026 (4 classes)  macro-F1 4-class 0.373  3-class 0.488
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         5,303         694          62         598     0.80
Preictal             445         339          28         236     0.32
Ictal                109          71          80          63     0.25
Postictal            317         261          18          57     0.09

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    5573     286     13047       4578  0.95  0.260
  0.2    3683    2176      5166      12459  0.63  0.707
  0.3    3160    2699      4137      13488  0.54  0.765
  0.4    2665    3194      3212      14413  0.45  0.818
  0.5    2245    3614      2257      15368  0.38  0.872
  0.6    1718    4141      1233      16392  0.29  0.930
  0.7    1005    4854       629      16996  0.17  0.964
  0.8     490    5369       317      17308  0.08  0.982
  0.9     140    5719       126      17499  0.02  0.993
Full threshold analysis: results/loso_chb12\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
