============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6919 (epoch 48)

--- Validation ---
  Macro F1:          0.6919
  Balanced Accuracy: 0.6753
  Preictal      P=0.259  R=0.418  F1=0.320  (support=67, predicted=108)
  Ictal         P=0.727  R=0.640  F1=0.681  (support=25, predicted=22)
  Interictal    P=0.962  R=0.948  F1=0.955  (support=1529, predicted=1508)
  Postictal     P=0.976  R=0.695  F1=0.812  (support=59, predicted=42)

--- Test ---
  Macro F1:          0.6186
  Balanced Accuracy: 0.6327
  Preictal      P=0.553  R=0.627  F1=0.587  (support=67, predicted=76)
  Ictal         P=0.710  R=0.710  F1=0.710  (support=31, predicted=31)
  Interictal    P=0.948  R=0.933  F1=0.940  (support=1513, predicted=1490)
  Postictal     P=0.217  R=0.261  F1=0.237  (support=69, predicted=83)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
