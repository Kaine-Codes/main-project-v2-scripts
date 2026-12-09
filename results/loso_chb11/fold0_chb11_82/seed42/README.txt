============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3793 (epoch 46)

--- Validation ---
  Macro F1:          0.3793
  Balanced Accuracy: 0.4900
  Preictal      P=0.481  R=0.382  F1=0.426  (support=68, predicted=54)
  Ictal         P=0.075  R=0.636  F1=0.135  (support=11, predicted=93)
  Interictal    P=0.980  R=0.915  F1=0.946  (support=4886, predicted=4558)
  Postictal     P=0.006  R=0.027  F1=0.010  (support=75, predicted=335)

--- Test ---
  Macro F1:          0.2579
  Balanced Accuracy: 0.4068
  Preictal      P=0.000  R=0.000  F1=0.000  (support=0, predicted=64)
  Ictal         P=0.037  R=0.273  F1=0.065  (support=11, predicted=82)
  Interictal    P=0.987  R=0.948  F1=0.967  (support=4954, predicted=4756)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=138)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
