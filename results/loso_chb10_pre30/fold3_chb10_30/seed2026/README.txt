============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7086 (epoch 48)

--- Validation ---
  Macro F1:          0.7086
  Balanced Accuracy: 0.6470
  Preictal      P=0.783  R=0.686  F1=0.731  (support=105, predicted=92)
  Ictal         P=0.875  R=0.412  F1=0.560  (support=17, predicted=8)
  Interictal    P=0.969  R=0.984  F1=0.976  (support=2416, predicted=2454)
  Postictal     P=0.644  R=0.507  F1=0.567  (support=75, predicted=59)

--- Test ---
  Macro F1:          0.4191
  Balanced Accuracy: 0.3611
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=40)
  Ictal         P=1.000  R=0.286  F1=0.444  (support=14, predicted=4)
  Interictal    P=0.949  R=0.985  F1=0.967  (support=3288, predicted=3415)
  Postictal     P=0.565  R=0.173  F1=0.265  (support=75, predicted=23)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
