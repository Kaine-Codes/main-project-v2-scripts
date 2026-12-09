============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3911 (epoch 45)

--- Validation ---
  Macro F1:          0.3911
  Balanced Accuracy: 0.6485
  Preictal      P=0.092  R=0.235  F1=0.132  (support=68, predicted=174)
  Ictal         P=0.190  R=0.632  F1=0.293  (support=19, predicted=63)
  Interictal    P=0.993  R=0.936  F1=0.964  (support=7939, predicted=7488)
  Postictal     P=0.099  R=0.791  F1=0.176  (support=43, predicted=344)

--- Test ---
  Macro F1:          0.2866
  Balanced Accuracy: 0.4456
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=613)
  Ictal         P=0.039  R=0.500  F1=0.072  (support=18, predicted=231)
  Interictal    P=0.989  R=0.896  F1=0.940  (support=11047, predicted=10006)
  Postictal     P=0.081  R=0.387  F1=0.134  (support=75, predicted=357)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
