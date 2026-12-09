============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5834 (epoch 50)

--- Validation ---
  Macro F1:          0.5834
  Balanced Accuracy: 0.6606
  Preictal      P=0.202  R=0.410  F1=0.270  (support=105, predicted=213)
  Ictal         P=0.833  R=0.333  F1=0.476  (support=15, predicted=6)
  Interictal    P=0.979  R=0.926  F1=0.952  (support=3288, predicted=3109)
  Postictal     P=0.471  R=0.973  F1=0.635  (support=75, predicted=155)

--- Test ---
  Macro F1:          0.3996
  Balanced Accuracy: 0.6278
  Preictal      P=0.093  R=0.143  F1=0.112  (support=105, predicted=162)
  Ictal         P=0.308  R=0.500  F1=0.381  (support=16, predicted=26)
  Interictal    P=0.967  R=0.868  F1=0.915  (support=3329, predicted=2989)
  Postictal     P=0.105  R=1.000  F1=0.190  (support=32, predicted=305)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
