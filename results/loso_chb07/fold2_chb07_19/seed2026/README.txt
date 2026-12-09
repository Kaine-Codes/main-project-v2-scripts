============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3198 (epoch 46)

--- Validation ---
  Macro F1:          0.3198
  Balanced Accuracy: 0.4918
  Preictal      P=0.001  R=0.030  F1=0.003  (support=67, predicted=1334)
  Ictal         P=0.061  R=0.333  F1=0.103  (support=18, predicted=99)
  Interictal    P=0.990  R=0.844  F1=0.911  (support=11047, predicted=9415)
  Postictal     P=0.159  R=0.760  F1=0.263  (support=75, predicted=359)

--- Test ---
  Macro F1:          0.3050
  Balanced Accuracy: 0.4806
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=349)
  Ictal         P=0.075  R=0.400  F1=0.127  (support=25, predicted=133)
  Interictal    P=0.989  R=0.906  F1=0.945  (support=10165, predicted=9313)
  Postictal     P=0.084  R=0.616  F1=0.148  (support=73, predicted=535)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
