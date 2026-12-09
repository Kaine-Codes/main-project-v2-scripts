============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4986 (epoch 48)

--- Validation ---
  Macro F1:          0.4986
  Balanced Accuracy: 0.7048
  Preictal      P=0.280  R=0.662  F1=0.393  (support=68, predicted=161)
  Ictal         P=0.200  R=0.467  F1=0.280  (support=15, predicted=35)
  Interictal    P=0.986  R=0.904  F1=0.943  (support=3325, predicted=3050)
  Postictal     P=0.249  R=0.787  F1=0.378  (support=75, predicted=237)

--- Test ---
  Macro F1:          0.3979
  Balanced Accuracy: 0.6326
  Preictal      P=0.087  R=0.104  F1=0.095  (support=67, predicted=80)
  Ictal         P=0.127  R=0.500  F1=0.203  (support=16, predicted=63)
  Interictal    P=0.979  R=0.926  F1=0.952  (support=3367, predicted=3184)
  Postictal     P=0.206  R=1.000  F1=0.342  (support=32, predicted=155)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
