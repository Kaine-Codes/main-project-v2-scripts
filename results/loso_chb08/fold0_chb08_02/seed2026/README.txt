============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4199 (epoch 37)

--- Validation ---
  Macro F1:          0.4199
  Balanced Accuracy: 0.4208
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=57)
  Ictal         P=0.690  R=0.645  F1=0.667  (support=31, predicted=29)
  Interictal    P=0.911  R=0.893  F1=0.902  (support=1513, predicted=1483)
  Postictal     P=0.090  R=0.145  F1=0.111  (support=69, predicted=111)

--- Test ---
  Macro F1:          0.5334
  Balanced Accuracy: 0.5521
  Preictal      P=0.063  R=0.176  F1=0.093  (support=68, predicted=190)
  Ictal         P=0.682  R=0.517  F1=0.588  (support=29, predicted=22)
  Interictal    P=0.937  R=0.848  F1=0.890  (support=1508, predicted=1365)
  Postictal     P=0.485  R=0.667  F1=0.562  (support=75, predicted=103)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 37 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
