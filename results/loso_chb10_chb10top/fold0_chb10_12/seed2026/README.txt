============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4993 (epoch 50)

--- Validation ---
  Macro F1:          0.4993
  Balanced Accuracy: 0.5781
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=56)
  Ictal         P=0.471  R=0.500  F1=0.485  (support=16, predicted=17)
  Interictal    P=0.976  R=0.969  F1=0.972  (support=3367, predicted=3341)
  Postictal     P=0.397  R=0.844  F1=0.540  (support=32, predicted=68)

--- Test ---
  Macro F1:          0.3763
  Balanced Accuracy: 0.3388
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=27)
  Ictal         P=1.000  R=0.333  F1=0.500  (support=12, predicted=4)
  Interictal    P=0.956  R=0.955  F1=0.956  (support=3329, predicted=3325)
  Postictal     P=0.039  R=0.067  F1=0.050  (support=75, predicted=127)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
