============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5291 (epoch 44)

--- Validation ---
  Macro F1:          0.5291
  Balanced Accuracy: 0.5416
  Preictal      P=0.112  R=0.176  F1=0.137  (support=68, predicted=107)
  Ictal         P=0.654  R=0.586  F1=0.618  (support=29, predicted=26)
  Interictal    P=0.932  R=0.897  F1=0.914  (support=1508, predicted=1452)
  Postictal     P=0.400  R=0.507  F1=0.447  (support=75, predicted=95)

--- Test ---
  Macro F1:          0.5072
  Balanced Accuracy: 0.5307
  Preictal      P=0.018  R=0.045  F1=0.025  (support=67, predicted=171)
  Ictal         P=0.518  R=0.707  F1=0.598  (support=41, predicted=56)
  Interictal    P=0.924  R=0.851  F1=0.886  (support=1500, predicted=1381)
  Postictal     P=0.520  R=0.520  F1=0.520  (support=75, predicted=75)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
