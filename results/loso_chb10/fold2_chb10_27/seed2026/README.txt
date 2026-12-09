============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4544 (epoch 37)

--- Validation ---
  Macro F1:          0.4544
  Balanced Accuracy: 0.3963
  Preictal      P=0.051  R=0.074  F1=0.060  (support=68, predicted=98)
  Ictal         P=1.000  R=0.357  F1=0.526  (support=14, predicted=5)
  Interictal    P=0.961  R=0.968  F1=0.964  (support=3325, predicted=3349)
  Postictal     P=0.467  R=0.187  F1=0.267  (support=75, predicted=30)

--- Test ---
  Macro F1:          0.4485
  Balanced Accuracy: 0.6080
  Preictal      P=0.085  R=0.353  F1=0.137  (support=68, predicted=283)
  Ictal         P=0.571  R=0.267  F1=0.364  (support=15, predicted=7)
  Interictal    P=0.980  R=0.852  F1=0.912  (support=3325, predicted=2891)
  Postictal     P=0.238  R=0.960  F1=0.382  (support=75, predicted=302)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 37 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
