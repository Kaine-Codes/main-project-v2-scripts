============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4531 (epoch 16)

--- Validation ---
  Macro F1:          0.4531
  Balanced Accuracy: 0.4754
  Preictal      P=0.100  R=0.114  F1=0.107  (support=105, predicted=120)
  Ictal         P=0.606  R=0.645  F1=0.625  (support=31, predicted=33)
  Interictal    P=0.896  R=0.852  F1=0.874  (support=1475, predicted=1403)
  Postictal     P=0.161  R=0.290  F1=0.207  (support=69, predicted=124)

--- Test ---
  Macro F1:          0.5318
  Balanced Accuracy: 0.5449
  Preictal      P=0.060  R=0.171  F1=0.089  (support=105, predicted=300)
  Ictal         P=0.727  R=0.552  F1=0.627  (support=29, predicted=22)
  Interictal    P=0.910  R=0.776  F1=0.838  (support=1471, predicted=1255)
  Postictal     P=0.495  R=0.680  F1=0.573  (support=75, predicted=103)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 16 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
