============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3536 (epoch 21)

--- Validation ---
  Macro F1:          0.3536
  Balanced Accuracy: 0.4005
  Preictal      P=0.105  R=0.324  F1=0.158  (support=71, predicted=220)
  Ictal         P=0.037  R=0.050  F1=0.043  (support=20, predicted=27)
  Interictal    P=0.966  R=0.928  F1=0.947  (support=4927, predicted=4734)
  Postictal     P=0.241  R=0.300  F1=0.267  (support=150, predicted=187)

--- Test ---
  Macro F1:          0.4021
  Balanced Accuracy: 0.4579
  Preictal      P=0.061  R=0.017  F1=0.027  (support=235, predicted=66)
  Ictal         P=0.286  R=0.071  F1=0.114  (support=28, predicted=7)
  Interictal    P=0.939  R=0.930  F1=0.934  (support=4826, predicted=4780)
  Postictal     P=0.397  R=0.813  F1=0.534  (support=225, predicted=461)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 21 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
