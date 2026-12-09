============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5978 (epoch 47)

--- Validation ---
  Macro F1:          0.5978
  Balanced Accuracy: 0.6519
  Preictal      P=0.150  R=0.438  F1=0.223  (support=105, predicted=307)
  Ictal         P=0.840  R=0.512  F1=0.636  (support=41, predicted=25)
  Interictal    P=0.938  R=0.791  F1=0.858  (support=1462, predicted=1233)
  Postictal     P=0.551  R=0.867  F1=0.674  (support=75, predicted=118)

--- Test ---
  Macro F1:          0.6398
  Balanced Accuracy: 0.6763
  Preictal      P=0.174  R=0.276  F1=0.213  (support=105, predicted=167)
  Ictal         P=1.000  R=0.571  F1=0.727  (support=28, predicted=16)
  Interictal    P=0.939  R=0.871  F1=0.904  (support=1472, predicted=1365)
  Postictal     P=0.561  R=0.987  F1=0.715  (support=75, predicted=132)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
