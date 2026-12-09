============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4625 (epoch 11)

--- Validation ---
  Macro F1:          0.4625
  Balanced Accuracy: 0.4544
  Preictal      P=0.216  R=0.441  F1=0.290  (support=68, predicted=139)
  Ictal         P=1.000  R=0.429  F1=0.600  (support=14, predicted=6)
  Interictal    P=0.950  R=0.921  F1=0.935  (support=2453, predicted=2379)
  Postictal     P=0.023  R=0.027  F1=0.025  (support=75, predicted=86)

--- Test ---
  Macro F1:          0.5010
  Balanced Accuracy: 0.7803
  Preictal      P=0.079  R=0.940  F1=0.145  (support=67, predicted=801)
  Ictal         P=0.423  R=0.579  F1=0.489  (support=19, predicted=26)
  Interictal    P=0.995  R=0.655  F1=0.790  (support=2449, predicted=1613)
  Postictal     P=0.418  R=0.947  F1=0.580  (support=75, predicted=170)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 11 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
