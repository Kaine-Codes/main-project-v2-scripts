============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7359 (epoch 44)

--- Validation ---
  Macro F1:          0.7359
  Balanced Accuracy: 0.6506
  Preictal      P=0.859  R=0.581  F1=0.693  (support=105, predicted=71)
  Ictal         P=1.000  R=0.471  F1=0.640  (support=17, predicted=8)
  Interictal    P=0.967  R=0.991  F1=0.979  (support=2416, predicted=2476)
  Postictal     P=0.724  R=0.560  F1=0.632  (support=75, predicted=58)

--- Test ---
  Macro F1:          0.4118
  Balanced Accuracy: 0.3589
  Preictal      P=0.139  R=0.048  F1=0.071  (support=105, predicted=36)
  Ictal         P=0.750  R=0.214  F1=0.333  (support=14, predicted=4)
  Interictal    P=0.951  R=0.987  F1=0.969  (support=3288, predicted=3415)
  Postictal     P=0.519  R=0.187  F1=0.275  (support=75, predicted=27)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
