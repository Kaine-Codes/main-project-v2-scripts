============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3341 (epoch 46)

--- Validation ---
  Macro F1:          0.3341
  Balanced Accuracy: 0.4127
  Preictal      P=0.000  R=0.000  F1=0.000  (support=0, predicted=102)
  Ictal         P=0.333  R=0.091  F1=0.143  (support=11, predicted=3)
  Interictal    P=0.987  R=0.974  F1=0.980  (support=4954, predicted=4888)
  Postictal     P=0.277  R=0.173  F1=0.213  (support=75, predicted=47)

--- Test ---
  Macro F1:          0.4147
  Balanced Accuracy: 0.4535
  Preictal      P=0.297  R=0.632  F1=0.404  (support=68, predicted=145)
  Ictal         P=0.833  R=0.149  F1=0.252  (support=101, predicted=18)
  Interictal    P=0.970  R=0.940  F1=0.955  (support=4284, predicted=4150)
  Postictal     P=0.033  R=0.093  F1=0.048  (support=75, predicted=215)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
