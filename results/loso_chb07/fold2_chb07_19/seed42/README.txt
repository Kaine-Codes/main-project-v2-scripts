============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2624 (epoch 30)

--- Validation ---
  Macro F1:          0.2624
  Balanced Accuracy: 0.4394
  Preictal      P=0.003  R=0.015  F1=0.006  (support=67, predicted=296)
  Ictal         P=0.042  R=0.389  F1=0.076  (support=18, predicted=167)
  Interictal    P=0.988  R=0.847  F1=0.912  (support=11047, predicted=9467)
  Postictal     P=0.030  R=0.507  F1=0.056  (support=75, predicted=1277)

--- Test ---
  Macro F1:          0.3055
  Balanced Accuracy: 0.4962
  Preictal      P=0.015  R=0.015  F1=0.015  (support=67, predicted=67)
  Ictal         P=0.062  R=0.360  F1=0.106  (support=25, predicted=145)
  Interictal    P=0.990  R=0.925  F1=0.956  (support=10165, predicted=9502)
  Postictal     P=0.081  R=0.685  F1=0.145  (support=73, predicted=616)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 30 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
