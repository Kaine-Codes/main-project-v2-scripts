============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3449 (epoch 5)

--- Validation ---
  Macro F1:          0.3449
  Balanced Accuracy: 0.3498
  Preictal      P=0.294  R=0.341  F1=0.316  (support=167, predicted=194)
  Ictal         P=0.349  R=0.238  F1=0.283  (support=63, predicted=43)
  Interictal    P=0.724  R=0.666  F1=0.694  (support=584, predicted=537)
  Postictal     P=0.061  R=0.154  F1=0.087  (support=26, predicted=66)

--- Test ---
  Macro F1:          0.2981
  Balanced Accuracy: 0.2892
  Preictal      P=0.067  R=0.133  F1=0.090  (support=45, predicted=89)
  Ictal         P=0.400  R=0.364  F1=0.381  (support=11, predicted=10)
  Interictal    P=0.803  R=0.597  F1=0.685  (support=688, predicted=512)
  Postictal     P=0.026  R=0.062  F1=0.037  (support=96, predicted=229)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 5 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
