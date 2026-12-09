============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4884 (epoch 42)

--- Validation ---
  Macro F1:          0.4884
  Balanced Accuracy: 0.7185
  Preictal      P=0.066  R=0.642  F1=0.119  (support=67, predicted=656)
  Ictal         P=0.312  R=0.526  F1=0.392  (support=19, predicted=32)
  Interictal    P=0.985  R=0.706  F1=0.823  (support=2449, predicted=1755)
  Postictal     P=0.449  R=1.000  F1=0.620  (support=75, predicted=167)

--- Test ---
  Macro F1:          0.5331
  Balanced Accuracy: 0.6570
  Preictal      P=0.061  R=0.343  F1=0.104  (support=67, predicted=375)
  Ictal         P=0.500  R=0.529  F1=0.514  (support=17, predicted=18)
  Interictal    P=0.974  R=0.822  F1=0.892  (support=2454, predicted=2070)
  Postictal     P=0.467  R=0.933  F1=0.622  (support=75, predicted=150)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
