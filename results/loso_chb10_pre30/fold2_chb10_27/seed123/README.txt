============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4325 (epoch 41)

--- Validation ---
  Macro F1:          0.4325
  Balanced Accuracy: 0.3883
  Preictal      P=0.108  R=0.105  F1=0.106  (support=105, predicted=102)
  Ictal         P=0.800  R=0.286  F1=0.421  (support=14, predicted=5)
  Interictal    P=0.951  R=0.963  F1=0.957  (support=3288, predicted=3328)
  Postictal     P=0.319  R=0.200  F1=0.246  (support=75, predicted=47)

--- Test ---
  Macro F1:          0.4668
  Balanced Accuracy: 0.5842
  Preictal      P=0.091  R=0.219  F1=0.129  (support=105, predicted=252)
  Ictal         P=0.571  R=0.267  F1=0.364  (support=15, predicted=7)
  Interictal    P=0.969  R=0.878  F1=0.921  (support=3288, predicted=2977)
  Postictal     P=0.296  R=0.973  F1=0.453  (support=75, predicted=247)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
