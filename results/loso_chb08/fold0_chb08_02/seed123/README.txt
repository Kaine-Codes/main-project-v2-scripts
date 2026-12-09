============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3978 (epoch 42)

--- Validation ---
  Macro F1:          0.3978
  Balanced Accuracy: 0.4662
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=50)
  Ictal         P=0.431  R=0.710  F1=0.537  (support=31, predicted=51)
  Interictal    P=0.948  R=0.865  F1=0.905  (support=1513, predicted=1381)
  Postictal     P=0.101  R=0.290  F1=0.150  (support=69, predicted=198)

--- Test ---
  Macro F1:          0.5235
  Balanced Accuracy: 0.5608
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=170)
  Ictal         P=0.739  R=0.586  F1=0.654  (support=29, predicted=23)
  Interictal    P=0.934  R=0.830  F1=0.879  (support=1508, predicted=1341)
  Postictal     P=0.425  R=0.827  F1=0.561  (support=75, predicted=146)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
