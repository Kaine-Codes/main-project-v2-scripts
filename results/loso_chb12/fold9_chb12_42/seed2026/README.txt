============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5228 (epoch 44)

--- Validation ---
  Macro F1:          0.5228
  Balanced Accuracy: 0.5394
  Preictal      P=0.386  R=0.437  F1=0.410  (support=135, predicted=153)
  Ictal         P=0.484  R=0.577  F1=0.526  (support=26, predicted=31)
  Interictal    P=0.967  R=0.946  F1=0.956  (support=1019, predicted=997)
  Postictal     P=0.200  R=0.198  F1=0.199  (support=81, predicted=80)

--- Test ---
  Macro F1:          0.4374
  Balanced Accuracy: 0.4141
  Preictal      P=0.783  R=0.430  F1=0.555  (support=193, predicted=106)
  Ictal         P=0.778  R=0.246  F1=0.373  (support=57, predicted=18)
  Interictal    P=0.706  R=0.981  F1=0.821  (support=515, predicted=715)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=1)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
