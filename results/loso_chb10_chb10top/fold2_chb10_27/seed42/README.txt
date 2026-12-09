============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4125 (epoch 41)

--- Validation ---
  Macro F1:          0.4125
  Balanced Accuracy: 0.3830
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=50)
  Ictal         P=0.556  R=0.357  F1=0.435  (support=14, predicted=9)
  Interictal    P=0.960  R=0.975  F1=0.967  (support=3325, predicted=3377)
  Postictal     P=0.326  R=0.200  F1=0.248  (support=75, predicted=46)

--- Test ---
  Macro F1:          0.5185
  Balanced Accuracy: 0.7472
  Preictal      P=0.283  R=0.662  F1=0.396  (support=68, predicted=159)
  Ictal         P=0.421  R=0.533  F1=0.471  (support=15, predicted=19)
  Interictal    P=0.990  R=0.860  F1=0.921  (support=3325, predicted=2891)
  Postictal     P=0.169  R=0.933  F1=0.286  (support=75, predicted=414)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
