============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5384 (epoch 35)

--- Validation ---
  Macro F1:          0.5384
  Balanced Accuracy: 0.5946
  Preictal      P=0.171  R=0.632  F1=0.270  (support=68, predicted=251)
  Ictal         P=0.679  R=0.655  F1=0.667  (support=29, predicted=28)
  Interictal    P=0.940  R=0.851  F1=0.893  (support=1508, predicted=1365)
  Postictal     P=0.500  R=0.240  F1=0.324  (support=75, predicted=36)

--- Test ---
  Macro F1:          0.4852
  Balanced Accuracy: 0.5900
  Preictal      P=0.065  R=0.328  F1=0.109  (support=67, predicted=336)
  Ictal         P=0.442  R=0.561  F1=0.495  (support=41, predicted=52)
  Interictal    P=0.941  R=0.724  F1=0.818  (support=1500, predicted=1154)
  Postictal     P=0.397  R=0.747  F1=0.519  (support=75, predicted=141)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 35 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
