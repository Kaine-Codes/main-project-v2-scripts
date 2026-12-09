============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3282 (epoch 10)

--- Validation ---
  Macro F1:          0.3282
  Balanced Accuracy: 0.6333
  Preictal      P=0.008  R=0.647  F1=0.017  (support=68, predicted=5219)
  Ictal         P=0.136  R=0.400  F1=0.203  (support=15, predicted=44)
  Interictal    P=0.995  R=0.526  F1=0.688  (support=11437, predicted=6051)
  Postictal     P=0.256  R=0.960  F1=0.404  (support=75, predicted=281)

--- Test ---
  Macro F1:          0.3724
  Balanced Accuracy: 0.5688
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=48)
  Ictal         P=0.545  R=0.375  F1=0.444  (support=16, predicted=11)
  Interictal    P=0.997  R=0.900  F1=0.946  (support=7634, predicted=6895)
  Postictal     P=0.052  R=1.000  F1=0.099  (support=42, predicted=805)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
