============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5387 (epoch 13)

--- Validation ---
  Macro F1:          0.5387
  Balanced Accuracy: 0.7417
  Preictal      P=0.195  R=0.791  F1=0.313  (support=67, predicted=272)
  Ictal         P=0.478  R=0.537  F1=0.506  (support=41, predicted=46)
  Interictal    P=0.977  R=0.759  F1=0.854  (support=1500, predicted=1166)
  Postictal     P=0.332  R=0.880  F1=0.482  (support=75, predicted=199)

--- Test ---
  Macro F1:          0.5878
  Balanced Accuracy: 0.7150
  Preictal      P=0.150  R=0.463  F1=0.227  (support=67, predicted=206)
  Ictal         P=0.850  R=0.607  F1=0.708  (support=28, predicted=20)
  Interictal    P=0.967  R=0.803  F1=0.878  (support=1510, predicted=1254)
  Postictal     P=0.370  R=0.987  F1=0.538  (support=75, predicted=200)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 13 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
