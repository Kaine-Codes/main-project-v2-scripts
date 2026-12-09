============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4224 (epoch 19)

--- Validation ---
  Macro F1:          0.4224
  Balanced Accuracy: 0.4547
  Preictal      P=0.408  R=0.268  F1=0.323  (support=183, predicted=120)
  Ictal         P=0.346  R=0.225  F1=0.273  (support=40, predicted=26)
  Interictal    P=0.872  R=0.753  F1=0.808  (support=542, predicted=468)
  Postictal     P=0.190  R=0.573  F1=0.286  (support=75, predicted=226)

--- Test ---
  Macro F1:          0.4648
  Balanced Accuracy: 0.5032
  Preictal      P=0.303  R=0.348  F1=0.324  (support=135, predicted=155)
  Ictal         P=0.447  R=0.654  F1=0.531  (support=26, predicted=38)
  Interictal    P=0.974  R=0.838  F1=0.901  (support=1019, predicted=877)
  Postictal     P=0.073  R=0.173  F1=0.103  (support=81, predicted=191)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 19 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
