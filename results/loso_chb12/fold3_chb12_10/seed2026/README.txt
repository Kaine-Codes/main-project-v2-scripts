============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3797 (epoch 6)

--- Validation ---
  Macro F1:          0.3797
  Balanced Accuracy: 0.3602
  Preictal      P=0.300  R=0.397  F1=0.342  (support=68, predicted=90)
  Ictal         P=1.000  R=0.167  F1=0.286  (support=12, predicted=2)
  Interictal    P=0.860  R=0.824  F1=0.842  (support=539, predicted=516)
  Postictal     P=0.047  R=0.053  F1=0.050  (support=75, predicted=86)

--- Test ---
  Macro F1:          0.3768
  Balanced Accuracy: 0.4090
  Preictal      P=0.171  R=0.538  F1=0.259  (support=52, predicted=164)
  Ictal         P=0.471  R=0.308  F1=0.372  (support=26, predicted=17)
  Interictal    P=0.988  R=0.710  F1=0.826  (support=689, predicted=495)
  Postictal     P=0.036  R=0.080  F1=0.050  (support=75, predicted=166)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 6 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
