============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3380 (epoch 4)

--- Validation ---
  Macro F1:          0.3380
  Balanced Accuracy: 0.3478
  Preictal      P=0.265  R=0.456  F1=0.335  (support=68, predicted=117)
  Ictal         P=0.500  R=0.083  F1=0.143  (support=12, predicted=2)
  Interictal    P=0.881  R=0.839  F1=0.859  (support=539, predicted=513)
  Postictal     P=0.016  R=0.013  F1=0.015  (support=75, predicted=62)

--- Test ---
  Macro F1:          0.3900
  Balanced Accuracy: 0.4648
  Preictal      P=0.197  R=0.865  F1=0.321  (support=52, predicted=228)
  Ictal         P=0.727  R=0.308  F1=0.432  (support=26, predicted=11)
  Interictal    P=0.991  R=0.633  F1=0.772  (support=689, predicted=440)
  Postictal     P=0.025  R=0.053  F1=0.034  (support=75, predicted=163)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 4 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
