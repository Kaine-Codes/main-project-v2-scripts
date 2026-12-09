LOSO experiment loso_chb08_pre30  patient=chb08
folds=5 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=30.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb08_pre30_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.87+-0.12 (+0.0 early-persisting) FA/h 0.81+-0.15 lead 22.5 min over 4.3 detected/seed
[raw] val@0.25: strict sens 0.20+-0.00 (+0.3 early-persisting) FA/h 0.18+-0.08 lead 24.1 min over 1.0 detected/seed
[raw] val@0.5: strict sens 0.20+-0.00 (+0.3 early-persisting) FA/h 0.26+-0.07 lead 26.2 min over 1.0 detected/seed
[raw] val@1: strict sens 0.87+-0.23 (+0.0 early-persisting) FA/h 0.77+-0.14 lead 22.9 min over 4.3 detected/seed
[ens] 0.5: strict sens 0.80+-0.00 (+0.0 early-persisting) FA/h 0.66+-0.00 lead 19.4 min over 4.0 detected/seed
[ens] val@0.25: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.13+-0.00 lead 24.4 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.13+-0.00 lead 25.7 min over 1.0 detected/seed
[ens] val@1: strict sens 0.40+-0.00 (+1.0 early-persisting) FA/h 0.66+-0.00 lead 24.8 min over 2.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.02+-0.04 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.11+-0.10 lead 22.3 min over 1.0 detected/seed
[prior] val@0.5: strict sens 0.40+-0.20 (+0.0 early-persisting) FA/h 0.33+-0.23 lead 20.4 min over 2.0 detected/seed
[prior] val@1: strict sens 0.33+-0.23 (+1.7 early-persisting) FA/h 0.55+-0.20 lead 22.2 min over 1.7 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,819       2,450          97         750     0.85
Preictal           1,082         476           8           6     0.30
Ictal                101          43         265          53     0.57
Postictal            382           7         105         565     0.53

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            20,516       2,457         202     0.89
Preictal           1,088         476           8     0.30
Ictal                154          43         265     0.57

seed 42 (4 classes)  macro-F1 4-class 0.505  3-class 0.546
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         5,990       1,046          41         295     0.81
Preictal             321         196           5           2     0.37
Ictal                 38          14          87          15     0.56
Postictal            130           4          46         173     0.49

seed 123 (4 classes)  macro-F1 4-class 0.523  3-class 0.550
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,311         798          42         221     0.86
Preictal             356         165           0           3     0.31
Ictal                 31          17          87          19     0.56
Postictal            117           3          53         180     0.51

seed 2026 (4 classes)  macro-F1 4-class 0.570  3-class 0.597
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,518         606          14         234     0.88
Preictal             405         115           3           1     0.22
Ictal                 32          12          91          19     0.59
Postictal            135           0           6         212     0.60

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    3684      36     11665       8765  0.99  0.429
  0.2    2859     861      4995      15435  0.77  0.756
  0.3    2394    1326      4177      16253  0.64  0.796
  0.4    1915    1805      3298      17132  0.51  0.839
  0.5    1364    2356      2438      17992  0.37  0.881
  0.6     809    2911      1543      18887  0.22  0.924
  0.7     422    3298       773      19657  0.11  0.962
  0.8     253    3467       177      20253  0.07  0.991
  0.9     214    3506         0      20430  0.06  1.000
Full threshold analysis: results/loso_chb08_pre30\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
