============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4194 (epoch 24)

--- Validation ---
  Macro F1:          0.4194
  Balanced Accuracy: 0.3666
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=96)
  Ictal         P=1.000  R=0.357  F1=0.526  (support=14, predicted=5)
  Interictal    P=0.958  R=0.962  F1=0.960  (support=3325, predicted=3341)
  Postictal     P=0.275  R=0.147  F1=0.191  (support=75, predicted=40)

--- Test ---
  Macro F1:          0.4937
  Balanced Accuracy: 0.6969
  Preictal      P=0.155  R=0.544  F1=0.242  (support=68, predicted=238)
  Ictal         P=0.412  R=0.467  F1=0.438  (support=15, predicted=17)
  Interictal    P=0.985  R=0.870  F1=0.924  (support=3325, predicted=2937)
  Postictal     P=0.234  R=0.907  F1=0.372  (support=75, predicted=291)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 24 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
