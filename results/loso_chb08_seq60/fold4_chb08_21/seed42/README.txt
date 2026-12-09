============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5162 (epoch 41)

--- Validation ---
  Macro F1:          0.5162
  Balanced Accuracy: 0.6077
  Preictal      P=0.134  R=0.765  F1=0.228  (support=68, predicted=389)
  Ictal         P=0.704  R=0.655  F1=0.679  (support=29, predicted=27)
  Interictal    P=0.942  R=0.771  F1=0.848  (support=1568, predicted=1283)
  Postictal     P=0.439  R=0.240  F1=0.310  (support=75, predicted=41)

--- Test ---
  Macro F1:          0.4714
  Balanced Accuracy: 0.5332
  Preictal      P=0.028  R=0.194  F1=0.048  (support=67, predicted=470)
  Ictal         P=0.585  R=0.585  F1=0.585  (support=41, predicted=41)
  Interictal    P=0.925  R=0.647  F1=0.761  (support=1560, predicted=1091)
  Postictal     P=0.376  R=0.707  F1=0.491  (support=75, predicted=141)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
