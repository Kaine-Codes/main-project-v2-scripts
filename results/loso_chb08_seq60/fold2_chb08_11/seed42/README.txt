============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5430 (epoch 12)

--- Validation ---
  Macro F1:          0.5430
  Balanced Accuracy: 0.6373
  Preictal      P=0.132  R=0.403  F1=0.199  (support=67, predicted=205)
  Ictal         P=0.850  R=0.607  F1=0.708  (support=28, predicted=20)
  Interictal    P=0.949  R=0.792  F1=0.864  (support=1570, predicted=1311)
  Postictal     P=0.275  R=0.747  F1=0.401  (support=75, predicted=204)

--- Test ---
  Macro F1:          0.5306
  Balanced Accuracy: 0.5661
  Preictal      P=0.237  R=0.269  F1=0.252  (support=67, predicted=76)
  Ictal         P=0.696  R=0.640  F1=0.667  (support=25, predicted=23)
  Interictal    P=0.946  R=0.898  F1=0.921  (support=1589, predicted=1509)
  Postictal     P=0.205  R=0.458  F1=0.283  (support=59, predicted=132)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 12 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
