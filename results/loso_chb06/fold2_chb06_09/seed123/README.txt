============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2876 (epoch 46)

--- Validation ---
  Macro F1:          0.2876
  Balanced Accuracy: 0.4271
  Preictal      P=0.003  R=0.026  F1=0.005  (support=77, predicted=664)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=11)
  Interictal    P=0.983  R=0.802  F1=0.883  (support=5149, predicted=4205)
  Postictal     P=0.153  R=0.880  F1=0.261  (support=75, predicted=430)

--- Test ---
  Macro F1:          0.3315
  Balanced Accuracy: 0.4745
  Preictal      P=0.046  R=0.149  F1=0.070  (support=67, predicted=217)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=10, predicted=1)
  Interictal    P=0.984  R=0.909  F1=0.945  (support=5158, predicted=4761)
  Postictal     P=0.190  R=0.840  F1=0.310  (support=75, predicted=331)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
