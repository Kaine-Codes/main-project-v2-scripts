============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5407 (epoch 39)

--- Validation ---
  Macro F1:          0.5407
  Balanced Accuracy: 0.6195
  Preictal      P=0.248  R=0.905  F1=0.389  (support=105, predicted=383)
  Ictal         P=0.667  R=0.552  F1=0.604  (support=29, predicted=24)
  Interictal    P=0.945  R=0.795  F1=0.863  (support=1471, predicted=1237)
  Postictal     P=0.472  R=0.227  F1=0.306  (support=75, predicted=36)

--- Test ---
  Macro F1:          0.4924
  Balanced Accuracy: 0.5520
  Preictal      P=0.088  R=0.305  F1=0.136  (support=105, predicted=364)
  Ictal         P=0.477  R=0.512  F1=0.494  (support=41, predicted=44)
  Interictal    P=0.911  R=0.724  F1=0.807  (support=1462, predicted=1162)
  Postictal     P=0.442  R=0.667  F1=0.532  (support=75, predicted=113)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
