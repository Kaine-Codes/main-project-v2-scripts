============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3187 (epoch 36)

--- Validation ---
  Macro F1:          0.3187
  Balanced Accuracy: 0.4006
  Preictal      P=0.000  R=0.000  F1=0.000  (support=0, predicted=277)
  Ictal         P=0.111  R=0.091  F1=0.100  (support=11, predicted=9)
  Interictal    P=0.987  R=0.938  F1=0.962  (support=4954, predicted=4707)
  Postictal     P=0.277  R=0.173  F1=0.213  (support=75, predicted=47)

--- Test ---
  Macro F1:          0.3451
  Balanced Accuracy: 0.4344
  Preictal      P=0.211  R=0.735  F1=0.328  (support=68, predicted=237)
  Ictal         P=0.333  R=0.050  F1=0.086  (support=101, predicted=15)
  Interictal    P=0.977  R=0.939  F1=0.958  (support=4284, predicted=4118)
  Postictal     P=0.006  R=0.013  F1=0.009  (support=75, predicted=158)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 36 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
