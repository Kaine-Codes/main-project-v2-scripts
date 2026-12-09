============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5212 (epoch 38)

--- Validation ---
  Macro F1:          0.5212
  Balanced Accuracy: 0.6060
  Preictal      P=0.155  R=0.603  F1=0.246  (support=68, predicted=265)
  Ictal         P=0.731  R=0.655  F1=0.691  (support=29, predicted=26)
  Interictal    P=0.942  R=0.792  F1=0.861  (support=1508, predicted=1269)
  Postictal     P=0.233  R=0.373  F1=0.287  (support=75, predicted=120)

--- Test ---
  Macro F1:          0.4343
  Balanced Accuracy: 0.4640
  Preictal      P=0.041  R=0.239  F1=0.070  (support=67, predicted=392)
  Ictal         P=0.581  R=0.610  F1=0.595  (support=41, predicted=43)
  Interictal    P=0.906  R=0.701  F1=0.790  (support=1500, predicted=1160)
  Postictal     P=0.261  R=0.307  F1=0.282  (support=75, predicted=88)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 38 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
