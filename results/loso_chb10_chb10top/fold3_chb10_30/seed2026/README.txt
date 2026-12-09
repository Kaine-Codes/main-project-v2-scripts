============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6698 (epoch 45)

--- Validation ---
  Macro F1:          0.6698
  Balanced Accuracy: 0.6935
  Preictal      P=0.279  R=0.284  F1=0.281  (support=67, predicted=68)
  Ictal         P=1.000  R=0.529  F1=0.692  (support=17, predicted=9)
  Interictal    P=0.980  R=0.961  F1=0.970  (support=2454, predicted=2407)
  Postictal     P=0.581  R=1.000  F1=0.735  (support=75, predicted=129)

--- Test ---
  Macro F1:          0.4284
  Balanced Accuracy: 0.3666
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=61)
  Ictal         P=0.800  R=0.286  F1=0.421  (support=14, predicted=5)
  Interictal    P=0.960  R=0.981  F1=0.970  (support=3325, predicted=3398)
  Postictal     P=0.833  R=0.200  F1=0.323  (support=75, predicted=18)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
