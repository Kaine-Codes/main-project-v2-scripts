============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3314 (epoch 50)

--- Validation ---
  Macro F1:          0.3314
  Balanced Accuracy: 0.4344
  Preictal      P=0.169  R=0.324  F1=0.222  (support=68, predicted=130)
  Ictal         P=0.076  R=0.455  F1=0.130  (support=11, predicted=66)
  Interictal    P=0.982  R=0.946  F1=0.964  (support=4886, predicted=4707)
  Postictal     P=0.007  R=0.013  F1=0.009  (support=75, predicted=137)

--- Test ---
  Macro F1:          0.3373
  Balanced Accuracy: 0.4418
  Preictal      P=0.000  R=0.000  F1=0.000  (support=0, predicted=239)
  Ictal         P=0.364  R=0.364  F1=0.364  (support=11, predicted=11)
  Interictal    P=0.989  R=0.948  F1=0.968  (support=4954, predicted=4749)
  Postictal     P=0.024  R=0.013  F1=0.017  (support=75, predicted=41)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
