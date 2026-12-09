============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4468 (epoch 26)

--- Validation ---
  Macro F1:          0.4468
  Balanced Accuracy: 0.7101
  Preictal      P=0.163  R=0.463  F1=0.241  (support=67, predicted=190)
  Ictal         P=0.121  R=0.500  F1=0.195  (support=16, predicted=66)
  Interictal    P=0.986  R=0.909  F1=0.946  (support=3367, predicted=3105)
  Postictal     P=0.256  R=0.969  F1=0.405  (support=32, predicted=121)

--- Test ---
  Macro F1:          0.2711
  Balanced Accuracy: 0.2714
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=111)
  Ictal         P=0.200  R=0.250  F1=0.222  (support=12, predicted=15)
  Interictal    P=0.946  R=0.769  F1=0.848  (support=3329, predicted=2706)
  Postictal     P=0.008  R=0.067  F1=0.014  (support=75, predicted=651)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 26 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
