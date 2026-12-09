============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3524 (epoch 48)

--- Validation ---
  Macro F1:          0.3524
  Balanced Accuracy: 0.6113
  Preictal      P=0.051  R=0.493  F1=0.092  (support=67, predicted=649)
  Ictal         P=0.196  R=0.526  F1=0.286  (support=19, predicted=51)
  Interictal    P=0.968  R=0.613  F1=0.750  (support=2449, predicted=1551)
  Postictal     P=0.170  R=0.813  F1=0.281  (support=75, predicted=359)

--- Test ---
  Macro F1:          0.5457
  Balanced Accuracy: 0.6192
  Preictal      P=0.201  R=0.597  F1=0.301  (support=67, predicted=199)
  Ictal         P=0.889  R=0.471  F1=0.615  (support=17, predicted=9)
  Interictal    P=0.970  R=0.889  F1=0.928  (support=2454, predicted=2250)
  Postictal     P=0.252  R=0.520  F1=0.339  (support=75, predicted=155)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
