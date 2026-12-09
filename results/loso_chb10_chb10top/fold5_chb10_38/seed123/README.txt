============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5466 (epoch 42)

--- Validation ---
  Macro F1:          0.5466
  Balanced Accuracy: 0.5089
  Preictal      P=0.184  R=0.412  F1=0.255  (support=68, predicted=152)
  Ictal         P=1.000  R=0.357  F1=0.526  (support=14, predicted=5)
  Interictal    P=0.959  R=0.947  F1=0.953  (support=2453, predicted=2422)
  Postictal     P=0.774  R=0.320  F1=0.453  (support=75, predicted=31)

--- Test ---
  Macro F1:          0.4837
  Balanced Accuracy: 0.8036
  Preictal      P=0.082  R=0.985  F1=0.151  (support=67, predicted=807)
  Ictal         P=0.113  R=0.579  F1=0.190  (support=19, predicted=97)
  Interictal    P=0.999  R=0.650  F1=0.788  (support=2449, predicted=1595)
  Postictal     P=0.676  R=1.000  F1=0.806  (support=75, predicted=111)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
