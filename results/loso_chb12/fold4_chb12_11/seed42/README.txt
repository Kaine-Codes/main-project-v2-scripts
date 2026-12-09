============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3495 (epoch 45)

--- Validation ---
  Macro F1:          0.3495
  Balanced Accuracy: 0.3727
  Preictal      P=0.059  R=0.300  F1=0.098  (support=10, predicted=51)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=44, predicted=11)
  Interictal    P=0.862  R=0.941  F1=0.900  (support=711, predicted=776)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=2)

--- Test ---
  Macro F1:          0.3543
  Balanced Accuracy: 0.3228
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=52)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.848  R=0.961  F1=0.901  (support=539, predicted=611)
  Postictal     P=0.214  R=0.080  F1=0.117  (support=75, predicted=28)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
