============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6504 (epoch 40)

--- Validation ---
  Macro F1:          0.6504
  Balanced Accuracy: 0.6393
  Preictal      P=0.210  R=0.328  F1=0.256  (support=67, predicted=105)
  Ictal         P=0.615  R=0.640  F1=0.627  (support=25, predicted=26)
  Interictal    P=0.957  R=0.945  F1=0.951  (support=1589, predicted=1569)
  Postictal     P=0.950  R=0.644  F1=0.768  (support=59, predicted=40)

--- Test ---
  Macro F1:          0.5481
  Balanced Accuracy: 0.6280
  Preictal      P=0.400  R=0.746  F1=0.521  (support=67, predicted=125)
  Ictal         P=0.568  R=0.677  F1=0.618  (support=31, predicted=37)
  Interictal    P=0.952  R=0.871  F1=0.910  (support=1573, predicted=1439)
  Postictal     P=0.108  R=0.217  F1=0.144  (support=69, predicted=139)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
