============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5740 (epoch 45)

--- Validation ---
  Macro F1:          0.5740
  Balanced Accuracy: 0.6495
  Preictal      P=0.230  R=0.500  F1=0.315  (support=68, predicted=148)
  Ictal         P=1.000  R=0.467  F1=0.636  (support=15, predicted=7)
  Interictal    P=0.981  R=0.925  F1=0.952  (support=3325, predicted=3133)
  Postictal     P=0.272  R=0.707  F1=0.393  (support=75, predicted=195)

--- Test ---
  Macro F1:          0.4302
  Balanced Accuracy: 0.6939
  Preictal      P=0.207  R=0.433  F1=0.280  (support=67, predicted=140)
  Ictal         P=0.151  R=0.500  F1=0.232  (support=16, predicted=53)
  Interictal    P=0.985  R=0.905  F1=0.943  (support=3367, predicted=3095)
  Postictal     P=0.155  R=0.938  F1=0.265  (support=32, predicted=194)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
