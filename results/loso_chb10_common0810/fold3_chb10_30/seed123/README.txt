============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6853 (epoch 25)

--- Validation ---
  Macro F1:          0.6853
  Balanced Accuracy: 0.6780
  Preictal      P=0.545  R=0.269  F1=0.360  (support=67, predicted=33)
  Ictal         P=0.750  R=0.529  F1=0.621  (support=17, predicted=12)
  Interictal    P=0.976  R=0.980  F1=0.978  (support=2454, predicted=2464)
  Postictal     P=0.673  R=0.933  F1=0.782  (support=75, predicted=104)

--- Test ---
  Macro F1:          0.3176
  Balanced Accuracy: 0.2882
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=121)
  Ictal         P=0.333  R=0.071  F1=0.118  (support=14, predicted=3)
  Interictal    P=0.957  R=0.961  F1=0.959  (support=3325, predicted=3340)
  Postictal     P=0.500  R=0.120  F1=0.194  (support=75, predicted=18)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 25 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
