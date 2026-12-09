============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3616 (epoch 29)

--- Validation ---
  Macro F1:          0.3616
  Balanced Accuracy: 0.5930
  Preictal      P=0.005  R=0.338  F1=0.010  (support=68, predicted=4627)
  Ictal         P=0.071  R=0.467  F1=0.124  (support=15, predicted=98)
  Interictal    P=0.992  R=0.580  F1=0.732  (support=11437, predicted=6690)
  Postictal     P=0.411  R=0.987  F1=0.580  (support=75, predicted=180)

--- Test ---
  Macro F1:          0.4864
  Balanced Accuracy: 0.5921
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=44)
  Ictal         P=1.000  R=0.438  F1=0.609  (support=16, predicted=7)
  Interictal    P=0.993  R=0.979  F1=0.986  (support=7634, predicted=7522)
  Postictal     P=0.215  R=0.952  F1=0.351  (support=42, predicted=186)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 29 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
