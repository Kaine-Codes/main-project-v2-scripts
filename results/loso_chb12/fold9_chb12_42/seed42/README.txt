============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4826 (epoch 8)

--- Validation ---
  Macro F1:          0.4826
  Balanced Accuracy: 0.4832
  Preictal      P=0.450  R=0.504  F1=0.476  (support=135, predicted=151)
  Ictal         P=0.476  R=0.385  F1=0.426  (support=26, predicted=21)
  Interictal    P=0.933  R=0.871  F1=0.901  (support=1019, predicted=952)
  Postictal     P=0.102  R=0.173  F1=0.128  (support=81, predicted=137)

--- Test ---
  Macro F1:          0.4954
  Balanced Accuracy: 0.4762
  Preictal      P=0.476  R=0.715  F1=0.571  (support=193, predicted=290)
  Ictal         P=0.714  R=0.263  F1=0.385  (support=57, predicted=21)
  Interictal    P=0.757  R=0.740  F1=0.749  (support=515, predicted=503)
  Postictal     P=0.538  R=0.187  F1=0.277  (support=75, predicted=26)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 8 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
