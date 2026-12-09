============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4411 (epoch 50)

--- Validation ---
  Macro F1:          0.4411
  Balanced Accuracy: 0.4190
  Preictal      P=0.081  R=0.176  F1=0.111  (support=68, predicted=148)
  Ictal         P=1.000  R=0.111  F1=0.200  (support=9, predicted=1)
  Interictal    P=0.943  R=0.888  F1=0.915  (support=1219, predicted=1149)
  Postictal     P=0.583  R=0.500  F1=0.538  (support=14, predicted=12)

--- Test ---
  Macro F1:          0.4130
  Balanced Accuracy: 0.5410
  Preictal      P=0.119  R=0.269  F1=0.165  (support=26, predicted=59)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=1)
  Interictal    P=0.991  R=0.948  F1=0.969  (support=3430, predicted=3281)
  Postictal     P=0.357  R=0.947  F1=0.518  (support=75, predicted=199)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
