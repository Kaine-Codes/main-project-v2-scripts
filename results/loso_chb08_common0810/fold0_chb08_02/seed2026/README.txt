============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4970 (epoch 41)

--- Validation ---
  Macro F1:          0.4970
  Balanced Accuracy: 0.6520
  Preictal      P=0.308  R=0.537  F1=0.391  (support=67, predicted=117)
  Ictal         P=0.273  R=0.871  F1=0.415  (support=31, predicted=99)
  Interictal    P=0.981  R=0.881  F1=0.928  (support=1513, predicted=1359)
  Postictal     P=0.210  R=0.319  F1=0.253  (support=69, predicted=105)

--- Test ---
  Macro F1:          0.5109
  Balanced Accuracy: 0.6561
  Preictal      P=0.116  R=0.265  F1=0.161  (support=68, predicted=155)
  Ictal         P=0.613  R=0.655  F1=0.633  (support=29, predicted=31)
  Interictal    P=0.958  R=0.771  F1=0.855  (support=1508, predicted=1214)
  Postictal     P=0.250  R=0.933  F1=0.394  (support=75, predicted=280)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
