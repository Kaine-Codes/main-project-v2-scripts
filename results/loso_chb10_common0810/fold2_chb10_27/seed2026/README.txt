============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3761 (epoch 15)

--- Validation ---
  Macro F1:          0.3761
  Balanced Accuracy: 0.3264
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=122)
  Ictal         P=1.000  R=0.214  F1=0.353  (support=14, predicted=3)
  Interictal    P=0.957  R=0.958  F1=0.957  (support=3325, predicted=3329)
  Postictal     P=0.357  R=0.133  F1=0.194  (support=75, predicted=28)

--- Test ---
  Macro F1:          0.5239
  Balanced Accuracy: 0.7008
  Preictal      P=0.196  R=0.765  F1=0.312  (support=68, predicted=265)
  Ictal         P=0.875  R=0.467  F1=0.609  (support=15, predicted=8)
  Interictal    P=0.987  R=0.852  F1=0.914  (support=3325, predicted=2870)
  Postictal     P=0.159  R=0.720  F1=0.260  (support=75, predicted=340)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 15 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
