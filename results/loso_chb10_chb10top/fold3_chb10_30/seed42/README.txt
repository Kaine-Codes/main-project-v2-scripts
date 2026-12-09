============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6857 (epoch 14)

--- Validation ---
  Macro F1:          0.6857
  Balanced Accuracy: 0.7117
  Preictal      P=0.263  R=0.388  F1=0.313  (support=67, predicted=99)
  Ictal         P=1.000  R=0.529  F1=0.692  (support=17, predicted=9)
  Interictal    P=0.982  R=0.956  F1=0.969  (support=2454, predicted=2390)
  Postictal     P=0.635  R=0.973  F1=0.768  (support=75, predicted=115)

--- Test ---
  Macro F1:          0.4312
  Balanced Accuracy: 0.3818
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=123)
  Ictal         P=0.714  R=0.357  F1=0.476  (support=14, predicted=7)
  Interictal    P=0.959  R=0.957  F1=0.958  (support=3325, predicted=3317)
  Postictal     P=0.457  R=0.213  F1=0.291  (support=75, predicted=35)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 14 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
