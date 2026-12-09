============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4306 (epoch 32)

--- Validation ---
  Macro F1:          0.4306
  Balanced Accuracy: 0.4838
  Preictal      P=0.447  R=0.157  F1=0.233  (support=108, predicted=38)
  Ictal         P=0.786  R=0.478  F1=0.595  (support=23, predicted=14)
  Interictal    P=0.991  R=0.816  F1=0.895  (support=711, predicted=585)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=0, predicted=205)

--- Test ---
  Macro F1:          0.4240
  Balanced Accuracy: 0.4254
  Preictal      P=0.368  R=0.290  F1=0.324  (support=183, predicted=144)
  Ictal         P=0.533  R=0.200  F1=0.291  (support=40, predicted=15)
  Interictal    P=0.859  R=0.812  F1=0.835  (support=542, predicted=512)
  Postictal     P=0.178  R=0.400  F1=0.246  (support=75, predicted=169)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 32 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
