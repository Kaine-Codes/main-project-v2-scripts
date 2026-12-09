============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5734 (epoch 48)

--- Validation ---
  Macro F1:          0.5734
  Balanced Accuracy: 0.6170
  Preictal      P=0.262  R=0.800  F1=0.394  (support=105, predicted=321)
  Ictal         P=0.818  R=0.621  F1=0.706  (support=29, predicted=22)
  Interictal    P=0.937  R=0.834  F1=0.883  (support=1471, predicted=1309)
  Postictal     P=0.571  R=0.213  F1=0.311  (support=75, predicted=28)

--- Test ---
  Macro F1:          0.4739
  Balanced Accuracy: 0.5503
  Preictal      P=0.069  R=0.248  F1=0.108  (support=105, predicted=376)
  Ictal         P=0.415  R=0.537  F1=0.468  (support=41, predicted=53)
  Interictal    P=0.905  R=0.697  F1=0.787  (support=1462, predicted=1126)
  Postictal     P=0.422  R=0.720  F1=0.532  (support=75, predicted=128)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
