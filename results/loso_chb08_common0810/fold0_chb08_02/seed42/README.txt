============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5778 (epoch 1)

--- Validation ---
  Macro F1:          0.5778
  Balanced Accuracy: 0.6368
  Preictal      P=0.164  R=0.612  F1=0.259  (support=67, predicted=250)
  Ictal         P=0.667  R=0.452  F1=0.538  (support=31, predicted=21)
  Interictal    P=0.959  R=0.846  F1=0.899  (support=1513, predicted=1335)
  Postictal     P=0.595  R=0.638  F1=0.615  (support=69, predicted=74)

--- Test ---
  Macro F1:          0.3537
  Balanced Accuracy: 0.3641
  Preictal      P=0.086  R=0.324  F1=0.136  (support=68, predicted=256)
  Ictal         P=0.615  R=0.276  F1=0.381  (support=29, predicted=13)
  Interictal    P=0.906  R=0.844  F1=0.874  (support=1508, predicted=1404)
  Postictal     P=0.143  R=0.013  F1=0.024  (support=75, predicted=7)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 1 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
