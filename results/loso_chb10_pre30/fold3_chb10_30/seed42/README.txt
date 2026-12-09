============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7521 (epoch 42)

--- Validation ---
  Macro F1:          0.7521
  Balanced Accuracy: 0.6880
  Preictal      P=0.881  R=0.705  F1=0.783  (support=105, predicted=84)
  Ictal         P=1.000  R=0.529  F1=0.692  (support=17, predicted=9)
  Interictal    P=0.971  R=0.985  F1=0.978  (support=2416, predicted=2451)
  Postictal     P=0.580  R=0.533  F1=0.556  (support=75, predicted=69)

--- Test ---
  Macro F1:          0.4362
  Balanced Accuracy: 0.3883
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=38)
  Ictal         P=1.000  R=0.429  F1=0.600  (support=14, predicted=6)
  Interictal    P=0.948  R=0.978  F1=0.963  (support=3288, predicted=3392)
  Postictal     P=0.239  R=0.147  F1=0.182  (support=75, predicted=46)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
