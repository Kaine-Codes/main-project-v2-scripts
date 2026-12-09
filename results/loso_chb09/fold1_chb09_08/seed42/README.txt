============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3257 (epoch 24)

--- Validation ---
  Macro F1:          0.3257
  Balanced Accuracy: 0.5514
  Preictal      P=0.007  R=0.030  F1=0.012  (support=67, predicted=272)
  Ictal         P=0.333  R=0.438  F1=0.378  (support=16, predicted=21)
  Interictal    P=0.997  R=0.762  F1=0.864  (support=7634, predicted=5834)
  Postictal     P=0.025  R=0.976  F1=0.049  (support=42, predicted=1632)

--- Test ---
  Macro F1:          0.4538
  Balanced Accuracy: 0.5897
  Preictal      P=0.028  R=0.074  F1=0.041  (support=135, predicted=356)
  Ictal         P=0.783  R=0.529  F1=0.632  (support=34, predicted=23)
  Interictal    P=0.983  R=0.875  F1=0.926  (support=10302, predicted=9175)
  Postictal     P=0.124  R=0.880  F1=0.217  (support=150, predicted=1067)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 24 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
