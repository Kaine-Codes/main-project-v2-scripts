============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6662 (epoch 41)

--- Validation ---
  Macro F1:          0.6662
  Balanced Accuracy: 0.6501
  Preictal      P=0.507  R=0.522  F1=0.515  (support=67, predicted=69)
  Ictal         P=0.889  R=0.471  F1=0.615  (support=17, predicted=9)
  Interictal    P=0.973  R=0.967  F1=0.970  (support=2454, predicted=2440)
  Postictal     P=0.505  R=0.640  F1=0.565  (support=75, predicted=95)

--- Test ---
  Macro F1:          0.4211
  Balanced Accuracy: 0.3836
  Preictal      P=0.036  R=0.015  F1=0.021  (support=68, predicted=28)
  Ictal         P=0.833  R=0.357  F1=0.500  (support=14, predicted=6)
  Interictal    P=0.960  R=0.976  F1=0.968  (support=3325, predicted=3380)
  Postictal     P=0.206  R=0.187  F1=0.196  (support=75, predicted=68)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
