============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4780 (epoch 36)

--- Validation ---
  Macro F1:          0.4780
  Balanced Accuracy: 0.4273
  Preictal      P=0.160  R=0.152  F1=0.156  (support=105, predicted=100)
  Ictal         P=0.857  R=0.429  F1=0.571  (support=14, predicted=7)
  Interictal    P=0.952  R=0.968  F1=0.960  (support=3288, predicted=3343)
  Postictal     P=0.375  R=0.160  F1=0.224  (support=75, predicted=32)

--- Test ---
  Macro F1:          0.4943
  Balanced Accuracy: 0.5634
  Preictal      P=0.063  R=0.248  F1=0.101  (support=105, predicted=412)
  Ictal         P=0.571  R=0.267  F1=0.364  (support=15, predicted=7)
  Interictal    P=0.967  R=0.859  F1=0.910  (support=3288, predicted=2920)
  Postictal     P=0.458  R=0.880  F1=0.603  (support=75, predicted=144)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 36 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
