============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5527 (epoch 39)

--- Validation ---
  Macro F1:          0.5527
  Balanced Accuracy: 0.6372
  Preictal      P=0.114  R=0.313  F1=0.167  (support=67, predicted=185)
  Ictal         P=0.629  R=0.537  F1=0.579  (support=41, predicted=35)
  Interictal    P=0.950  R=0.832  F1=0.887  (support=1500, predicted=1313)
  Postictal     P=0.433  R=0.867  F1=0.578  (support=75, predicted=150)

--- Test ---
  Macro F1:          0.5694
  Balanced Accuracy: 0.6503
  Preictal      P=0.100  R=0.164  F1=0.124  (support=67, predicted=110)
  Ictal         P=0.762  R=0.571  F1=0.653  (support=28, predicted=21)
  Interictal    P=0.953  R=0.866  F1=0.907  (support=1510, predicted=1371)
  Postictal     P=0.421  R=1.000  F1=0.593  (support=75, predicted=178)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
