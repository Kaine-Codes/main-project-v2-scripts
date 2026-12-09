============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5117 (epoch 20)

--- Validation ---
  Macro F1:          0.5117
  Balanced Accuracy: 0.5231
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=34)
  Ictal         P=0.594  R=0.679  F1=0.633  (support=28, predicted=32)
  Interictal    P=0.927  R=0.947  F1=0.937  (support=1510, predicted=1542)
  Postictal     P=0.486  R=0.467  F1=0.476  (support=75, predicted=72)

--- Test ---
  Macro F1:          0.5003
  Balanced Accuracy: 0.4653
  Preictal      P=0.111  R=0.015  F1=0.026  (support=67, predicted=9)
  Ictal         P=0.652  R=0.600  F1=0.625  (support=25, predicted=23)
  Interictal    P=0.931  R=0.992  F1=0.960  (support=1529, predicted=1630)
  Postictal     P=0.833  R=0.254  F1=0.390  (support=59, predicted=18)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
