============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3135 (epoch 40)

--- Validation ---
  Macro F1:          0.3135
  Balanced Accuracy: 0.3151
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=354)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=10, predicted=7)
  Interictal    P=0.960  R=0.874  F1=0.915  (support=3388, predicted=3083)
  Postictal     P=0.302  R=0.387  F1=0.339  (support=75, predicted=96)

--- Test ---
  Macro F1:          0.3525
  Balanced Accuracy: 0.3263
  Preictal      P=0.068  R=0.088  F1=0.077  (support=68, predicted=88)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=2)
  Interictal    P=0.935  R=0.931  F1=0.933  (support=1219, predicted=1214)
  Postictal     P=0.667  R=0.286  F1=0.400  (support=14, predicted=6)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
