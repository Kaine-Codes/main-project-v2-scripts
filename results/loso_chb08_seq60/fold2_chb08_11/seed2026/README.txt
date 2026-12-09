============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5750 (epoch 47)

--- Validation ---
  Macro F1:          0.5750
  Balanced Accuracy: 0.5640
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=57)
  Ictal         P=1.000  R=0.643  F1=0.783  (support=28, predicted=18)
  Interictal    P=0.936  R=0.933  F1=0.935  (support=1570, predicted=1565)
  Postictal     P=0.510  R=0.680  F1=0.583  (support=75, predicted=100)

--- Test ---
  Macro F1:          0.5170
  Balanced Accuracy: 0.5194
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=4)
  Ictal         P=0.750  R=0.600  F1=0.667  (support=25, predicted=20)
  Interictal    P=0.938  R=0.969  F1=0.954  (support=1589, predicted=1641)
  Postictal     P=0.400  R=0.508  F1=0.448  (support=59, predicted=75)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
