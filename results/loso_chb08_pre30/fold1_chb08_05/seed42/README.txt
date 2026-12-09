============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7621 (epoch 14)

--- Validation ---
  Macro F1:          0.7621
  Balanced Accuracy: 0.7674
  Preictal      P=0.476  R=0.760  F1=0.585  (support=104, predicted=166)
  Ictal         P=0.727  R=0.640  F1=0.681  (support=25, predicted=22)
  Interictal    P=0.970  R=0.941  F1=0.955  (support=1492, predicted=1447)
  Postictal     P=0.956  R=0.729  F1=0.827  (support=59, predicted=45)

--- Test ---
  Macro F1:          0.5246
  Balanced Accuracy: 0.6376
  Preictal      P=0.450  R=0.771  F1=0.568  (support=105, predicted=180)
  Ictal         P=0.318  R=0.677  F1=0.433  (support=31, predicted=66)
  Interictal    P=0.968  R=0.870  F1=0.916  (support=1475, predicted=1326)
  Postictal     P=0.148  R=0.232  F1=0.181  (support=69, predicted=108)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 14 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
