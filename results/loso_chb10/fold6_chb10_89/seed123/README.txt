============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3401 (epoch 50)

--- Validation ---
  Macro F1:          0.3401
  Balanced Accuracy: 0.3228
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=101)
  Ictal         P=0.429  R=0.250  F1=0.316  (support=12, predicted=7)
  Interictal    P=0.956  R=0.948  F1=0.952  (support=3329, predicted=3299)
  Postictal     P=0.092  R=0.093  F1=0.093  (support=75, predicted=76)

--- Test ---
  Macro F1:          0.4860
  Balanced Accuracy: 0.4406
  Preictal      P=0.636  R=0.515  F1=0.569  (support=68, predicted=55)
  Ictal         P=1.000  R=0.214  F1=0.353  (support=14, predicted=3)
  Interictal    P=0.954  R=0.954  F1=0.954  (support=2453, predicted=2451)
  Postictal     P=0.059  R=0.080  F1=0.068  (support=75, predicted=101)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
