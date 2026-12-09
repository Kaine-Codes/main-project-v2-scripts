============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4376 (epoch 10)

--- Validation ---
  Macro F1:          0.4376
  Balanced Accuracy: 0.5008
  Preictal      P=0.316  R=0.706  F1=0.436  (support=68, predicted=152)
  Ictal         P=0.188  R=0.214  F1=0.200  (support=14, predicted=16)
  Interictal    P=0.964  R=0.936  F1=0.950  (support=2453, predicted=2383)
  Postictal     P=0.186  R=0.147  F1=0.164  (support=75, predicted=59)

--- Test ---
  Macro F1:          0.4453
  Balanced Accuracy: 0.7533
  Preictal      P=0.082  R=0.985  F1=0.151  (support=67, predicted=808)
  Ictal         P=0.154  R=0.421  F1=0.225  (support=19, predicted=52)
  Interictal    P=0.995  R=0.647  F1=0.784  (support=2449, predicted=1593)
  Postictal     P=0.459  R=0.960  F1=0.621  (support=75, predicted=157)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
