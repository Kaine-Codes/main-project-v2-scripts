============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4958 (epoch 50)

--- Validation ---
  Macro F1:          0.4958
  Balanced Accuracy: 0.4976
  Preictal      P=0.130  R=0.183  F1=0.152  (support=235, predicted=330)
  Ictal         P=0.500  R=0.214  F1=0.300  (support=28, predicted=12)
  Interictal    P=0.939  R=0.913  F1=0.926  (support=4826, predicted=4691)
  Postictal     P=0.544  R=0.680  F1=0.605  (support=225, predicted=281)

--- Test ---
  Macro F1:          0.2884
  Balanced Accuracy: 0.4520
  Preictal      P=0.027  R=0.448  F1=0.050  (support=67, predicted=1123)
  Ictal         P=0.023  R=0.200  F1=0.042  (support=10, predicted=86)
  Interictal    P=0.971  R=0.614  F1=0.752  (support=3388, predicted=2141)
  Postictal     P=0.216  R=0.547  F1=0.309  (support=75, predicted=190)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
