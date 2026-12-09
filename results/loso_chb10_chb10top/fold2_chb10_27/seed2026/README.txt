============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4794 (epoch 29)

--- Validation ---
  Macro F1:          0.4794
  Balanced Accuracy: 0.4188
  Preictal      P=0.032  R=0.015  F1=0.020  (support=68, predicted=31)
  Ictal         P=1.000  R=0.500  F1=0.667  (support=14, predicted=7)
  Interictal    P=0.960  R=0.987  F1=0.973  (support=3325, predicted=3418)
  Postictal     P=0.500  R=0.173  F1=0.257  (support=75, predicted=26)

--- Test ---
  Macro F1:          0.4407
  Balanced Accuracy: 0.6592
  Preictal      P=0.146  R=0.426  F1=0.218  (support=68, predicted=198)
  Ictal         P=0.269  R=0.467  F1=0.341  (support=15, predicted=26)
  Interictal    P=0.984  R=0.850  F1=0.912  (support=3325, predicted=2874)
  Postictal     P=0.174  R=0.893  F1=0.291  (support=75, predicted=385)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 29 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
