============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4239 (epoch 42)

--- Validation ---
  Macro F1:          0.4239
  Balanced Accuracy: 0.6738
  Preictal      P=0.108  R=0.328  F1=0.162  (support=67, predicted=204)
  Ictal         P=0.348  R=0.500  F1=0.410  (support=16, predicted=23)
  Interictal    P=0.982  R=0.867  F1=0.921  (support=3367, predicted=2970)
  Postictal     P=0.112  R=1.000  F1=0.202  (support=32, predicted=285)

--- Test ---
  Macro F1:          0.4160
  Balanced Accuracy: 0.3852
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=85)
  Ictal         P=0.800  R=0.333  F1=0.471  (support=12, predicted=5)
  Interictal    P=0.960  R=0.954  F1=0.957  (support=3329, predicted=3307)
  Postictal     P=0.221  R=0.253  F1=0.236  (support=75, predicted=86)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
