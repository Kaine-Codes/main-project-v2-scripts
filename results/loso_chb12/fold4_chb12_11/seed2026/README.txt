============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2907 (epoch 36)

--- Validation ---
  Macro F1:          0.2907
  Balanced Accuracy: 0.3095
  Preictal      P=0.025  R=0.200  F1=0.044  (support=10, predicted=81)
  Ictal         P=1.000  R=0.136  F1=0.240  (support=44, predicted=6)
  Interictal    P=0.857  R=0.902  F1=0.879  (support=711, predicted=748)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=5)

--- Test ---
  Macro F1:          0.2231
  Balanced Accuracy: 0.2426
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=45)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=12, predicted=0)
  Interictal    P=0.826  R=0.970  F1=0.892  (support=539, predicted=633)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=16)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 36 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
