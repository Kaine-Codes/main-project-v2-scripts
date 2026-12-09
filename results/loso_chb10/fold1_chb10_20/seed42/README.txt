============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5516 (epoch 46)

--- Validation ---
  Macro F1:          0.5516
  Balanced Accuracy: 0.7019
  Preictal      P=0.175  R=0.397  F1=0.243  (support=68, predicted=154)
  Ictal         P=0.667  R=0.533  F1=0.593  (support=15, predicted=12)
  Interictal    P=0.985  R=0.904  F1=0.943  (support=3325, predicted=3051)
  Postictal     P=0.274  R=0.973  F1=0.428  (support=75, predicted=266)

--- Test ---
  Macro F1:          0.3486
  Balanced Accuracy: 0.5983
  Preictal      P=0.045  R=0.060  F1=0.051  (support=67, predicted=89)
  Ictal         P=0.235  R=0.500  F1=0.320  (support=16, predicted=34)
  Interictal    P=0.975  R=0.833  F1=0.899  (support=3367, predicted=2877)
  Postictal     P=0.066  R=1.000  F1=0.125  (support=32, predicted=482)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
