============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3908 (epoch 41)

--- Validation ---
  Macro F1:          0.3908
  Balanced Accuracy: 0.3527
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=18)
  Ictal         P=1.000  R=0.333  F1=0.500  (support=12, predicted=4)
  Interictal    P=0.958  R=0.971  F1=0.964  (support=3329, predicted=3374)
  Postictal     P=0.092  R=0.107  F1=0.099  (support=75, predicted=87)

--- Test ---
  Macro F1:          0.4281
  Balanced Accuracy: 0.3829
  Preictal      P=0.200  R=0.176  F1=0.188  (support=68, predicted=60)
  Ictal         P=1.000  R=0.357  F1=0.526  (support=14, predicted=5)
  Interictal    P=0.945  R=0.971  F1=0.958  (support=2453, predicted=2521)
  Postictal     P=0.083  R=0.027  F1=0.040  (support=75, predicted=24)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
