LOSO experiment loso_chb10_pre30  patient=chb10
folds=7 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=30.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb10_pre30_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.84+-0.09 lead 18.0 min over 5.0 detected/seed
[raw] val@0.25: strict sens 0.43+-0.14 (+0.7 early-persisting) FA/h 0.39+-0.15 lead 17.4 min over 3.0 detected/seed
[raw] val@0.5: strict sens 0.48+-0.16 (+1.3 early-persisting) FA/h 0.57+-0.17 lead 18.6 min over 3.3 detected/seed
[raw] val@1: strict sens 0.62+-0.08 (+0.7 early-persisting) FA/h 0.82+-0.01 lead 18.5 min over 4.3 detected/seed
[ens] 0.5: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.76+-0.00 lead 16.4 min over 5.0 detected/seed
[ens] val@0.25: strict sens 0.29+-0.00 (+0.0 early-persisting) FA/h 0.28+-0.00 lead 20.2 min over 2.0 detected/seed
[ens] val@0.5: strict sens 0.57+-0.00 (+1.0 early-persisting) FA/h 0.41+-0.00 lead 14.9 min over 4.0 detected/seed
[ens] val@1: strict sens 0.71+-0.00 (+0.0 early-persisting) FA/h 0.67+-0.00 lead 16.6 min over 5.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.03+-0.01 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.05+-0.08 (+1.0 early-persisting) FA/h 0.11+-0.05 lead 9.7 min over 0.3 detected/seed
[prior] val@0.5: strict sens 0.05+-0.08 (+1.3 early-persisting) FA/h 0.13+-0.05 lead 9.7 min over 0.3 detected/seed
[prior] val@1: strict sens 0.05+-0.08 (+1.3 early-persisting) FA/h 0.13+-0.05 lead 9.7 min over 0.3 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        53,758       4,987         148       2,355     0.88
Preictal           1,388         880           2           4     0.39
Ictal                146          43         125           7     0.39
Postictal            734          16           2         694     0.48

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            57,541       5,003         150     0.92
Preictal           1,392         880           2     0.39
Ictal                153          43         125     0.39

seed 42 (4 classes)  macro-F1 4-class 0.481  3-class 0.535
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        17,728       1,943          47         698     0.87
Preictal             437         319           1           1     0.42
Ictal                 42          17          46           2     0.43
Postictal            231           3           1         247     0.51

seed 123 (4 classes)  macro-F1 4-class 0.450  3-class 0.520
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,003       1,383          61         969     0.88
Preictal             471         284           0           3     0.37
Ictal                 52          13          39           3     0.36
Postictal            250           2           0         230     0.48

seed 2026 (4 classes)  macro-F1 4-class 0.465  3-class 0.524
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        18,027       1,661          40         688     0.88
Preictal             480         277           1           0     0.37
Ictal                 52          13          40           2     0.37
Postictal            253          11           1         217     0.45

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    3924     729     42764      16018  0.84  0.272
  0.2    2257    2396     13212      45570  0.49  0.775
  0.3    1879    2774      9517      49265  0.40  0.838
  0.4    1623    3030      7115      51667  0.35  0.879
  0.5    1396    3257      5084      53698  0.30  0.914
  0.6    1141    3512      3455      55327  0.25  0.941
  0.7     817    3836      2125      56657  0.18  0.964
  0.8     503    4150       940      57842  0.11  0.984
  0.9     158    4495       165      58617  0.03  0.997
Full threshold analysis: results/loso_chb10_pre30\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
