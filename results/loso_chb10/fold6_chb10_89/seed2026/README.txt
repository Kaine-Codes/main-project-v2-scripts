============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3654 (epoch 26)

--- Validation ---
  Macro F1:          0.3654
  Balanced Accuracy: 0.3475
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=292)
  Ictal         P=0.500  R=0.333  F1=0.400  (support=12, predicted=8)
  Interictal    P=0.955  R=0.883  F1=0.918  (support=3329, predicted=3077)
  Postictal     P=0.123  R=0.173  F1=0.144  (support=75, predicted=106)

--- Test ---
  Macro F1:          0.3605
  Balanced Accuracy: 0.3759
  Preictal      P=0.237  R=0.206  F1=0.220  (support=68, predicted=59)
  Ictal         P=0.227  R=0.357  F1=0.278  (support=14, predicted=22)
  Interictal    P=0.947  R=0.940  F1=0.944  (support=2453, predicted=2435)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=94)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 26 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
