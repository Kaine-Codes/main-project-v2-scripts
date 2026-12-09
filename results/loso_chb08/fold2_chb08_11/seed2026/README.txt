============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5452 (epoch 40)

--- Validation ---
  Macro F1:          0.5452
  Balanced Accuracy: 0.5373
  Preictal      P=0.022  R=0.015  F1=0.018  (support=67, predicted=45)
  Ictal         P=1.000  R=0.607  F1=0.756  (support=28, predicted=17)
  Interictal    P=0.930  R=0.927  F1=0.929  (support=1510, predicted=1505)
  Postictal     P=0.398  R=0.600  F1=0.479  (support=75, predicted=113)

--- Test ---
  Macro F1:          0.4974
  Balanced Accuracy: 0.5173
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=7)
  Ictal         P=0.789  R=0.600  F1=0.682  (support=25, predicted=19)
  Interictal    P=0.934  R=0.944  F1=0.939  (support=1529, predicted=1545)
  Postictal     P=0.284  R=0.525  F1=0.369  (support=59, predicted=109)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
