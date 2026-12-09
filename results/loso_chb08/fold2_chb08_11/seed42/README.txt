============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5851 (epoch 13)

--- Validation ---
  Macro F1:          0.5851
  Balanced Accuracy: 0.6402
  Preictal      P=0.123  R=0.254  F1=0.166  (support=67, predicted=138)
  Ictal         P=0.818  R=0.643  F1=0.720  (support=28, predicted=22)
  Interictal    P=0.948  R=0.864  F1=0.904  (support=1510, predicted=1377)
  Postictal     P=0.420  R=0.800  F1=0.550  (support=75, predicted=143)

--- Test ---
  Macro F1:          0.5517
  Balanced Accuracy: 0.5485
  Preictal      P=0.194  R=0.104  F1=0.136  (support=67, predicted=36)
  Ictal         P=0.667  R=0.640  F1=0.653  (support=25, predicted=24)
  Interictal    P=0.942  R=0.958  F1=0.950  (support=1529, predicted=1555)
  Postictal     P=0.446  R=0.492  F1=0.468  (support=59, predicted=65)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 13 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
