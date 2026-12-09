============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4911 (epoch 27)

--- Validation ---
  Macro F1:          0.4911
  Balanced Accuracy: 0.5806
  Preictal      P=0.153  R=0.284  F1=0.199  (support=67, predicted=124)
  Ictal         P=0.205  R=0.585  F1=0.304  (support=41, predicted=117)
  Interictal    P=0.943  R=0.853  F1=0.896  (support=1500, predicted=1358)
  Postictal     P=0.536  R=0.600  F1=0.566  (support=75, predicted=84)

--- Test ---
  Macro F1:          0.6064
  Balanced Accuracy: 0.6557
  Preictal      P=0.115  R=0.179  F1=0.140  (support=67, predicted=104)
  Ictal         P=0.415  R=0.607  F1=0.493  (support=28, predicted=41)
  Interictal    P=0.955  R=0.917  F1=0.935  (support=1510, predicted=1449)
  Postictal     P=0.802  R=0.920  F1=0.857  (support=75, predicted=86)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 27 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
