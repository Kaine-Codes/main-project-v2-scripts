============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5141 (epoch 44)

--- Validation ---
  Macro F1:          0.5141
  Balanced Accuracy: 0.5920
  Preictal      P=0.164  R=0.706  F1=0.266  (support=68, predicted=293)
  Ictal         P=0.593  R=0.552  F1=0.571  (support=29, predicted=27)
  Interictal    P=0.943  R=0.817  F1=0.875  (support=1508, predicted=1307)
  Postictal     P=0.415  R=0.293  F1=0.344  (support=75, predicted=53)

--- Test ---
  Macro F1:          0.4465
  Balanced Accuracy: 0.4930
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=266)
  Ictal         P=0.429  R=0.512  F1=0.467  (support=41, predicted=49)
  Interictal    P=0.921  R=0.753  F1=0.829  (support=1500, predicted=1227)
  Postictal     P=0.376  R=0.707  F1=0.491  (support=75, predicted=141)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
