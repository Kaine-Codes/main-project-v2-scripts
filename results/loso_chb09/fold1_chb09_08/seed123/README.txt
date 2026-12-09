============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2530 (epoch 47)

--- Validation ---
  Macro F1:          0.2530
  Balanced Accuracy: 0.5008
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=197)
  Ictal         P=0.235  R=0.500  F1=0.320  (support=16, predicted=34)
  Interictal    P=0.999  R=0.503  F1=0.669  (support=7634, predicted=3844)
  Postictal     P=0.011  R=1.000  F1=0.023  (support=42, predicted=3684)

--- Test ---
  Macro F1:          0.3296
  Balanced Accuracy: 0.5539
  Preictal      P=0.047  R=0.081  F1=0.060  (support=135, predicted=233)
  Ictal         P=0.340  R=0.500  F1=0.405  (support=34, predicted=50)
  Interictal    P=0.979  R=0.641  F1=0.775  (support=10302, predicted=6741)
  Postictal     P=0.041  R=0.993  F1=0.080  (support=150, predicted=3597)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
