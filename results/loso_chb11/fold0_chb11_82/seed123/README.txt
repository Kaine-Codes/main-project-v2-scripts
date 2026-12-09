============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3549 (epoch 50)

--- Validation ---
  Macro F1:          0.3549
  Balanced Accuracy: 0.5082
  Preictal      P=0.263  R=0.618  F1=0.368  (support=68, predicted=160)
  Ictal         P=0.041  R=0.455  F1=0.075  (support=11, predicted=122)
  Interictal    P=0.992  R=0.961  F1=0.976  (support=4886, predicted=4732)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=26)

--- Test ---
  Macro F1:          0.3124
  Balanced Accuracy: 0.5035
  Preictal      P=0.000  R=0.000  F1=0.000  (support=0, predicted=168)
  Ictal         P=0.182  R=0.545  F1=0.273  (support=11, predicted=33)
  Interictal    P=0.989  R=0.965  F1=0.977  (support=4954, predicted=4834)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=75, predicted=5)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
