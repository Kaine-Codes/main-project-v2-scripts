============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5090 (epoch 47)

--- Validation ---
  Macro F1:          0.5090
  Balanced Accuracy: 0.6189
  Preictal      P=0.184  R=0.868  F1=0.303  (support=68, predicted=321)
  Ictal         P=0.577  R=0.517  F1=0.545  (support=29, predicted=26)
  Interictal    P=0.953  R=0.811  F1=0.876  (support=1568, predicted=1333)
  Postictal     P=0.350  R=0.280  F1=0.311  (support=75, predicted=60)

--- Test ---
  Macro F1:          0.4924
  Balanced Accuracy: 0.5051
  Preictal      P=0.003  R=0.015  F1=0.006  (support=67, predicted=290)
  Ictal         P=0.706  R=0.585  F1=0.640  (support=41, predicted=34)
  Interictal    P=0.926  R=0.767  F1=0.839  (support=1560, predicted=1292)
  Postictal     P=0.386  R=0.653  F1=0.485  (support=75, predicted=127)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
