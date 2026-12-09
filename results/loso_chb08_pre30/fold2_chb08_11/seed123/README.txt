============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5521 (epoch 42)

--- Validation ---
  Macro F1:          0.5521
  Balanced Accuracy: 0.5152
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=35)
  Ictal         P=0.792  R=0.679  F1=0.731  (support=28, predicted=24)
  Interictal    P=0.901  R=0.969  F1=0.934  (support=1472, predicted=1582)
  Postictal     P=0.795  R=0.413  F1=0.544  (support=75, predicted=39)

--- Test ---
  Macro F1:          0.5275
  Balanced Accuracy: 0.4888
  Preictal      P=0.000  R=0.000  F1=0.000  (support=104, predicted=0)
  Ictal         P=0.682  R=0.600  F1=0.638  (support=25, predicted=22)
  Interictal    P=0.911  R=0.999  F1=0.953  (support=1492, predicted=1636)
  Postictal     P=0.955  R=0.356  F1=0.519  (support=59, predicted=22)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
