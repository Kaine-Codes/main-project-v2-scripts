============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5210 (epoch 12)

--- Validation ---
  Macro F1:          0.5210
  Balanced Accuracy: 0.5977
  Preictal      P=0.380  R=0.912  F1=0.537  (support=68, predicted=163)
  Ictal         P=0.556  R=0.357  F1=0.435  (support=14, predicted=9)
  Interictal    P=0.969  R=0.922  F1=0.945  (support=2453, predicted=2334)
  Postictal     P=0.144  R=0.200  F1=0.168  (support=75, predicted=104)

--- Test ---
  Macro F1:          0.4859
  Balanced Accuracy: 0.7440
  Preictal      P=0.078  R=0.970  F1=0.144  (support=67, predicted=837)
  Ictal         P=0.324  R=0.579  F1=0.415  (support=19, predicted=34)
  Interictal    P=0.988  R=0.654  F1=0.787  (support=2449, predicted=1620)
  Postictal     P=0.487  R=0.773  F1=0.598  (support=75, predicted=119)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 12 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
