============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4813 (epoch 11)

--- Validation ---
  Macro F1:          0.4813
  Balanced Accuracy: 0.5252
  Preictal      P=0.430  R=0.941  F1=0.590  (support=68, predicted=149)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.936  R=0.896  F1=0.916  (support=539, predicted=516)
  Postictal     P=0.038  R=0.013  F1=0.020  (support=75, predicted=26)

--- Test ---
  Macro F1:          0.3980
  Balanced Accuracy: 0.5064
  Preictal      P=0.169  R=0.981  F1=0.289  (support=52, predicted=301)
  Ictal         P=0.889  R=0.308  F1=0.457  (support=26, predicted=9)
  Interictal    P=0.992  R=0.737  F1=0.846  (support=689, predicted=512)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=20)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 11 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
