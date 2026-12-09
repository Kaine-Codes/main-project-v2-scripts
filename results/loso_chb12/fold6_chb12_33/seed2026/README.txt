============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3676 (epoch 28)

--- Validation ---
  Macro F1:          0.3676
  Balanced Accuracy: 0.4916
  Preictal      P=0.051  R=0.044  F1=0.048  (support=45, predicted=39)
  Ictal         P=0.231  R=0.818  F1=0.360  (support=11, predicted=39)
  Interictal    P=0.899  R=0.760  F1=0.824  (support=688, predicted=582)
  Postictal     P=0.183  R=0.344  F1=0.239  (support=96, predicted=180)

--- Test ---
  Macro F1:          0.2601
  Balanced Accuracy: 0.2871
  Preictal      P=0.000  R=0.000  F1=0.000  (support=87, predicted=31)
  Ictal         P=0.156  R=0.238  F1=0.189  (support=21, predicted=32)
  Interictal    P=0.771  R=0.897  F1=0.829  (support=659, predicted=767)
  Postictal     P=0.083  R=0.013  F1=0.023  (support=75, predicted=12)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 28 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
