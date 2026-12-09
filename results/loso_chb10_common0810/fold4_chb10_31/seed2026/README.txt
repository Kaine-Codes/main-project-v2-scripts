============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3763 (epoch 3)

--- Validation ---
  Macro F1:          0.3763
  Balanced Accuracy: 0.5713
  Preictal      P=0.046  R=0.493  F1=0.084  (support=67, predicted=715)
  Ictal         P=0.583  R=0.368  F1=0.452  (support=19, predicted=12)
  Interictal    P=0.964  R=0.571  F1=0.717  (support=2449, predicted=1450)
  Postictal     P=0.148  R=0.853  F1=0.252  (support=75, predicted=433)

--- Test ---
  Macro F1:          0.4014
  Balanced Accuracy: 0.5501
  Preictal      P=0.043  R=0.313  F1=0.076  (support=67, predicted=489)
  Ictal         P=0.857  R=0.353  F1=0.500  (support=17, predicted=7)
  Interictal    P=0.963  R=0.654  F1=0.779  (support=2454, predicted=1666)
  Postictal     P=0.146  R=0.880  F1=0.251  (support=75, predicted=451)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 3 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
