============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4592 (epoch 32)

--- Validation ---
  Macro F1:          0.4592
  Balanced Accuracy: 0.4199
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=91)
  Ictal         P=1.000  R=0.500  F1=0.667  (support=14, predicted=7)
  Interictal    P=0.960  R=0.953  F1=0.956  (support=3325, predicted=3300)
  Postictal     P=0.202  R=0.227  F1=0.214  (support=75, predicted=84)

--- Test ---
  Macro F1:          0.4320
  Balanced Accuracy: 0.6439
  Preictal      P=0.075  R=0.456  F1=0.129  (support=68, predicted=411)
  Ictal         P=0.333  R=0.333  F1=0.333  (support=15, predicted=15)
  Interictal    P=0.986  R=0.813  F1=0.891  (support=3325, predicted=2742)
  Postictal     P=0.232  R=0.973  F1=0.374  (support=75, predicted=315)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 32 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
