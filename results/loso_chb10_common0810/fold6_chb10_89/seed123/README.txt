============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2955 (epoch 45)

--- Validation ---
  Macro F1:          0.2955
  Balanced Accuracy: 0.2869
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=18)
  Ictal         P=0.273  R=0.250  F1=0.261  (support=12, predicted=11)
  Interictal    P=0.952  R=0.884  F1=0.917  (support=3329, predicted=3094)
  Postictal     P=0.003  R=0.013  F1=0.005  (support=75, predicted=360)

--- Test ---
  Macro F1:          0.4049
  Balanced Accuracy: 0.4393
  Preictal      P=0.411  R=0.647  F1=0.503  (support=68, predicted=107)
  Ictal         P=0.167  R=0.143  F1=0.154  (support=14, predicted=12)
  Interictal    P=0.958  R=0.967  F1=0.963  (support=2453, predicted=2476)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=15)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
