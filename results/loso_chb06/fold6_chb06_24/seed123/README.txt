============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4675 (epoch 32)

--- Validation ---
  Macro F1:          0.4675
  Balanced Accuracy: 0.4834
  Preictal      P=0.164  R=0.230  F1=0.191  (support=235, predicted=330)
  Ictal         P=0.500  R=0.107  F1=0.176  (support=28, predicted=6)
  Interictal    P=0.943  R=0.912  F1=0.928  (support=4826, predicted=4667)
  Postictal     P=0.495  R=0.684  F1=0.575  (support=225, predicted=311)

--- Test ---
  Macro F1:          0.2936
  Balanced Accuracy: 0.4982
  Preictal      P=0.026  R=0.478  F1=0.049  (support=67, predicted=1252)
  Ictal         P=0.073  R=0.400  F1=0.123  (support=10, predicted=55)
  Interictal    P=0.978  R=0.582  F1=0.730  (support=3388, predicted=2015)
  Postictal     P=0.183  R=0.533  F1=0.273  (support=75, predicted=218)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 32 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
