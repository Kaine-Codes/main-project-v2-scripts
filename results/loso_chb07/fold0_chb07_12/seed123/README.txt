============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4025 (epoch 36)

--- Validation ---
  Macro F1:          0.4025
  Balanced Accuracy: 0.5534
  Preictal      P=0.060  R=0.250  F1=0.097  (support=68, predicted=282)
  Ictal         P=0.360  R=0.474  F1=0.409  (support=19, predicted=25)
  Interictal    P=0.990  R=0.932  F1=0.960  (support=7939, predicted=7471)
  Postictal     P=0.082  R=0.558  F1=0.144  (support=43, predicted=291)

--- Test ---
  Macro F1:          0.2518
  Balanced Accuracy: 0.3839
  Preictal      P=0.001  R=0.015  F1=0.002  (support=67, predicted=1051)
  Ictal         P=0.006  R=0.444  F1=0.011  (support=18, predicted=1409)
  Interictal    P=0.986  R=0.756  F1=0.856  (support=11047, predicted=8475)
  Postictal     P=0.088  R=0.320  F1=0.138  (support=75, predicted=272)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 36 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
