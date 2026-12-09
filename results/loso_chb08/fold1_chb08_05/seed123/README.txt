============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6669 (epoch 29)

--- Validation ---
  Macro F1:          0.6669
  Balanced Accuracy: 0.6696
  Preictal      P=0.282  R=0.463  F1=0.350  (support=67, predicted=110)
  Ictal         P=0.654  R=0.680  F1=0.667  (support=25, predicted=26)
  Interictal    P=0.959  R=0.942  F1=0.951  (support=1529, predicted=1503)
  Postictal     P=0.854  R=0.593  F1=0.700  (support=59, predicted=41)

--- Test ---
  Macro F1:          0.4971
  Balanced Accuracy: 0.5772
  Preictal      P=0.460  R=0.343  F1=0.393  (support=67, predicted=50)
  Ictal         P=0.280  R=0.742  F1=0.407  (support=31, predicted=82)
  Interictal    P=0.961  R=0.919  F1=0.940  (support=1513, predicted=1448)
  Postictal     P=0.210  R=0.304  F1=0.249  (support=69, predicted=100)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 29 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
