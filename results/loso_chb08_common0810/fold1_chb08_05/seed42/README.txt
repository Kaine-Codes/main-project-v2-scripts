============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7126 (epoch 15)

--- Validation ---
  Macro F1:          0.7126
  Balanced Accuracy: 0.7555
  Preictal      P=0.222  R=0.552  F1=0.316  (support=67, predicted=167)
  Ictal         P=0.696  R=0.640  F1=0.667  (support=25, predicted=23)
  Interictal    P=0.976  R=0.914  F1=0.944  (support=1529, predicted=1432)
  Postictal     P=0.931  R=0.915  F1=0.923  (support=59, predicted=58)

--- Test ---
  Macro F1:          0.4633
  Balanced Accuracy: 0.6625
  Preictal      P=0.265  R=0.851  F1=0.404  (support=67, predicted=215)
  Ictal         P=0.303  R=0.742  F1=0.430  (support=31, predicted=76)
  Interictal    P=0.987  R=0.782  F1=0.872  (support=1513, predicted=1199)
  Postictal     P=0.100  R=0.275  F1=0.147  (support=69, predicted=190)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 15 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
