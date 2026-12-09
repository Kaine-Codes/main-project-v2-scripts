============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4032 (epoch 50)

--- Validation ---
  Macro F1:          0.4032
  Balanced Accuracy: 0.3597
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=135)
  Ictal         P=0.750  R=0.250  F1=0.375  (support=12, predicted=4)
  Interictal    P=0.960  R=0.949  F1=0.954  (support=3329, predicted=3292)
  Postictal     P=0.346  R=0.240  F1=0.283  (support=75, predicted=52)

--- Test ---
  Macro F1:          0.5009
  Balanced Accuracy: 0.4677
  Preictal      P=0.284  R=0.397  F1=0.331  (support=68, predicted=95)
  Ictal         P=1.000  R=0.357  F1=0.526  (support=14, predicted=5)
  Interictal    P=0.954  R=0.957  F1=0.956  (support=2453, predicted=2459)
  Postictal     P=0.235  R=0.160  F1=0.190  (support=75, predicted=51)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
