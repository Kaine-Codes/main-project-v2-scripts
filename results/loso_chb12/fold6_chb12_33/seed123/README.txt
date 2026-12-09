============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3199 (epoch 14)

--- Validation ---
  Macro F1:          0.3199
  Balanced Accuracy: 0.3437
  Preictal      P=0.052  R=0.089  F1=0.066  (support=45, predicted=77)
  Ictal         P=0.312  R=0.455  F1=0.370  (support=11, predicted=16)
  Interictal    P=0.844  R=0.644  F1=0.730  (support=688, predicted=525)
  Postictal     P=0.081  R=0.188  F1=0.113  (support=96, predicted=222)

--- Test ---
  Macro F1:          0.2591
  Balanced Accuracy: 0.2538
  Preictal      P=0.000  R=0.000  F1=0.000  (support=87, predicted=76)
  Ictal         P=0.375  R=0.143  F1=0.207  (support=21, predicted=8)
  Interictal    P=0.761  R=0.859  F1=0.807  (support=659, predicted=744)
  Postictal     P=0.071  R=0.013  F1=0.022  (support=75, predicted=14)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 14 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
