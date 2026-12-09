============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5988 (epoch 45)

--- Validation ---
  Macro F1:          0.5988
  Balanced Accuracy: 0.7979
  Preictal      P=0.450  R=0.926  F1=0.606  (support=68, predicted=140)
  Ictal         P=0.412  R=0.467  F1=0.438  (support=15, predicted=17)
  Interictal    P=0.995  R=0.918  F1=0.955  (support=3325, predicted=3068)
  Postictal     P=0.256  R=0.880  F1=0.396  (support=75, predicted=258)

--- Test ---
  Macro F1:          0.3756
  Balanced Accuracy: 0.6032
  Preictal      P=0.040  R=0.075  F1=0.052  (support=67, predicted=126)
  Ictal         P=0.178  R=0.500  F1=0.262  (support=16, predicted=45)
  Interictal    P=0.977  R=0.901  F1=0.937  (support=3367, predicted=3104)
  Postictal     P=0.145  R=0.938  F1=0.251  (support=32, predicted=207)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
