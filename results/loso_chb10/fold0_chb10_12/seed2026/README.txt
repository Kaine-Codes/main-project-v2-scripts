============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3913 (epoch 31)

--- Validation ---
  Macro F1:          0.3913
  Balanced Accuracy: 0.6014
  Preictal      P=0.045  R=0.090  F1=0.060  (support=67, predicted=132)
  Ictal         P=0.421  R=0.500  F1=0.457  (support=16, predicted=19)
  Interictal    P=0.976  R=0.847  F1=0.907  (support=3367, predicted=2922)
  Postictal     P=0.076  R=0.969  F1=0.141  (support=32, predicted=409)

--- Test ---
  Macro F1:          0.3422
  Balanced Accuracy: 0.3320
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=91)
  Ictal         P=0.667  R=0.167  F1=0.267  (support=12, predicted=3)
  Interictal    P=0.958  R=0.935  F1=0.946  (support=3329, predicted=3246)
  Postictal     P=0.119  R=0.227  F1=0.156  (support=75, predicted=143)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 31 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
