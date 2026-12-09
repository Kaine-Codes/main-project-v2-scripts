============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3832 (epoch 17)

--- Validation ---
  Macro F1:          0.3832
  Balanced Accuracy: 0.4232
  Preictal      P=0.056  R=0.294  F1=0.094  (support=68, predicted=359)
  Ictal         P=0.143  R=0.111  F1=0.125  (support=9, predicted=7)
  Interictal    P=0.943  R=0.716  F1=0.814  (support=1219, predicted=926)
  Postictal     P=0.444  R=0.571  F1=0.500  (support=14, predicted=18)

--- Test ---
  Macro F1:          0.4028
  Balanced Accuracy: 0.4918
  Preictal      P=0.048  R=0.192  F1=0.077  (support=26, predicted=104)
  Ictal         P=0.333  R=0.111  F1=0.167  (support=9, predicted=3)
  Interictal    P=0.985  R=0.931  F1=0.957  (support=3430, predicted=3240)
  Postictal     P=0.285  R=0.733  F1=0.410  (support=75, predicted=193)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 17 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
