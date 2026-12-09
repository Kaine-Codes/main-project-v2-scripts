============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5768 (epoch 50)

--- Validation ---
  Macro F1:          0.5768
  Balanced Accuracy: 0.5623
  Preictal      P=0.044  R=0.067  F1=0.053  (support=105, predicted=159)
  Ictal         P=0.735  R=0.610  F1=0.667  (support=41, predicted=34)
  Interictal    P=0.909  R=0.880  F1=0.894  (support=1462, predicted=1415)
  Postictal     P=0.693  R=0.693  F1=0.693  (support=75, predicted=75)

--- Test ---
  Macro F1:          0.6599
  Balanced Accuracy: 0.6615
  Preictal      P=0.250  R=0.333  F1=0.286  (support=105, predicted=140)
  Ictal         P=0.938  R=0.536  F1=0.682  (support=28, predicted=16)
  Interictal    P=0.940  R=0.910  F1=0.925  (support=1472, predicted=1425)
  Postictal     P=0.657  R=0.867  F1=0.747  (support=75, predicted=99)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
