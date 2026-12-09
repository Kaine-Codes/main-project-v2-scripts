============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3607 (epoch 49)

--- Validation ---
  Macro F1:          0.3607
  Balanced Accuracy: 0.3185
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=87)
  Ictal         P=1.000  R=0.214  F1=0.353  (support=14, predicted=3)
  Interictal    P=0.957  R=0.966  F1=0.962  (support=3325, predicted=3358)
  Postictal     P=0.206  R=0.093  F1=0.128  (support=75, predicted=34)

--- Test ---
  Macro F1:          0.4926
  Balanced Accuracy: 0.6577
  Preictal      P=0.234  R=0.500  F1=0.319  (support=68, predicted=145)
  Ictal         P=0.375  R=0.400  F1=0.387  (support=15, predicted=16)
  Interictal    P=0.982  R=0.891  F1=0.934  (support=3325, predicted=3015)
  Postictal     P=0.205  R=0.840  F1=0.330  (support=75, predicted=307)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 49 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
