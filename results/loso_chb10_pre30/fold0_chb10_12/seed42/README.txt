============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4482 (epoch 50)

--- Validation ---
  Macro F1:          0.4482
  Balanced Accuracy: 0.6135
  Preictal      P=0.036  R=0.048  F1=0.041  (support=105, predicted=137)
  Ictal         P=0.615  R=0.500  F1=0.552  (support=16, predicted=13)
  Interictal    P=0.966  R=0.906  F1=0.935  (support=3329, predicted=3122)
  Postictal     P=0.152  R=1.000  F1=0.264  (support=32, predicted=210)

--- Test ---
  Macro F1:          0.3927
  Balanced Accuracy: 0.3561
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=46)
  Ictal         P=0.750  R=0.250  F1=0.375  (support=12, predicted=4)
  Interictal    P=0.949  R=0.974  F1=0.961  (support=3291, predicted=3380)
  Postictal     P=0.283  R=0.200  F1=0.234  (support=75, predicted=53)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
