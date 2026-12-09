============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4076 (epoch 49)

--- Validation ---
  Macro F1:          0.4076
  Balanced Accuracy: 0.4377
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=53)
  Ictal         P=0.500  R=0.645  F1=0.563  (support=31, predicted=40)
  Interictal    P=0.927  R=0.903  F1=0.915  (support=1573, predicted=1532)
  Postictal     P=0.122  R=0.203  F1=0.152  (support=69, predicted=115)

--- Test ---
  Macro F1:          0.4896
  Balanced Accuracy: 0.5164
  Preictal      P=0.019  R=0.044  F1=0.027  (support=68, predicted=154)
  Ictal         P=0.625  R=0.517  F1=0.566  (support=29, predicted=24)
  Interictal    P=0.932  R=0.851  F1=0.890  (support=1568, predicted=1431)
  Postictal     P=0.374  R=0.653  F1=0.476  (support=75, predicted=131)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 49 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
