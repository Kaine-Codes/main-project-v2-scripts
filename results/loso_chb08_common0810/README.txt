LOSO experiment loso_chb08_common0810  patient=chb08
folds=5 seeds=[42, 123, 2026] epochs=50 lr=0.001 channel_sizes=32,32,48,48,64,64 conv=depthwise feature_scaling=robust class_weighting=none soft_targets=True smooth_k=3 fa_targets=[0.25, 0.5, 1.0] persist_n=1 sop_min=20.0 sph_min=0.0 inter_ratio=1.0 post_ratio=1.0 ctx_zones=True cross_file_labels=True recalibrated_per_fold=False data_dir=4s_windows_chb08_common0810_noraw
features: 80 inputs, e.g. P3-O1_hjorth_activity ... FP1-F3_kurtosis
[raw] 0.5: strict sens 0.80+-0.00 (+0.0 early-persisting) FA/h 0.92+-0.13 lead 14.1 min over 4.0 detected/seed
[raw] val@0.25: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.23+-0.14 lead 14.7 min over 1.0 detected/seed
[raw] val@0.5: strict sens 0.27+-0.12 (+0.0 early-persisting) FA/h 0.56+-0.22 lead 16.4 min over 1.3 detected/seed
[raw] val@1: strict sens 0.60+-0.20 (+0.3 early-persisting) FA/h 1.04+-0.22 lead 14.9 min over 3.0 detected/seed
[ens] 0.5: strict sens 0.80+-0.00 (+0.0 early-persisting) FA/h 1.00+-0.00 lead 12.7 min over 4.0 detected/seed
[ens] val@0.25: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.25+-0.00 lead 14.6 min over 1.0 detected/seed
[ens] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.56+-0.00 lead 18.0 min over 1.0 detected/seed
[ens] val@1: strict sens 0.80+-0.00 (+0.0 early-persisting) FA/h 1.13+-0.00 lead 12.0 min over 4.0 detected/seed
[prior] 0.5: strict sens 0.00+-0.00 (+0.0 early-persisting) FA/h 0.06+-0.00 lead nan min over 0.0 detected/seed
[prior] val@0.25: strict sens 0.13+-0.12 (+0.0 early-persisting) FA/h 0.21+-0.19 lead 11.7 min over 0.7 detected/seed
[prior] val@0.5: strict sens 0.20+-0.00 (+0.0 early-persisting) FA/h 0.31+-0.13 lead 13.1 min over 1.0 detected/seed
[prior] val@1: strict sens 0.27+-0.12 (+0.7 early-persisting) FA/h 0.48+-0.19 lead 13.7 min over 1.3 detected/seed

=== THRESHOLD ANALYSIS: CONFUSION MATRICES (begin) ===
Window-level TEST confusion of the best checkpoints (argmax), pooled over folds; rows = true, cols = predicted.
Sum over 3 seeds (4 classes):
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal        19,247       1,886         245       1,302     0.85
Preictal             713         277           7          11     0.27
Ictal                118          21         292          31     0.63
Postictal            360           8         110         581     0.55

Sum over seeds (3 classes, Normal = Interictal + Postictal):
true\pred         Normal    Preictal       Ictal   recall
Normal            21,490       1,894         355     0.91
Preictal             724         277           7     0.27
Ictal                149          21         292     0.63

seed 42 (4 classes)  macro-F1 4-class 0.493  3-class 0.540
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,582         655          51         272     0.87
Preictal             241          91           3           1     0.27
Ictal                 45          10          92           7     0.60
Postictal            147           7          51         148     0.42

seed 123 (4 classes)  macro-F1 4-class 0.480  3-class 0.537
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,279         515         138         628     0.83
Preictal             249          82           3           2     0.24
Ictal                 38           4         102          10     0.66
Postictal            119           1          11         222     0.63

seed 2026 (4 classes)  macro-F1 4-class 0.512  3-class 0.552
true\pred     Interictal    Preictal       Ictal   Postictal   recall
Interictal         6,386         716          56         402     0.84
Preictal             223         104           1           8     0.31
Ictal                 35           7          98          14     0.64
Postictal             94           0          48         211     0.60

Decision-level alarm confusion per threshold (sum over seeds; positive = [onset-SOP, offset], negative = outside every exclusion zone):
  thr     TP      FN        FP         TN   sens   spec
  0.1    2595       0     14298       7257  1.00  0.337
  0.2    1861     734      5421      16134  0.72  0.749
  0.3    1495    1100      4113      17442  0.58  0.809
  0.4    1194    1401      3005      18550  0.46  0.861
  0.5     884    1711      1922      19633  0.34  0.911
  0.6     654    1941      1111      20444  0.25  0.948
  0.7     503    2092       620      20935  0.19  0.971
  0.8     366    2229       257      21298  0.14  0.988
  0.9     247    2348        72      21483  0.10  0.997
Full threshold analysis: results/loso_chb08_common0810\threshold_analysis/README.md
=== THRESHOLD ANALYSIS: CONFUSION MATRICES (end) ===
