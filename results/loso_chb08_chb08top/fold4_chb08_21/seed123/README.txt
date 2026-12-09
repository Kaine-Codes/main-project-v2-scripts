============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5174 (epoch 40)

--- Validation ---
  Macro F1:          0.5174
  Balanced Accuracy: 0.6111
  Preictal      P=0.210  R=0.838  F1=0.336  (support=68, predicted=271)
  Ictal         P=0.714  R=0.517  F1=0.600  (support=29, predicted=21)
  Interictal    P=0.951  R=0.822  F1=0.882  (support=1508, predicted=1304)
  Postictal     P=0.238  R=0.267  F1=0.252  (support=75, predicted=84)

--- Test ---
  Macro F1:          0.4457
  Balanced Accuracy: 0.5147
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=189)
  Ictal         P=0.438  R=0.512  F1=0.472  (support=41, predicted=48)
  Interictal    P=0.927  R=0.787  F1=0.851  (support=1500, predicted=1273)
  Postictal     P=0.329  R=0.760  F1=0.460  (support=75, predicted=173)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
