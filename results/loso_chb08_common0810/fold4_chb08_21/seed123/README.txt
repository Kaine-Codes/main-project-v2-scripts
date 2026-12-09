============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4850 (epoch 50)

--- Validation ---
  Macro F1:          0.4850
  Balanced Accuracy: 0.5704
  Preictal      P=0.145  R=0.588  F1=0.233  (support=68, predicted=275)
  Ictal         P=0.556  R=0.690  F1=0.615  (support=29, predicted=36)
  Interictal    P=0.936  R=0.817  F1=0.873  (support=1508, predicted=1316)
  Postictal     P=0.264  R=0.187  F1=0.219  (support=75, predicted=53)

--- Test ---
  Macro F1:          0.4740
  Balanced Accuracy: 0.5084
  Preictal      P=0.025  R=0.060  F1=0.035  (support=67, predicted=160)
  Ictal         P=0.551  R=0.659  F1=0.600  (support=41, predicted=49)
  Interictal    P=0.920  R=0.835  F1=0.876  (support=1500, predicted=1362)
  Postictal     P=0.321  R=0.480  F1=0.385  (support=75, predicted=112)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
