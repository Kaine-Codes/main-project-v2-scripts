============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5679 (epoch 8)

--- Validation ---
  Macro F1:          0.5679
  Balanced Accuracy: 0.6178
  Preictal      P=0.167  R=0.352  F1=0.226  (support=105, predicted=222)
  Ictal         P=0.905  R=0.679  F1=0.776  (support=28, predicted=21)
  Interictal    P=0.920  R=0.800  F1=0.856  (support=1472, predicted=1280)
  Postictal     P=0.306  R=0.640  F1=0.414  (support=75, predicted=157)

--- Test ---
  Macro F1:          0.5217
  Balanced Accuracy: 0.5476
  Preictal      P=0.234  R=0.212  F1=0.222  (support=104, predicted=94)
  Ictal         P=0.640  R=0.640  F1=0.640  (support=25, predicted=25)
  Interictal    P=0.921  R=0.898  F1=0.909  (support=1492, predicted=1455)
  Postictal     P=0.245  R=0.441  F1=0.315  (support=59, predicted=106)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 8 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
