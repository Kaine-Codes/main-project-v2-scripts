============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4250 (epoch 31)

--- Validation ---
  Macro F1:          0.4250
  Balanced Accuracy: 0.3872
  Preictal      P=0.037  R=0.059  F1=0.045  (support=68, predicted=108)
  Ictal         P=0.714  R=0.357  F1=0.476  (support=14, predicted=7)
  Interictal    P=0.960  R=0.959  F1=0.960  (support=3325, predicted=3323)
  Postictal     P=0.295  R=0.173  F1=0.218  (support=75, predicted=44)

--- Test ---
  Macro F1:          0.4303
  Balanced Accuracy: 0.6260
  Preictal      P=0.098  R=0.426  F1=0.160  (support=68, predicted=295)
  Ictal         P=0.250  R=0.267  F1=0.258  (support=15, predicted=16)
  Interictal    P=0.983  R=0.851  F1=0.912  (support=3325, predicted=2879)
  Postictal     P=0.246  R=0.960  F1=0.391  (support=75, predicted=293)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 31 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
