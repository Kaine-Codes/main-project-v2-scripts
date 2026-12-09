============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4299 (epoch 27)

--- Validation ---
  Macro F1:          0.4299
  Balanced Accuracy: 0.5977
  Preictal      P=0.028  R=0.060  F1=0.038  (support=67, predicted=144)
  Ictal         P=0.101  R=0.500  F1=0.168  (support=16, predicted=79)
  Interictal    P=0.977  R=0.925  F1=0.950  (support=3367, predicted=3188)
  Postictal     P=0.408  R=0.906  F1=0.563  (support=32, predicted=71)

--- Test ---
  Macro F1:          0.3560
  Balanced Accuracy: 0.3431
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=32)
  Ictal         P=0.571  R=0.333  F1=0.421  (support=12, predicted=7)
  Interictal    P=0.956  R=0.932  F1=0.944  (support=3329, predicted=3246)
  Postictal     P=0.040  R=0.107  F1=0.059  (support=75, predicted=198)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 27 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
