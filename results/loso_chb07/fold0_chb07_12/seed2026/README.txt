============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3392 (epoch 47)

--- Validation ---
  Macro F1:          0.3392
  Balanced Accuracy: 0.4936
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=127)
  Ictal         P=0.312  R=0.263  F1=0.286  (support=19, predicted=16)
  Interictal    P=0.989  R=0.921  F1=0.954  (support=7939, predicted=7391)
  Postictal     P=0.064  R=0.791  F1=0.118  (support=43, predicted=535)

--- Test ---
  Macro F1:          0.2739
  Balanced Accuracy: 0.4056
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=605)
  Ictal         P=0.039  R=0.389  F1=0.071  (support=18, predicted=178)
  Interictal    P=0.988  R=0.887  F1=0.935  (support=11047, predicted=9918)
  Postictal     P=0.051  R=0.347  F1=0.090  (support=75, predicted=506)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
