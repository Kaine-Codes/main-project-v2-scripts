============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4458 (epoch 33)

--- Validation ---
  Macro F1:          0.4458
  Balanced Accuracy: 0.6846
  Preictal      P=0.065  R=0.612  F1=0.118  (support=67, predicted=627)
  Ictal         P=0.133  R=0.526  F1=0.213  (support=19, predicted=75)
  Interictal    P=0.977  R=0.707  F1=0.820  (support=2449, predicted=1771)
  Postictal     P=0.489  R=0.893  F1=0.632  (support=75, predicted=137)

--- Test ---
  Macro F1:          0.5534
  Balanced Accuracy: 0.7111
  Preictal      P=0.151  R=0.761  F1=0.252  (support=67, predicted=337)
  Ictal         P=0.727  R=0.471  F1=0.571  (support=17, predicted=11)
  Interictal    P=0.980  R=0.839  F1=0.905  (support=2454, predicted=2101)
  Postictal     P=0.354  R=0.773  F1=0.485  (support=75, predicted=164)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 33 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
