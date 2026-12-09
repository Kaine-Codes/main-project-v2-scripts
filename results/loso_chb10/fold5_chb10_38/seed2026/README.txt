============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5190 (epoch 20)

--- Validation ---
  Macro F1:          0.5190
  Balanced Accuracy: 0.5330
  Preictal      P=0.287  R=0.515  F1=0.368  (support=68, predicted=122)
  Ictal         P=0.625  R=0.357  F1=0.455  (support=14, predicted=8)
  Interictal    P=0.962  R=0.940  F1=0.951  (support=2453, predicted=2396)
  Postictal     P=0.286  R=0.320  F1=0.302  (support=75, predicted=84)

--- Test ---
  Macro F1:          0.4743
  Balanced Accuracy: 0.7742
  Preictal      P=0.087  R=0.970  F1=0.160  (support=67, predicted=743)
  Ictal         P=0.212  R=0.579  F1=0.310  (support=19, predicted=52)
  Interictal    P=0.993  R=0.681  F1=0.808  (support=2449, predicted=1680)
  Postictal     P=0.481  R=0.867  F1=0.619  (support=75, predicted=135)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
