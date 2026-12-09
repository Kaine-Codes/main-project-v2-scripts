============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2967 (epoch 14)

--- Validation ---
  Macro F1:          0.2967
  Balanced Accuracy: 0.4705
  Preictal      P=0.001  R=0.015  F1=0.002  (support=67, predicted=787)
  Ictal         P=0.750  R=0.375  F1=0.500  (support=16, predicted=8)
  Interictal    P=0.996  R=0.492  F1=0.659  (support=7634, predicted=3770)
  Postictal     P=0.013  R=1.000  F1=0.026  (support=42, predicted=3194)

--- Test ---
  Macro F1:          0.3950
  Balanced Accuracy: 0.5613
  Preictal      P=0.013  R=0.141  F1=0.024  (support=135, predicted=1443)
  Ictal         P=0.842  R=0.471  F1=0.604  (support=34, predicted=19)
  Interictal    P=0.981  R=0.694  F1=0.813  (support=10302, predicted=7284)
  Postictal     P=0.075  R=0.940  F1=0.139  (support=150, predicted=1875)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 14 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
