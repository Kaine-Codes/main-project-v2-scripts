============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6656 (epoch 10)

--- Validation ---
  Macro F1:          0.6656
  Balanced Accuracy: 0.7161
  Preictal      P=0.218  R=0.478  F1=0.299  (support=67, predicted=147)
  Ictal         P=0.900  R=0.529  F1=0.667  (support=17, predicted=10)
  Interictal    P=0.981  R=0.937  F1=0.959  (support=2454, predicted=2344)
  Postictal     P=0.616  R=0.920  F1=0.738  (support=75, predicted=112)

--- Test ---
  Macro F1:          0.4701
  Balanced Accuracy: 0.4225
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=79)
  Ictal         P=1.000  R=0.500  F1=0.667  (support=14, predicted=7)
  Interictal    P=0.960  R=0.963  F1=0.962  (support=3325, predicted=3336)
  Postictal     P=0.283  R=0.227  F1=0.252  (support=75, predicted=60)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
