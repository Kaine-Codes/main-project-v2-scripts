============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5579 (epoch 25)

--- Validation ---
  Macro F1:          0.5579
  Balanced Accuracy: 0.5705
  Preictal      P=0.093  R=0.075  F1=0.083  (support=67, predicted=54)
  Ictal         P=0.600  R=0.643  F1=0.621  (support=28, predicted=30)
  Interictal    P=0.937  R=0.938  F1=0.937  (support=1510, predicted=1512)
  Postictal     P=0.560  R=0.627  F1=0.591  (support=75, predicted=84)

--- Test ---
  Macro F1:          0.4793
  Balanced Accuracy: 0.4719
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=0)
  Ictal         P=0.727  R=0.640  F1=0.681  (support=25, predicted=22)
  Interictal    P=0.931  R=0.976  F1=0.953  (support=1529, predicted=1604)
  Postictal     P=0.296  R=0.271  F1=0.283  (support=59, predicted=54)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 25 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
