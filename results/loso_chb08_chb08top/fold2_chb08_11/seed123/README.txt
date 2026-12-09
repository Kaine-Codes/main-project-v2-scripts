============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5457 (epoch 18)

--- Validation ---
  Macro F1:          0.5457
  Balanced Accuracy: 0.5836
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=15)
  Ictal         P=0.606  R=0.714  F1=0.656  (support=28, predicted=33)
  Interictal    P=0.938  R=0.954  F1=0.946  (support=1510, predicted=1535)
  Postictal     P=0.515  R=0.667  F1=0.581  (support=75, predicted=97)

--- Test ---
  Macro F1:          0.5031
  Balanced Accuracy: 0.4944
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=0)
  Ictal         P=0.696  R=0.640  F1=0.667  (support=25, predicted=23)
  Interictal    P=0.933  R=0.982  F1=0.957  (support=1529, predicted=1608)
  Postictal     P=0.429  R=0.356  F1=0.389  (support=59, predicted=49)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 18 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
