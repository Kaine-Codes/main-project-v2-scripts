============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5520 (epoch 46)

--- Validation ---
  Macro F1:          0.5520
  Balanced Accuracy: 0.6469
  Preictal      P=0.233  R=0.353  F1=0.281  (support=68, predicted=103)
  Ictal         P=0.467  R=0.467  F1=0.467  (support=15, predicted=15)
  Interictal    P=0.981  R=0.941  F1=0.961  (support=3325, predicted=3192)
  Postictal     P=0.358  R=0.827  F1=0.500  (support=75, predicted=173)

--- Test ---
  Macro F1:          0.3818
  Balanced Accuracy: 0.6653
  Preictal      P=0.143  R=0.239  F1=0.179  (support=67, predicted=112)
  Ictal         P=0.105  R=0.562  F1=0.176  (support=16, predicted=86)
  Interictal    P=0.982  R=0.891  F1=0.934  (support=3367, predicted=3055)
  Postictal     P=0.135  R=0.969  F1=0.238  (support=32, predicted=229)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
