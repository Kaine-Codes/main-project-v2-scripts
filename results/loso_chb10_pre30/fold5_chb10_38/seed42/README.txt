============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5848 (epoch 16)

--- Validation ---
  Macro F1:          0.5848
  Balanced Accuracy: 0.5938
  Preictal      P=0.503  R=0.714  F1=0.591  (support=105, predicted=149)
  Ictal         P=0.545  R=0.429  F1=0.480  (support=14, predicted=11)
  Interictal    P=0.963  R=0.952  F1=0.958  (support=2416, predicted=2390)
  Postictal     P=0.350  R=0.280  F1=0.311  (support=75, predicted=60)

--- Test ---
  Macro F1:          0.5088
  Balanced Accuracy: 0.7990
  Preictal      P=0.163  R=0.984  F1=0.279  (support=128, predicted=775)
  Ictal         P=0.314  R=0.579  F1=0.407  (support=19, predicted=35)
  Interictal    P=0.997  R=0.673  F1=0.803  (support=2388, predicted=1611)
  Postictal     P=0.381  R=0.960  F1=0.545  (support=75, predicted=189)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 16 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
