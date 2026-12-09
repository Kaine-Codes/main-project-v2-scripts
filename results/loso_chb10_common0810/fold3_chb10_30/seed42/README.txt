============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6487 (epoch 18)

--- Validation ---
  Macro F1:          0.6487
  Balanced Accuracy: 0.6567
  Preictal      P=0.356  R=0.239  F1=0.286  (support=67, predicted=45)
  Ictal         P=0.800  R=0.471  F1=0.593  (support=17, predicted=10)
  Interictal    P=0.975  R=0.971  F1=0.973  (support=2454, predicted=2442)
  Postictal     P=0.612  R=0.947  F1=0.743  (support=75, predicted=116)

--- Test ---
  Macro F1:          0.3850
  Balanced Accuracy: 0.3467
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=105)
  Ictal         P=0.714  R=0.357  F1=0.476  (support=14, predicted=7)
  Interictal    P=0.956  R=0.963  F1=0.960  (support=3325, predicted=3349)
  Postictal     P=0.238  R=0.067  F1=0.104  (support=75, predicted=21)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 18 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
