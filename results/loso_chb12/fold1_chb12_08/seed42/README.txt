============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3627 (epoch 43)

--- Validation ---
  Macro F1:          0.3627
  Balanced Accuracy: 0.3897
  Preictal      P=0.536  R=0.139  F1=0.221  (support=108, predicted=28)
  Ictal         P=0.714  R=0.217  F1=0.333  (support=23, predicted=7)
  Interictal    P=1.000  R=0.813  F1=0.897  (support=711, predicted=578)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=0, predicted=229)

--- Test ---
  Macro F1:          0.4679
  Balanced Accuracy: 0.5050
  Preictal      P=0.344  R=0.284  F1=0.311  (support=183, predicted=151)
  Ictal         P=0.429  R=0.225  F1=0.295  (support=40, predicted=21)
  Interictal    P=0.915  R=0.817  F1=0.864  (support=542, predicted=484)
  Postictal     P=0.283  R=0.693  F1=0.402  (support=75, predicted=184)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 43 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
