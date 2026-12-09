============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4340 (epoch 50)

--- Validation ---
  Macro F1:          0.4340
  Balanced Accuracy: 0.4334
  Preictal      P=0.354  R=0.279  F1=0.312  (support=183, predicted=144)
  Ictal         P=0.400  R=0.250  F1=0.308  (support=40, predicted=25)
  Interictal    P=0.828  R=0.845  F1=0.837  (support=542, predicted=553)
  Postictal     P=0.229  R=0.360  F1=0.280  (support=75, predicted=118)

--- Test ---
  Macro F1:          0.4884
  Balanced Accuracy: 0.5129
  Preictal      P=0.409  R=0.385  F1=0.397  (support=135, predicted=127)
  Ictal         P=0.395  R=0.577  F1=0.469  (support=26, predicted=38)
  Interictal    P=0.969  R=0.954  F1=0.961  (support=1019, predicted=1003)
  Postictal     P=0.118  R=0.136  F1=0.126  (support=81, predicted=93)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
