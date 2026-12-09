============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3978 (epoch 33)

--- Validation ---
  Macro F1:          0.3978
  Balanced Accuracy: 0.4963
  Preictal      P=0.042  R=0.164  F1=0.067  (support=67, predicted=261)
  Ictal         P=0.333  R=0.200  F1=0.250  (support=10, predicted=6)
  Interictal    P=0.984  R=0.915  F1=0.948  (support=5158, predicted=4793)
  Postictal     P=0.212  R=0.707  F1=0.326  (support=75, predicted=250)

--- Test ---
  Macro F1:          0.2963
  Balanced Accuracy: 0.3121
  Preictal      P=0.010  R=0.197  F1=0.018  (support=71, predicted=1461)
  Ictal         P=0.111  R=0.050  F1=0.069  (support=20, predicted=9)
  Interictal    P=0.960  R=0.688  F1=0.801  (support=4927, predicted=3531)
  Postictal     P=0.281  R=0.313  F1=0.297  (support=150, predicted=167)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 33 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
