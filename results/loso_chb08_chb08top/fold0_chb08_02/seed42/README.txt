============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5029 (epoch 29)

--- Validation ---
  Macro F1:          0.5029
  Balanced Accuracy: 0.5704
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=104)
  Ictal         P=0.700  R=0.677  F1=0.689  (support=31, predicted=30)
  Interictal    P=0.937  R=0.851  F1=0.892  (support=1513, predicted=1374)
  Postictal     P=0.302  R=0.754  F1=0.432  (support=69, predicted=172)

--- Test ---
  Macro F1:          0.4920
  Balanced Accuracy: 0.5396
  Preictal      P=0.028  R=0.059  F1=0.038  (support=68, predicted=143)
  Ictal         P=0.682  R=0.517  F1=0.588  (support=29, predicted=22)
  Interictal    P=0.936  R=0.836  F1=0.883  (support=1508, predicted=1346)
  Postictal     P=0.331  R=0.747  F1=0.459  (support=75, predicted=169)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 29 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
