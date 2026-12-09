============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4523 (epoch 1)

--- Validation ---
  Macro F1:          0.4523
  Balanced Accuracy: 0.4918
  Preictal      P=0.101  R=0.390  F1=0.160  (support=105, predicted=407)
  Ictal         P=0.333  R=0.516  F1=0.405  (support=31, predicted=48)
  Interictal    P=0.919  R=0.742  F1=0.821  (support=1475, predicted=1190)
  Postictal     P=0.629  R=0.319  F1=0.423  (support=69, predicted=35)

--- Test ---
  Macro F1:          0.3761
  Balanced Accuracy: 0.3851
  Preictal      P=0.086  R=0.362  F1=0.139  (support=105, predicted=443)
  Ictal         P=0.632  R=0.414  F1=0.500  (support=29, predicted=19)
  Interictal    P=0.883  R=0.725  F1=0.796  (support=1471, predicted=1207)
  Postictal     P=0.273  R=0.040  F1=0.070  (support=75, predicted=11)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 1 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
