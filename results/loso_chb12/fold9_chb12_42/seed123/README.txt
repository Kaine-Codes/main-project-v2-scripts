============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5037 (epoch 7)

--- Validation ---
  Macro F1:          0.5037
  Balanced Accuracy: 0.5153
  Preictal      P=0.458  R=0.481  F1=0.469  (support=135, predicted=142)
  Ictal         P=0.714  R=0.385  F1=0.500  (support=26, predicted=14)
  Interictal    P=0.951  R=0.775  F1=0.854  (support=1019, predicted=831)
  Postictal     P=0.124  R=0.420  F1=0.192  (support=81, predicted=274)

--- Test ---
  Macro F1:          0.5151
  Balanced Accuracy: 0.4957
  Preictal      P=0.534  R=0.725  F1=0.615  (support=193, predicted=262)
  Ictal         P=0.636  R=0.246  F1=0.354  (support=57, predicted=22)
  Interictal    P=0.793  R=0.812  F1=0.802  (support=515, predicted=527)
  Postictal     P=0.517  R=0.200  F1=0.288  (support=75, predicted=29)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 7 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
