============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3874 (epoch 12)

--- Validation ---
  Macro F1:          0.3874
  Balanced Accuracy: 0.4150
  Preictal      P=0.613  R=0.176  F1=0.273  (support=108, predicted=31)
  Ictal         P=0.588  R=0.435  F1=0.500  (support=23, predicted=17)
  Interictal    P=1.000  R=0.634  F1=0.776  (support=711, predicted=451)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=0, predicted=343)

--- Test ---
  Macro F1:          0.4283
  Balanced Accuracy: 0.4374
  Preictal      P=0.458  R=0.295  F1=0.359  (support=183, predicted=118)
  Ictal         P=0.357  R=0.250  F1=0.294  (support=40, predicted=28)
  Interictal    P=0.895  R=0.804  F1=0.847  (support=542, predicted=487)
  Postictal     P=0.145  R=0.400  F1=0.213  (support=75, predicted=207)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 12 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
