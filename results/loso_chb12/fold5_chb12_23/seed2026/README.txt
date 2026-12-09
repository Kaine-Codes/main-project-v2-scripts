============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2141 (epoch 50)

--- Validation ---
  Macro F1:          0.2141
  Balanced Accuracy: 0.2152
  Preictal      P=0.000  R=0.000  F1=0.000  (support=87, predicted=58)
  Ictal         P=0.091  R=0.048  F1=0.062  (support=21, predicted=11)
  Interictal    P=0.764  R=0.800  F1=0.781  (support=659, predicted=690)
  Postictal     P=0.012  R=0.013  F1=0.013  (support=75, predicted=83)

--- Test ---
  Macro F1:          0.2359
  Balanced Accuracy: 0.2239
  Preictal      P=0.006  R=0.100  F1=0.011  (support=10, predicted=173)
  Ictal         P=0.455  R=0.114  F1=0.182  (support=44, predicted=11)
  Interictal    P=0.835  R=0.682  F1=0.751  (support=711, predicted=581)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=75)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
