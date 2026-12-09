============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2466 (epoch 10)

--- Validation ---
  Macro F1:          0.2466
  Balanced Accuracy: 0.2119
  Preictal      P=0.000  R=0.000  F1=0.000  (support=87, predicted=138)
  Ictal         P=0.444  R=0.190  F1=0.267  (support=21, predicted=9)
  Interictal    P=0.807  R=0.604  F1=0.691  (support=659, predicted=493)
  Postictal     P=0.020  R=0.053  F1=0.029  (support=75, predicted=202)

--- Test ---
  Macro F1:          0.2744
  Balanced Accuracy: 0.2565
  Preictal      P=0.008  R=0.100  F1=0.015  (support=10, predicted=124)
  Ictal         P=0.889  R=0.182  F1=0.302  (support=44, predicted=9)
  Interictal    P=0.821  R=0.744  F1=0.781  (support=711, predicted=644)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=63)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
