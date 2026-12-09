============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5505 (epoch 48)

--- Validation ---
  Macro F1:          0.5505
  Balanced Accuracy: 0.6270
  Preictal      P=0.257  R=0.721  F1=0.378  (support=68, predicted=191)
  Ictal         P=0.577  R=0.517  F1=0.545  (support=29, predicted=26)
  Interictal    P=0.954  R=0.870  F1=0.910  (support=1508, predicted=1375)
  Postictal     P=0.341  R=0.400  F1=0.368  (support=75, predicted=88)

--- Test ---
  Macro F1:          0.4647
  Balanced Accuracy: 0.5391
  Preictal      P=0.007  R=0.015  F1=0.010  (support=67, predicted=136)
  Ictal         P=0.377  R=0.561  F1=0.451  (support=41, predicted=61)
  Interictal    P=0.930  R=0.834  F1=0.879  (support=1500, predicted=1345)
  Postictal     P=0.397  R=0.747  F1=0.519  (support=75, predicted=141)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
