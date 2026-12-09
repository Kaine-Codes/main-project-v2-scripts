============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5267 (epoch 50)

--- Validation ---
  Macro F1:          0.5267
  Balanced Accuracy: 0.6693
  Preictal      P=0.192  R=0.441  F1=0.268  (support=68, predicted=156)
  Ictal         P=0.438  R=0.467  F1=0.452  (support=15, predicted=16)
  Interictal    P=0.984  R=0.916  F1=0.949  (support=3325, predicted=3094)
  Postictal     P=0.295  R=0.853  F1=0.438  (support=75, predicted=217)

--- Test ---
  Macro F1:          0.4395
  Balanced Accuracy: 0.6189
  Preictal      P=0.031  R=0.030  F1=0.030  (support=67, predicted=65)
  Ictal         P=0.308  R=0.500  F1=0.381  (support=16, predicted=26)
  Interictal    P=0.978  R=0.946  F1=0.961  (support=3367, predicted=3257)
  Postictal     P=0.239  R=1.000  F1=0.386  (support=32, predicted=134)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
