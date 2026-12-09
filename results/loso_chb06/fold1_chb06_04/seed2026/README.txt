============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3723 (epoch 29)

--- Validation ---
  Macro F1:          0.3723
  Balanced Accuracy: 0.4844
  Preictal      P=0.019  R=0.104  F1=0.032  (support=67, predicted=366)
  Ictal         P=0.400  R=0.200  F1=0.267  (support=10, predicted=5)
  Interictal    P=0.982  R=0.873  F1=0.924  (support=5158, predicted=4585)
  Postictal     P=0.161  R=0.760  F1=0.266  (support=75, predicted=354)

--- Test ---
  Macro F1:          0.2491
  Balanced Accuracy: 0.3079
  Preictal      P=0.025  R=0.352  F1=0.047  (support=71, predicted=988)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=20, predicted=11)
  Interictal    P=0.957  R=0.773  F1=0.855  (support=4927, predicted=3979)
  Postictal     P=0.084  R=0.107  F1=0.094  (support=150, predicted=190)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 29 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
