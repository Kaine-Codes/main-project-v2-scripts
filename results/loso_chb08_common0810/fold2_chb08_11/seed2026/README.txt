============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5982 (epoch 47)

--- Validation ---
  Macro F1:          0.5982
  Balanced Accuracy: 0.5673
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=15)
  Ictal         P=0.905  R=0.679  F1=0.776  (support=28, predicted=21)
  Interictal    P=0.934  R=0.977  F1=0.955  (support=1510, predicted=1580)
  Postictal     P=0.719  R=0.613  F1=0.662  (support=75, predicted=64)

--- Test ---
  Macro F1:          0.5382
  Balanced Accuracy: 0.4961
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=2)
  Ictal         P=0.750  R=0.600  F1=0.667  (support=25, predicted=20)
  Interictal    P=0.934  R=0.995  F1=0.963  (support=1529, predicted=1629)
  Postictal     P=0.793  R=0.390  F1=0.523  (support=59, predicted=29)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
