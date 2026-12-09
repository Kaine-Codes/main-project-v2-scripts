============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5588 (epoch 37)

--- Validation ---
  Macro F1:          0.5588
  Balanced Accuracy: 0.7519
  Preictal      P=0.140  R=0.828  F1=0.239  (support=128, predicted=759)
  Ictal         P=0.303  R=0.526  F1=0.385  (support=19, predicted=33)
  Interictal    P=0.985  R=0.706  F1=0.823  (support=2388, predicted=1713)
  Postictal     P=0.676  R=0.947  F1=0.789  (support=75, predicted=105)

--- Test ---
  Macro F1:          0.5854
  Balanced Accuracy: 0.6268
  Preictal      P=0.269  R=0.695  F1=0.388  (support=105, predicted=271)
  Ictal         P=0.900  R=0.529  F1=0.667  (support=17, predicted=10)
  Interictal    P=0.964  R=0.896  F1=0.929  (support=2416, predicted=2245)
  Postictal     P=0.333  R=0.387  F1=0.358  (support=75, predicted=87)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 37 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
