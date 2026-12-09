============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4991 (epoch 49)

--- Validation ---
  Macro F1:          0.4991
  Balanced Accuracy: 0.6101
  Preictal      P=0.181  R=0.779  F1=0.294  (support=68, predicted=293)
  Ictal         P=0.500  R=0.517  F1=0.508  (support=29, predicted=30)
  Interictal    P=0.952  R=0.811  F1=0.876  (support=1568, predicted=1335)
  Postictal     P=0.305  R=0.333  F1=0.318  (support=75, predicted=82)

--- Test ---
  Macro F1:          0.4611
  Balanced Accuracy: 0.6225
  Preictal      P=0.114  R=0.507  F1=0.187  (support=67, predicted=297)
  Ictal         P=0.258  R=0.561  F1=0.354  (support=41, predicted=89)
  Interictal    P=0.952  R=0.742  F1=0.834  (support=1560, predicted=1215)
  Postictal     P=0.359  R=0.680  F1=0.470  (support=75, predicted=142)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 49 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
