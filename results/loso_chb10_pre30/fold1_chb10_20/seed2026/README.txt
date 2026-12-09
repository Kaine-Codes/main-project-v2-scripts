============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5226 (epoch 49)

--- Validation ---
  Macro F1:          0.5226
  Balanced Accuracy: 0.5655
  Preictal      P=0.103  R=0.210  F1=0.138  (support=105, predicted=214)
  Ictal         P=0.800  R=0.267  F1=0.400  (support=15, predicted=5)
  Interictal    P=0.967  R=0.919  F1=0.942  (support=3288, predicted=3126)
  Postictal     P=0.471  R=0.867  F1=0.610  (support=75, predicted=138)

--- Test ---
  Macro F1:          0.3997
  Balanced Accuracy: 0.6208
  Preictal      P=0.138  R=0.210  F1=0.167  (support=105, predicted=159)
  Ictal         P=0.267  R=0.500  F1=0.348  (support=16, predicted=30)
  Interictal    P=0.968  R=0.868  F1=0.915  (support=3329, predicted=2982)
  Postictal     P=0.093  R=0.906  F1=0.169  (support=32, predicted=311)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 49 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
