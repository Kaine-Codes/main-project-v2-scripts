============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5140 (epoch 39)

--- Validation ---
  Macro F1:          0.5140
  Balanced Accuracy: 0.4969
  Preictal      P=0.000  R=0.000  F1=0.000  (support=135, predicted=996)
  Ictal         P=0.680  R=0.500  F1=0.576  (support=34, predicted=25)
  Interictal    P=0.977  R=0.894  F1=0.934  (support=10302, predicted=9424)
  Postictal     P=0.506  R=0.593  F1=0.546  (support=150, predicted=176)

--- Test ---
  Macro F1:          0.3813
  Balanced Accuracy: 0.5318
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=278)
  Ictal         P=0.041  R=0.400  F1=0.074  (support=15, predicted=148)
  Interictal    P=0.991  R=0.954  F1=0.972  (support=11437, predicted=11002)
  Postictal     P=0.347  R=0.773  F1=0.479  (support=75, predicted=167)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
