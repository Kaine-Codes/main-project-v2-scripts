============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4502 (epoch 35)

--- Validation ---
  Macro F1:          0.4502
  Balanced Accuracy: 0.6133
  Preictal      P=0.065  R=0.057  F1=0.061  (support=105, predicted=93)
  Ictal         P=0.500  R=0.500  F1=0.500  (support=16, predicted=16)
  Interictal    P=0.966  R=0.927  F1=0.946  (support=3329, predicted=3194)
  Postictal     P=0.173  R=0.969  F1=0.294  (support=32, predicted=179)

--- Test ---
  Macro F1:          0.3487
  Balanced Accuracy: 0.3240
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=108)
  Ictal         P=1.000  R=0.167  F1=0.286  (support=12, predicted=2)
  Interictal    P=0.946  R=0.943  F1=0.944  (support=3291, predicted=3278)
  Postictal     P=0.147  R=0.187  F1=0.165  (support=75, predicted=95)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 35 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
