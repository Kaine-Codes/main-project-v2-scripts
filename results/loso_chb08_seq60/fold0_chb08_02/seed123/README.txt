============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3903 (epoch 2)

--- Validation ---
  Macro F1:          0.3903
  Balanced Accuracy: 0.5023
  Preictal      P=0.151  R=0.582  F1=0.240  (support=67, predicted=258)
  Ictal         P=0.375  R=0.484  F1=0.423  (support=31, predicted=40)
  Interictal    P=0.938  R=0.697  F1=0.800  (support=1573, predicted=1168)
  Postictal     P=0.062  R=0.246  F1=0.099  (support=69, predicted=274)

--- Test ---
  Macro F1:          0.4191
  Balanced Accuracy: 0.4689
  Preictal      P=0.092  R=0.456  F1=0.153  (support=68, predicted=338)
  Ictal         P=0.714  R=0.345  F1=0.465  (support=29, predicted=14)
  Interictal    P=0.932  R=0.742  F1=0.826  (support=1568, predicted=1248)
  Postictal     P=0.179  R=0.333  F1=0.233  (support=75, predicted=140)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 2 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
