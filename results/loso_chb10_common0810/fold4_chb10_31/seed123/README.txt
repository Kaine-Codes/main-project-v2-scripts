============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4149 (epoch 39)

--- Validation ---
  Macro F1:          0.4149
  Balanced Accuracy: 0.6940
  Preictal      P=0.082  R=0.701  F1=0.147  (support=67, predicted=574)
  Ictal         P=0.078  R=0.368  F1=0.128  (support=19, predicted=90)
  Interictal    P=0.986  R=0.706  F1=0.823  (support=2449, predicted=1754)
  Postictal     P=0.391  R=1.000  F1=0.562  (support=75, predicted=192)

--- Test ---
  Macro F1:          0.5654
  Balanced Accuracy: 0.7468
  Preictal      P=0.131  R=0.687  F1=0.221  (support=67, predicted=350)
  Ictal         P=0.471  R=0.471  F1=0.471  (support=17, predicted=17)
  Interictal    P=0.987  R=0.844  F1=0.910  (support=2454, predicted=2097)
  Postictal     P=0.497  R=0.987  F1=0.661  (support=75, predicted=149)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
