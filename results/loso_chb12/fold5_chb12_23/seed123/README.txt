============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2394 (epoch 46)

--- Validation ---
  Macro F1:          0.2394
  Balanced Accuracy: 0.2336
  Preictal      P=0.010  R=0.011  F1=0.011  (support=87, predicted=102)
  Ictal         P=0.188  R=0.143  F1=0.162  (support=21, predicted=16)
  Interictal    P=0.790  R=0.780  F1=0.785  (support=659, predicted=651)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=73)

--- Test ---
  Macro F1:          0.2514
  Balanced Accuracy: 0.2435
  Preictal      P=0.006  R=0.100  F1=0.012  (support=10, predicted=155)
  Ictal         P=0.429  R=0.136  F1=0.207  (support=44, predicted=14)
  Interictal    P=0.821  R=0.724  F1=0.770  (support=711, predicted=627)
  Postictal     P=0.023  R=0.013  F1=0.017  (support=75, predicted=44)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
