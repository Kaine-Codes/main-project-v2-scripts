============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4243 (epoch 46)

--- Validation ---
  Macro F1:          0.4243
  Balanced Accuracy: 0.7045
  Preictal      P=0.201  R=0.418  F1=0.272  (support=67, predicted=139)
  Ictal         P=0.140  R=0.500  F1=0.219  (support=16, predicted=57)
  Interictal    P=0.985  R=0.900  F1=0.941  (support=3367, predicted=3077)
  Postictal     P=0.153  R=1.000  F1=0.266  (support=32, predicted=209)

--- Test ---
  Macro F1:          0.3297
  Balanced Accuracy: 0.3161
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=76)
  Ictal         P=0.444  R=0.333  F1=0.381  (support=12, predicted=9)
  Interictal    P=0.953  R=0.891  F1=0.921  (support=3329, predicted=3114)
  Postictal     P=0.011  R=0.040  F1=0.017  (support=75, predicted=284)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
