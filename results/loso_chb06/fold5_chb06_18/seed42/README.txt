============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3096 (epoch 46)

--- Validation ---
  Macro F1:          0.3096
  Balanced Accuracy: 0.3228
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=777)
  Ictal         P=0.028  R=0.100  F1=0.043  (support=10, predicted=36)
  Interictal    P=0.956  R=0.738  F1=0.833  (support=3388, predicted=2614)
  Postictal     P=0.301  R=0.453  F1=0.362  (support=75, predicted=113)

--- Test ---
  Macro F1:          0.3852
  Balanced Accuracy: 0.3887
  Preictal      P=0.101  R=0.324  F1=0.154  (support=68, predicted=217)
  Ictal         P=0.250  R=0.111  F1=0.154  (support=9, predicted=4)
  Interictal    P=0.942  R=0.834  F1=0.885  (support=1219, predicted=1080)
  Postictal     P=0.444  R=0.286  F1=0.348  (support=14, predicted=9)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
