============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4066 (epoch 20)

--- Validation ---
  Macro F1:          0.4066
  Balanced Accuracy: 0.3977
  Preictal      P=0.048  R=0.118  F1=0.068  (support=68, predicted=168)
  Ictal         P=0.200  R=0.111  F1=0.143  (support=9, predicted=5)
  Interictal    P=0.935  R=0.862  F1=0.897  (support=1219, predicted=1124)
  Postictal     P=0.538  R=0.500  F1=0.519  (support=14, predicted=13)

--- Test ---
  Macro F1:          0.3660
  Balanced Accuracy: 0.4801
  Preictal      P=0.000  R=0.000  F1=0.000  (support=26, predicted=35)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=0)
  Interictal    P=0.989  R=0.947  F1=0.968  (support=3430, predicted=3286)
  Postictal     P=0.333  R=0.973  F1=0.497  (support=75, predicted=219)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
