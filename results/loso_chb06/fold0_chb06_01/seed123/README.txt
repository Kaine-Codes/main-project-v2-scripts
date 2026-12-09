============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3157 (epoch 27)

--- Validation ---
  Macro F1:          0.3157
  Balanced Accuracy: 0.3288
  Preictal      P=0.017  R=0.169  F1=0.031  (support=71, predicted=711)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=20, predicted=0)
  Interictal    P=0.961  R=0.846  F1=0.900  (support=4927, predicted=4336)
  Postictal     P=0.372  R=0.300  F1=0.332  (support=150, predicted=121)

--- Test ---
  Macro F1:          0.3948
  Balanced Accuracy: 0.4147
  Preictal      P=0.025  R=0.017  F1=0.020  (support=235, predicted=163)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=28, predicted=0)
  Interictal    P=0.936  R=0.944  F1=0.940  (support=4826, predicted=4869)
  Postictal     P=0.557  R=0.698  F1=0.619  (support=225, predicted=282)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 27 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
