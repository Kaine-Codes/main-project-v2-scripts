============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4192 (epoch 44)

--- Validation ---
  Macro F1:          0.4192
  Balanced Accuracy: 0.3631
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=105)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.949  R=0.962  F1=0.955  (support=3291, predicted=3338)
  Postictal     P=0.486  R=0.240  F1=0.321  (support=75, predicted=37)

--- Test ---
  Macro F1:          0.5682
  Balanced Accuracy: 0.4936
  Preictal      P=0.639  R=0.438  F1=0.520  (support=105, predicted=72)
  Ictal         P=1.000  R=0.357  F1=0.526  (support=14, predicted=5)
  Interictal    P=0.949  R=0.979  F1=0.964  (support=2416, predicted=2494)
  Postictal     P=0.385  R=0.200  F1=0.263  (support=75, predicted=39)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
