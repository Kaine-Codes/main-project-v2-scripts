============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5420 (epoch 47)

--- Validation ---
  Macro F1:          0.5420
  Balanced Accuracy: 0.6359
  Preictal      P=0.061  R=0.224  F1=0.096  (support=67, predicted=245)
  Ictal         P=0.742  R=0.561  F1=0.639  (support=41, predicted=31)
  Interictal    P=0.952  R=0.785  F1=0.861  (support=1560, predicted=1287)
  Postictal     P=0.406  R=0.973  F1=0.573  (support=75, predicted=180)

--- Test ---
  Macro F1:          0.5841
  Balanced Accuracy: 0.6764
  Preictal      P=0.136  R=0.254  F1=0.177  (support=67, predicted=125)
  Ictal         P=0.944  R=0.607  F1=0.739  (support=28, predicted=18)
  Interictal    P=0.957  R=0.845  F1=0.897  (support=1570, predicted=1385)
  Postictal     P=0.354  R=1.000  F1=0.523  (support=75, predicted=212)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
