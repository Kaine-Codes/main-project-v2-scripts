============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4619 (epoch 48)

--- Validation ---
  Macro F1:          0.4619
  Balanced Accuracy: 0.5998
  Preictal      P=0.103  R=0.221  F1=0.140  (support=68, predicted=146)
  Ictal         P=0.556  R=0.333  F1=0.417  (support=15, predicted=9)
  Interictal    P=0.980  R=0.885  F1=0.930  (support=3325, predicted=3004)
  Postictal     P=0.222  R=0.960  F1=0.361  (support=75, predicted=324)

--- Test ---
  Macro F1:          0.3455
  Balanced Accuracy: 0.6153
  Preictal      P=0.069  R=0.224  F1=0.106  (support=67, predicted=217)
  Ictal         P=0.267  R=0.500  F1=0.348  (support=16, predicted=30)
  Interictal    P=0.977  R=0.737  F1=0.840  (support=3367, predicted=2541)
  Postictal     P=0.046  R=1.000  F1=0.088  (support=32, predicted=694)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
