============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4940 (epoch 48)

--- Validation ---
  Macro F1:          0.4940
  Balanced Accuracy: 0.5793
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=39)
  Ictal         P=0.400  R=0.500  F1=0.444  (support=16, predicted=20)
  Interictal    P=0.976  R=0.974  F1=0.975  (support=3367, predicted=3358)
  Postictal     P=0.415  R=0.844  F1=0.557  (support=32, predicted=65)

--- Test ---
  Macro F1:          0.3732
  Balanced Accuracy: 0.3337
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=30)
  Ictal         P=1.000  R=0.333  F1=0.500  (support=12, predicted=4)
  Interictal    P=0.956  R=0.962  F1=0.959  (support=3329, predicted=3348)
  Postictal     P=0.030  R=0.040  F1=0.034  (support=75, predicted=101)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
