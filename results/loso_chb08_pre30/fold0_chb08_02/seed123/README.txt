============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4006 (epoch 2)

--- Validation ---
  Macro F1:          0.4006
  Balanced Accuracy: 0.4963
  Preictal      P=0.160  R=0.438  F1=0.234  (support=105, predicted=288)
  Ictal         P=0.279  R=0.613  F1=0.384  (support=31, predicted=68)
  Interictal    P=0.923  R=0.775  F1=0.843  (support=1475, predicted=1238)
  Postictal     P=0.128  R=0.159  F1=0.142  (support=69, predicted=86)

--- Test ---
  Macro F1:          0.4525
  Balanced Accuracy: 0.4730
  Preictal      P=0.135  R=0.495  F1=0.212  (support=105, predicted=386)
  Ictal         P=0.737  R=0.483  F1=0.583  (support=29, predicted=19)
  Interictal    P=0.905  R=0.754  F1=0.823  (support=1471, predicted=1225)
  Postictal     P=0.240  R=0.160  F1=0.192  (support=75, predicted=50)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 2 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
