============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4122 (epoch 20)

--- Validation ---
  Macro F1:          0.4122
  Balanced Accuracy: 0.4194
  Preictal      P=0.074  R=0.156  F1=0.100  (support=45, predicted=95)
  Ictal         P=0.545  R=0.545  F1=0.545  (support=11, predicted=11)
  Interictal    P=0.883  R=0.799  F1=0.839  (support=688, predicted=623)
  Postictal     P=0.153  R=0.177  F1=0.164  (support=96, predicted=111)

--- Test ---
  Macro F1:          0.2458
  Balanced Accuracy: 0.2342
  Preictal      P=0.000  R=0.000  F1=0.000  (support=87, predicted=113)
  Ictal         P=0.400  R=0.095  F1=0.154  (support=21, predicted=5)
  Interictal    P=0.750  R=0.815  F1=0.781  (support=659, predicted=716)
  Postictal     P=0.250  R=0.027  F1=0.048  (support=75, predicted=8)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
