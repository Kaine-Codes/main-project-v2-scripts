============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4528 (epoch 45)

--- Validation ---
  Macro F1:          0.4528
  Balanced Accuracy: 0.4538
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=71)
  Ictal         P=0.909  R=0.645  F1=0.755  (support=31, predicted=22)
  Interictal    P=0.953  R=0.866  F1=0.907  (support=1513, predicted=1375)
  Postictal     P=0.099  R=0.304  F1=0.149  (support=69, predicted=212)

--- Test ---
  Macro F1:          0.5074
  Balanced Accuracy: 0.5474
  Preictal      P=0.006  R=0.015  F1=0.008  (support=68, predicted=178)
  Ictal         P=0.679  R=0.655  F1=0.667  (support=29, predicted=28)
  Interictal    P=0.936  R=0.826  F1=0.878  (support=1508, predicted=1331)
  Postictal     P=0.364  R=0.693  F1=0.477  (support=75, predicted=143)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
