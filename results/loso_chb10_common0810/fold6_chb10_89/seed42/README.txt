============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3634 (epoch 17)

--- Validation ---
  Macro F1:          0.3634
  Balanced Accuracy: 0.3476
  Preictal      P=0.047  R=0.179  F1=0.075  (support=67, predicted=253)
  Ictal         P=0.800  R=0.333  F1=0.471  (support=12, predicted=5)
  Interictal    P=0.954  R=0.838  F1=0.892  (support=3329, predicted=2924)
  Postictal     P=0.010  R=0.040  F1=0.016  (support=75, predicted=301)

--- Test ---
  Macro F1:          0.4263
  Balanced Accuracy: 0.4968
  Preictal      P=0.301  R=0.603  F1=0.402  (support=68, predicted=136)
  Ictal         P=0.238  R=0.357  F1=0.286  (support=14, predicted=21)
  Interictal    P=0.962  R=0.907  F1=0.934  (support=2453, predicted=2314)
  Postictal     P=0.065  R=0.120  F1=0.084  (support=75, predicted=139)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 17 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
