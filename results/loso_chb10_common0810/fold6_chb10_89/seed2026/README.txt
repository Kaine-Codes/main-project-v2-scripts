============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3203 (epoch 10)

--- Validation ---
  Macro F1:          0.3203
  Balanced Accuracy: 0.2922
  Preictal      P=0.012  R=0.030  F1=0.017  (support=67, predicted=172)
  Ictal         P=0.600  R=0.250  F1=0.353  (support=12, predicted=5)
  Interictal    P=0.951  R=0.849  F1=0.897  (support=3329, predicted=2972)
  Postictal     P=0.009  R=0.040  F1=0.015  (support=75, predicted=334)

--- Test ---
  Macro F1:          0.3396
  Balanced Accuracy: 0.4066
  Preictal      P=0.205  R=0.368  F1=0.263  (support=68, predicted=122)
  Ictal         P=0.111  R=0.357  F1=0.169  (support=14, predicted=45)
  Interictal    P=0.956  R=0.862  F1=0.906  (support=2453, predicted=2212)
  Postictal     P=0.013  R=0.040  F1=0.020  (support=75, predicted=231)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
