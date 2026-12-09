============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6079 (epoch 25)

--- Validation ---
  Macro F1:          0.6079
  Balanced Accuracy: 0.6837
  Preictal      P=0.299  R=0.343  F1=0.319  (support=67, predicted=77)
  Ictal         P=0.500  R=0.683  F1=0.577  (support=41, predicted=56)
  Interictal    P=0.956  R=0.909  F1=0.932  (support=1500, predicted=1426)
  Postictal     P=0.484  R=0.800  F1=0.603  (support=75, predicted=124)

--- Test ---
  Macro F1:          0.5743
  Balanced Accuracy: 0.6492
  Preictal      P=0.071  R=0.119  F1=0.089  (support=67, predicted=112)
  Ictal         P=0.586  R=0.607  F1=0.596  (support=28, predicted=29)
  Interictal    P=0.952  R=0.883  F1=0.917  (support=1510, predicted=1401)
  Postictal     P=0.536  R=0.987  F1=0.695  (support=75, predicted=138)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 25 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
