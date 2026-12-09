============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6934 (epoch 28)

--- Validation ---
  Macro F1:          0.6934
  Balanced Accuracy: 0.7167
  Preictal      P=0.239  R=0.493  F1=0.322  (support=67, predicted=138)
  Ictal         P=0.625  R=0.600  F1=0.612  (support=25, predicted=24)
  Interictal    P=0.967  R=0.927  F1=0.947  (support=1529, predicted=1465)
  Postictal     P=0.943  R=0.847  F1=0.893  (support=59, predicted=53)

--- Test ---
  Macro F1:          0.5055
  Balanced Accuracy: 0.7036
  Preictal      P=0.326  R=0.925  F1=0.482  (support=67, predicted=190)
  Ictal         P=0.244  R=0.710  F1=0.364  (support=31, predicted=90)
  Interictal    P=0.988  R=0.846  F1=0.912  (support=1513, predicted=1295)
  Postictal     P=0.219  R=0.333  F1=0.264  (support=69, predicted=105)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 28 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
