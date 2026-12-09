LOSO experiment loso_chb09  patient=chb09
folds=3 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb09_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.33+-0.14 (+0.0 early-persisting) FA/h 0.50+-0.10 lead 12.5 min over 1.3 detected/seed
[raw] val@0.25: strict sens 0.00+-0.00 (+1.0 early-persisting) FA/h 0.23+-0.04 lead nan min over 0.0 detected/seed
[raw] val@0.5: strict sens 0.00+-0.00 (+0.7 early-persisting) FA/h 0.22+-0.04 lead nan min over 0.0 detected/seed
[raw] val@1: strict sens 0.25+-0.25 (+0.0 early-persisting) FA/h 0.47+-0.19 lead 14.4 min over 1.0 detected/seed
[ens] 0.5: strict sens 0.25+-0.00 (+0.0 early-persisting) FA/h 0.22+-0.00 lead 10.1 min over 1.0 detected/seed
[ens] val@0.25: strict sens 0.25+-0.00 (+1.0 early-persisting) FA/h 0.19+-0.00 lead 9.0 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.25+-0.00 (+1.0 early-persisting) FA/h 0.22+-0.00 lead 9.0 min over 1.0 detected/seed
[ens] val@1: strict sens 0.25+-0.00 (+0.0 early-persisting) FA/h 0.23+-0.00 lead 9.0 min over 1.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.08+-0.02 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.08+-0.02 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.11+-0.08 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.11+-0.08 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        73,992       3,030         480      10,617     0.84
Preictal             670          40           0         100     0.05
Ictal                 85           2          90          18     0.46
Postictal             92           5           1         703     0.88

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            85,404       3,035         481     0.96
Preictal             770          40           0     0.05
Ictal                103           2          90     0.46

seed 42 (4 classes)  macro-F1 4-class 0.341  3-class 0.420
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        26,163         418         162       2,630     0.89
Preictal             235          10           0          25     0.04
Ictal                 30           0          32           3     0.49
Postictal             31           0           0         236     0.88

seed 123 (4 classes)  macro-F1 4-class 0.298  3-class 0.408
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        22,902         868         168       5,435     0.78
Preictal             230          11           0          29     0.04
Ictal                 28           0          30           7     0.46
Postictal             39           1           1         226     0.85

seed 2026 (4 classes)  macro-F1 4-class 0.329  3-class 0.404
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        24,927       1,744         150       2,552     0.85
Preictal             205          19           0          46     0.07
Ictal                 27           2          28           8     0.43
Postictal             22           4           0         241     0.90

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    1902       0     73899      13320  1.00  0.153
  0.2     632    1270     23670      63549  0.33  0.729
  0.3     452    1450     12311      74908  0.24  0.859
  0.4     315    1587      5558      81661  0.17  0.936
  0.5     213    1689      2125      85094  0.11  0.976
  0.6     114    1788      1084      86135  0.06  0.988
  0.7      72    1830       764      86455  0.04  0.991
  0.8      68    1834       382      86837  0.04  0.996
  0.9      64    1838       191      87028  0.03  0.998
Full threshold analysis: results/loso_chb09\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
