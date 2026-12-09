============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2720 (epoch 3)

--- Validation ---
  Macro F1:          0.2720
  Balanced Accuracy: 0.3481
  Preictal      P=0.000  R=0.000  F1=0.000  (support=0, predicted=903)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=11, predicted=2)
  Interictal    P=0.989  R=0.804  F1=0.887  (support=4954, predicted=4031)
  Postictal     P=0.173  R=0.240  F1=0.201  (support=75, predicted=104)

--- Test ---
  Macro F1:          0.2844
  Balanced Accuracy: 0.3452
  Preictal      P=0.092  R=0.397  F1=0.150  (support=68, predicted=292)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=101, predicted=0)
  Interictal    P=0.953  R=0.917  F1=0.935  (support=4284, predicted=4122)
  Postictal     P=0.044  R=0.067  F1=0.053  (support=75, predicted=114)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 3 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
