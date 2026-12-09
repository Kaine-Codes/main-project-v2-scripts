============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2572 (epoch 50)

--- Validation ---
  Macro F1:          0.2572
  Balanced Accuracy: 0.3996
  Preictal      P=0.007  R=0.078  F1=0.013  (support=77, predicted=835)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=28)
  Interictal    P=0.981  R=0.734  F1=0.840  (support=5149, predicted=3851)
  Postictal     P=0.099  R=0.787  F1=0.176  (support=75, predicted=596)

--- Test ---
  Macro F1:          0.3052
  Balanced Accuracy: 0.4940
  Preictal      P=0.064  R=0.269  F1=0.103  (support=67, predicted=283)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=10, predicted=6)
  Interictal    P=0.987  R=0.854  F1=0.915  (support=5158, predicted=4464)
  Postictal     P=0.115  R=0.853  F1=0.203  (support=75, predicted=557)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
