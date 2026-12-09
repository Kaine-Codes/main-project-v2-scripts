============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4090 (epoch 7)

--- Validation ---
  Macro F1:          0.4090
  Balanced Accuracy: 0.6413
  Preictal      P=0.197  R=0.371  F1=0.257  (support=105, predicted=198)
  Ictal         P=0.500  R=0.500  F1=0.500  (support=16, predicted=16)
  Interictal    P=0.970  R=0.694  F1=0.809  (support=3329, predicted=2381)
  Postictal     P=0.036  R=1.000  F1=0.070  (support=32, predicted=887)

--- Test ---
  Macro F1:          0.3104
  Balanced Accuracy: 0.2826
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=197)
  Ictal         P=1.000  R=0.167  F1=0.286  (support=12, predicted=2)
  Interictal    P=0.941  R=0.884  F1=0.912  (support=3291, predicted=3089)
  Postictal     P=0.031  R=0.080  F1=0.044  (support=75, predicted=195)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 7 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
