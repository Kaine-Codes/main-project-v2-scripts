============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3379 (epoch 19)

--- Validation ---
  Macro F1:          0.3379
  Balanced Accuracy: 0.5991
  Preictal      P=0.041  R=0.500  F1=0.076  (support=26, predicted=317)
  Ictal         P=0.111  R=0.111  F1=0.111  (support=9, predicted=9)
  Interictal    P=0.992  R=0.799  F1=0.885  (support=3430, predicted=2760)
  Postictal     P=0.163  R=0.987  F1=0.280  (support=75, predicted=454)

--- Test ---
  Macro F1:          0.2423
  Balanced Accuracy: 0.4006
  Preictal      P=0.003  R=0.039  F1=0.005  (support=77, predicted=1045)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=27)
  Interictal    P=0.982  R=0.670  F1=0.797  (support=5149, predicted=3512)
  Postictal     P=0.092  R=0.893  F1=0.167  (support=75, predicted=726)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 19 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
