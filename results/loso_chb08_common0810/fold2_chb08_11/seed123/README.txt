============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5580 (epoch 15)

--- Validation ---
  Macro F1:          0.5580
  Balanced Accuracy: 0.5940
  Preictal      P=0.027  R=0.015  F1=0.019  (support=67, predicted=37)
  Ictal         P=0.655  R=0.679  F1=0.667  (support=28, predicted=29)
  Interictal    P=0.939  R=0.936  F1=0.937  (support=1510, predicted=1505)
  Postictal     P=0.514  R=0.747  F1=0.609  (support=75, predicted=109)

--- Test ---
  Macro F1:          0.5005
  Balanced Accuracy: 0.5132
  Preictal      P=0.143  R=0.045  F1=0.068  (support=67, predicted=21)
  Ictal         P=0.500  R=0.640  F1=0.561  (support=25, predicted=32)
  Interictal    P=0.935  R=0.961  F1=0.948  (support=1529, predicted=1573)
  Postictal     P=0.444  R=0.407  F1=0.425  (support=59, predicted=54)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 15 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
