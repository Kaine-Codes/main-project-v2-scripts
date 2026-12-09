============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4281 (epoch 50)

--- Validation ---
  Macro F1:          0.4281
  Balanced Accuracy: 0.4427
  Preictal      P=0.075  R=0.149  F1=0.100  (support=67, predicted=133)
  Ictal         P=0.647  R=0.710  F1=0.677  (support=31, predicted=34)
  Interictal    P=0.941  R=0.868  F1=0.903  (support=1513, predicted=1397)
  Postictal     P=0.026  R=0.043  F1=0.032  (support=69, predicted=116)

--- Test ---
  Macro F1:          0.5176
  Balanced Accuracy: 0.5547
  Preictal      P=0.031  R=0.074  F1=0.043  (support=68, predicted=163)
  Ictal         P=0.667  R=0.690  F1=0.678  (support=29, predicted=30)
  Interictal    P=0.931  R=0.842  F1=0.884  (support=1508, predicted=1364)
  Postictal     P=0.374  R=0.613  F1=0.465  (support=75, predicted=123)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
