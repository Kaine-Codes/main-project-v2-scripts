============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6579 (epoch 21)

--- Validation ---
  Macro F1:          0.6579
  Balanced Accuracy: 0.6441
  Preictal      P=0.210  R=0.313  F1=0.251  (support=67, predicted=100)
  Ictal         P=0.667  R=0.640  F1=0.653  (support=25, predicted=24)
  Interictal    P=0.956  R=0.945  F1=0.950  (support=1529, predicted=1512)
  Postictal     P=0.909  R=0.678  F1=0.777  (support=59, predicted=44)

--- Test ---
  Macro F1:          0.5113
  Balanced Accuracy: 0.6400
  Preictal      P=0.408  R=0.731  F1=0.524  (support=67, predicted=120)
  Ictal         P=0.296  R=0.677  F1=0.412  (support=31, predicted=71)
  Interictal    P=0.980  R=0.876  F1=0.925  (support=1513, predicted=1352)
  Postictal     P=0.139  R=0.275  F1=0.184  (support=69, predicted=137)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 21 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
