============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6556 (epoch 45)

--- Validation ---
  Macro F1:          0.6556
  Balanced Accuracy: 0.6801
  Preictal      P=0.245  R=0.373  F1=0.296  (support=67, predicted=102)
  Ictal         P=0.586  R=0.680  F1=0.630  (support=25, predicted=29)
  Interictal    P=0.960  R=0.938  F1=0.949  (support=1589, predicted=1553)
  Postictal     P=0.768  R=0.729  F1=0.748  (support=59, predicted=56)

--- Test ---
  Macro F1:          0.5123
  Balanced Accuracy: 0.5964
  Preictal      P=0.551  R=0.403  F1=0.466  (support=67, predicted=49)
  Ictal         P=0.261  R=0.742  F1=0.387  (support=31, predicted=88)
  Interictal    P=0.968  R=0.922  F1=0.944  (support=1573, predicted=1498)
  Postictal     P=0.210  R=0.319  F1=0.253  (support=69, predicted=105)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
