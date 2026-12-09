============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7103 (epoch 24)

--- Validation ---
  Macro F1:          0.7103
  Balanced Accuracy: 0.7173
  Preictal      P=0.275  R=0.418  F1=0.331  (support=67, predicted=102)
  Ictal         P=0.696  R=0.640  F1=0.667  (support=25, predicted=23)
  Interictal    P=0.966  R=0.947  F1=0.956  (support=1529, predicted=1499)
  Postictal     P=0.911  R=0.864  F1=0.887  (support=59, predicted=56)

--- Test ---
  Macro F1:          0.5717
  Balanced Accuracy: 0.6227
  Preictal      P=0.349  R=0.552  F1=0.428  (support=67, predicted=106)
  Ictal         P=0.618  R=0.677  F1=0.646  (support=31, predicted=34)
  Interictal    P=0.946  R=0.899  F1=0.922  (support=1513, predicted=1437)
  Postictal     P=0.243  R=0.362  F1=0.291  (support=69, predicted=103)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 24 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
