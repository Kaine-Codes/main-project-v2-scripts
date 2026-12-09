============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4611 (epoch 27)

--- Validation ---
  Macro F1:          0.4611
  Balanced Accuracy: 0.7178
  Preictal      P=0.078  R=0.701  F1=0.141  (support=67, predicted=601)
  Ictal         P=0.180  R=0.474  F1=0.261  (support=19, predicted=50)
  Interictal    P=0.987  R=0.723  F1=0.834  (support=2449, predicted=1794)
  Postictal     P=0.442  R=0.973  F1=0.608  (support=75, predicted=165)

--- Test ---
  Macro F1:          0.4926
  Balanced Accuracy: 0.6185
  Preictal      P=0.064  R=0.403  F1=0.111  (support=67, predicted=421)
  Ictal         P=0.455  R=0.294  F1=0.357  (support=17, predicted=11)
  Interictal    P=0.976  R=0.804  F1=0.881  (support=2454, predicted=2021)
  Postictal     P=0.456  R=0.973  F1=0.621  (support=75, predicted=160)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 27 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
