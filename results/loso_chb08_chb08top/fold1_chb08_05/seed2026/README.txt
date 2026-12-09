============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7326 (epoch 23)

--- Validation ---
  Macro F1:          0.7326
  Balanced Accuracy: 0.7416
  Preictal      P=0.295  R=0.463  F1=0.360  (support=67, predicted=105)
  Ictal         P=0.762  R=0.640  F1=0.696  (support=25, predicted=21)
  Interictal    P=0.970  R=0.948  F1=0.959  (support=1529, predicted=1495)
  Postictal     P=0.915  R=0.915  F1=0.915  (support=59, predicted=59)

--- Test ---
  Macro F1:          0.6531
  Balanced Accuracy: 0.7213
  Preictal      P=0.439  R=0.537  F1=0.483  (support=67, predicted=82)
  Ictal         P=0.677  R=0.677  F1=0.677  (support=31, predicted=31)
  Interictal    P=0.969  R=0.917  F1=0.942  (support=1513, predicted=1432)
  Postictal     P=0.385  R=0.754  F1=0.510  (support=69, predicted=135)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 23 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
