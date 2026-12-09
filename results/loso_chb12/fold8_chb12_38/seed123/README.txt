============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4278 (epoch 10)

--- Validation ---
  Macro F1:          0.4278
  Balanced Accuracy: 0.3959
  Preictal      P=0.545  R=0.342  F1=0.420  (support=193, predicted=121)
  Ictal         P=0.750  R=0.211  F1=0.329  (support=57, predicted=16)
  Interictal    P=0.699  R=0.938  F1=0.801  (support=515, predicted=691)
  Postictal     P=0.583  R=0.093  F1=0.161  (support=75, predicted=12)

--- Test ---
  Macro F1:          0.2954
  Balanced Accuracy: 0.2873
  Preictal      P=0.207  R=0.210  F1=0.208  (support=167, predicted=169)
  Ictal         P=0.345  R=0.159  F1=0.217  (support=63, predicted=29)
  Interictal    P=0.735  R=0.704  F1=0.719  (support=584, predicted=559)
  Postictal     P=0.024  R=0.077  F1=0.037  (support=26, predicted=83)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
