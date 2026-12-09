============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5450 (epoch 40)

--- Validation ---
  Macro F1:          0.5450
  Balanced Accuracy: 0.5572
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=51)
  Ictal         P=0.788  R=0.634  F1=0.703  (support=41, predicted=33)
  Interictal    P=0.934  R=0.928  F1=0.931  (support=1500, predicted=1491)
  Postictal     P=0.463  R=0.667  F1=0.546  (support=75, predicted=108)

--- Test ---
  Macro F1:          0.6121
  Balanced Accuracy: 0.6486
  Preictal      P=0.091  R=0.119  F1=0.103  (support=67, predicted=88)
  Ictal         P=0.895  R=0.607  F1=0.723  (support=28, predicted=19)
  Interictal    P=0.952  R=0.908  F1=0.929  (support=1510, predicted=1440)
  Postictal     P=0.541  R=0.960  F1=0.692  (support=75, predicted=133)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
