============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5191 (epoch 44)

--- Validation ---
  Macro F1:          0.5191
  Balanced Accuracy: 0.5425
  Preictal      P=0.316  R=0.618  F1=0.418  (support=68, predicted=133)
  Ictal         P=0.800  R=0.286  F1=0.421  (support=14, predicted=5)
  Interictal    P=0.964  R=0.933  F1=0.948  (support=2453, predicted=2374)
  Postictal     P=0.255  R=0.333  F1=0.289  (support=75, predicted=98)

--- Test ---
  Macro F1:          0.4712
  Balanced Accuracy: 0.8017
  Preictal      P=0.099  R=0.985  F1=0.180  (support=67, predicted=668)
  Ictal         P=0.238  R=0.526  F1=0.328  (support=19, predicted=42)
  Interictal    P=0.998  R=0.695  F1=0.820  (support=2449, predicted=1706)
  Postictal     P=0.387  R=1.000  F1=0.558  (support=75, predicted=194)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
