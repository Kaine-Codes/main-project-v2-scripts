============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5402 (epoch 39)

--- Validation ---
  Macro F1:          0.5402
  Balanced Accuracy: 0.6200
  Preictal      P=0.211  R=0.618  F1=0.315  (support=68, predicted=199)
  Ictal         P=0.538  R=0.724  F1=0.618  (support=29, predicted=39)
  Interictal    P=0.943  R=0.871  F1=0.906  (support=1508, predicted=1393)
  Postictal     P=0.408  R=0.267  F1=0.323  (support=75, predicted=49)

--- Test ---
  Macro F1:          0.4285
  Balanced Accuracy: 0.5242
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=104)
  Ictal         P=0.286  R=0.585  F1=0.384  (support=41, predicted=84)
  Interictal    P=0.927  R=0.831  F1=0.877  (support=1500, predicted=1345)
  Postictal     P=0.340  R=0.680  F1=0.453  (support=75, predicted=150)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
