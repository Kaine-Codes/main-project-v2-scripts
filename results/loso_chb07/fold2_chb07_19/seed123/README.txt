============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3502 (epoch 37)

--- Validation ---
  Macro F1:          0.3502
  Balanced Accuracy: 0.4956
  Preictal      P=0.005  R=0.015  F1=0.007  (support=67, predicted=202)
  Ictal         P=0.006  R=0.444  F1=0.012  (support=18, predicted=1304)
  Interictal    P=0.990  R=0.857  F1=0.918  (support=11047, predicted=9560)
  Postictal     P=0.355  R=0.667  F1=0.463  (support=75, predicted=141)

--- Test ---
  Macro F1:          0.3219
  Balanced Accuracy: 0.4993
  Preictal      P=0.018  R=0.015  F1=0.016  (support=67, predicted=56)
  Ictal         P=0.020  R=0.400  F1=0.038  (support=25, predicted=501)
  Interictal    P=0.989  R=0.925  F1=0.956  (support=10165, predicted=9500)
  Postictal     P=0.176  R=0.658  F1=0.277  (support=73, predicted=273)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 37 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
