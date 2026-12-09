============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4625 (epoch 41)

--- Validation ---
  Macro F1:          0.4625
  Balanced Accuracy: 0.4173
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=15)
  Ictal         P=1.000  R=0.500  F1=0.667  (support=14, predicted=7)
  Interictal    P=0.960  R=0.983  F1=0.971  (support=3325, predicted=3403)
  Postictal     P=0.246  R=0.187  F1=0.212  (support=75, predicted=57)

--- Test ---
  Macro F1:          0.4776
  Balanced Accuracy: 0.6678
  Preictal      P=0.267  R=0.471  F1=0.340  (support=68, predicted=120)
  Ictal         P=0.318  R=0.467  F1=0.378  (support=15, predicted=22)
  Interictal    P=0.983  R=0.867  F1=0.921  (support=3325, predicted=2935)
  Postictal     P=0.160  R=0.867  F1=0.270  (support=75, predicted=406)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
