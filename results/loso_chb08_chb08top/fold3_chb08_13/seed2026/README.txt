============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5411 (epoch 41)

--- Validation ---
  Macro F1:          0.5411
  Balanced Accuracy: 0.5711
  Preictal      P=0.088  R=0.164  F1=0.115  (support=67, predicted=125)
  Ictal         P=0.778  R=0.512  F1=0.618  (support=41, predicted=27)
  Interictal    P=0.939  R=0.875  F1=0.906  (support=1500, predicted=1397)
  Postictal     P=0.410  R=0.733  F1=0.526  (support=75, predicted=134)

--- Test ---
  Macro F1:          0.6561
  Balanced Accuracy: 0.7499
  Preictal      P=0.227  R=0.552  F1=0.322  (support=67, predicted=163)
  Ictal         P=1.000  R=0.607  F1=0.756  (support=28, predicted=17)
  Interictal    P=0.975  R=0.867  F1=0.918  (support=1510, predicted=1343)
  Postictal     P=0.465  R=0.973  F1=0.629  (support=75, predicted=157)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
