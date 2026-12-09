============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4976 (epoch 46)

--- Validation ---
  Macro F1:          0.4976
  Balanced Accuracy: 0.5525
  Preictal      P=0.067  R=0.086  F1=0.075  (support=105, predicted=135)
  Ictal         P=0.500  R=0.267  F1=0.348  (support=15, predicted=8)
  Interictal    P=0.966  R=0.938  F1=0.952  (support=3288, predicted=3191)
  Postictal     P=0.463  R=0.920  F1=0.616  (support=75, predicted=149)

--- Test ---
  Macro F1:          0.3569
  Balanced Accuracy: 0.5902
  Preictal      P=0.034  R=0.029  F1=0.031  (support=105, predicted=89)
  Ictal         P=0.308  R=0.500  F1=0.381  (support=16, predicted=26)
  Interictal    P=0.962  R=0.832  F1=0.892  (support=3329, predicted=2880)
  Postictal     P=0.066  R=1.000  F1=0.123  (support=32, predicted=487)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
