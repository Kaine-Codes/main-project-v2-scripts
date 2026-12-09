============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3920 (epoch 29)

--- Validation ---
  Macro F1:          0.3920
  Balanced Accuracy: 0.5482
  Preictal      P=0.025  R=0.269  F1=0.046  (support=26, predicted=279)
  Ictal         P=0.071  R=0.111  F1=0.087  (support=9, predicted=14)
  Interictal    P=0.990  R=0.879  F1=0.931  (support=3430, predicted=3044)
  Postictal     P=0.345  R=0.933  F1=0.504  (support=75, predicted=203)

--- Test ---
  Macro F1:          0.2731
  Balanced Accuracy: 0.3890
  Preictal      P=0.000  R=0.000  F1=0.000  (support=77, predicted=569)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=16)
  Interictal    P=0.979  R=0.809  F1=0.886  (support=5149, predicted=4257)
  Postictal     P=0.120  R=0.747  F1=0.206  (support=75, predicted=468)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 29 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
