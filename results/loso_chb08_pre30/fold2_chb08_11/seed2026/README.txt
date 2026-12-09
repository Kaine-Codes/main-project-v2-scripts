============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5849 (epoch 44)

--- Validation ---
  Macro F1:          0.5849
  Balanced Accuracy: 0.5450
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=60)
  Ictal         P=1.000  R=0.607  F1=0.756  (support=28, predicted=17)
  Interictal    P=0.907  R=0.946  F1=0.927  (support=1472, predicted=1535)
  Postictal     P=0.691  R=0.627  F1=0.657  (support=75, predicted=68)

--- Test ---
  Macro F1:          0.5228
  Balanced Accuracy: 0.5124
  Preictal      P=0.000  R=0.000  F1=0.000  (support=104, predicted=0)
  Ictal         P=0.833  R=0.600  F1=0.698  (support=25, predicted=18)
  Interictal    P=0.911  R=0.975  F1=0.942  (support=1492, predicted=1597)
  Postictal     P=0.431  R=0.475  F1=0.452  (support=59, predicted=65)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
