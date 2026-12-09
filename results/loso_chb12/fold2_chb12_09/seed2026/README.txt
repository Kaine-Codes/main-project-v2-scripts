============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4836 (epoch 43)

--- Validation ---
  Macro F1:          0.4836
  Balanced Accuracy: 0.5272
  Preictal      P=0.127  R=0.788  F1=0.218  (support=52, predicted=324)
  Ictal         P=0.900  R=0.346  F1=0.500  (support=26, predicted=10)
  Interictal    P=0.968  R=0.668  F1=0.790  (support=689, predicted=475)
  Postictal     P=0.697  R=0.307  F1=0.426  (support=75, predicted=33)

--- Test ---
  Macro F1:          0.4236
  Balanced Accuracy: 0.5886
  Preictal      P=0.254  R=0.685  F1=0.371  (support=108, predicted=291)
  Ictal         P=0.750  R=0.391  F1=0.514  (support=23, predicted=12)
  Interictal    P=0.980  R=0.689  F1=0.809  (support=711, predicted=500)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=0, predicted=39)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 43 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
