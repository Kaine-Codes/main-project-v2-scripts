============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4477 (epoch 32)

--- Validation ---
  Macro F1:          0.4477
  Balanced Accuracy: 0.5226
  Preictal      P=0.324  R=0.676  F1=0.438  (support=68, predicted=142)
  Ictal         P=0.217  R=0.357  F1=0.270  (support=14, predicted=23)
  Interictal    P=0.964  R=0.937  F1=0.950  (support=2453, predicted=2384)
  Postictal     P=0.148  R=0.120  F1=0.132  (support=75, predicted=61)

--- Test ---
  Macro F1:          0.4331
  Balanced Accuracy: 0.7855
  Preictal      P=0.118  R=0.925  F1=0.209  (support=67, predicted=525)
  Ictal         P=0.222  R=0.526  F1=0.312  (support=19, predicted=45)
  Interictal    P=0.995  R=0.704  F1=0.824  (support=2449, predicted=1732)
  Postictal     P=0.240  R=0.987  F1=0.386  (support=75, predicted=308)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 32 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
