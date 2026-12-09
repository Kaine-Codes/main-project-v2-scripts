LOSO experiment loso_chb08_seq60  patient=chb08
folds=5 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb08_seq60_noraw
features: 80 inputs, e.g. FT10-T8_hjorth_activity ... F4-C4_kurtosis
[raw] 0.5: strict sens 0.80+-0.00 (+0.0 early-persisting) FA/h 1.00+-0.07 lead 14.6 min over 4.0 detected/seed
[raw] val@0.25: strict sens 0.07+-0.12 (+0.0 early-persisting) FA/h 0.20+-0.09 lead 6.1 min over 0.3 detected/seed
[raw] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.42+-0.12 lead 14.1 min over 1.0 detected/seed
[raw] val@1: strict sens 0.60+-0.20 (+0.0 early-persisting) FA/h 0.82+-0.09 lead 15.4 min over 3.0 detected/seed
[ens] 0.5: strict sens 0.80+-0.00 (+0.0 early-persisting) FA/h 0.96+-0.00 lead 13.3 min over 4.0 detected/seed
[ens] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.24+-0.00 lead nan min over 0.0 detected/seed
[ens] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.36+-0.00 lead 7.7 min over 1.0 detected/seed
[ens] val@1: strict sens 0.60+-0.00 (+0.0 early-persisting) FA/h 0.72+-0.00 lead 16.0 min over 3.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.06+-0.06 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.08+-0.09 lead nan min over 0.0 detected/seed
[prior] val@0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.22+-0.07 lead nan min over 0.0 detected/seed
[prior] val@1: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.22+-0.07 lead nan min over 0.0 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        19,801       2,346         150       1,283     0.84
Preictal             688         312           1           7     0.31
Ictal                105          28         275          54     0.60
Postictal            350           2          82         625     0.59

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            22,059       2,348         232     0.90
Preictal             695         312           1     0.31
Ictal                159          28         275     0.60

seed 42 (4 classes)  macro-F1 4-class 0.521  3-class 0.577
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,479         867          29         485     0.82
Preictal             234         100           0           2     0.30
Ictal                 40           5          98          11     0.64
Postictal            121           1          19         212     0.60

seed 123 (4 classes)  macro-F1 4-class 0.485  3-class 0.528
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,630         738          94         398     0.84
Preictal             202         129           0           5     0.38
Ictal                 31          14          86          23     0.56
Postictal            113           1          52         187     0.53

seed 2026 (4 classes)  macro-F1 4-class 0.533  3-class 0.572
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,692         741          27         400     0.85
Preictal             252          83           1           0     0.25
Ictal                 34           9          91          20     0.59
Postictal            116           0          11         226     0.64

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    2595       0     12456       9999  1.00  0.445
  0.2    1932     663      5685      16770  0.74  0.747
  0.3    1593    1002      4640      17815  0.61  0.793
  0.4    1305    1290      3626      18829  0.50  0.839
  0.5     965    1630      2588      19867  0.37  0.885
  0.6     604    1991      1522      20933  0.23  0.932
  0.7     341    2254       596      21859  0.13  0.973
  0.8     250    2345       163      22292  0.10  0.993
  0.9     221    2374        33      22422  0.09  0.999
Full threshold analysis: results/loso_chb08_seq60\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
