============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5232 (epoch 15)

--- Validation ---
  Macro F1:          0.5232
  Balanced Accuracy: 0.5044
  Preictal      P=0.191  R=0.362  F1=0.250  (support=105, predicted=199)
  Ictal         P=1.000  R=0.571  F1=0.727  (support=14, predicted=8)
  Interictal    P=0.958  R=0.938  F1=0.948  (support=3288, predicted=3219)
  Postictal     P=0.196  R=0.147  F1=0.168  (support=75, predicted=56)

--- Test ---
  Macro F1:          0.4351
  Balanced Accuracy: 0.6237
  Preictal      P=0.064  R=0.562  F1=0.115  (support=105, predicted=918)
  Ictal         P=0.444  R=0.267  F1=0.333  (support=15, predicted=9)
  Interictal    P=0.979  R=0.693  F1=0.811  (support=3288, predicted=2327)
  Postictal     P=0.319  R=0.973  F1=0.480  (support=75, predicted=229)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 15 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
