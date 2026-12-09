============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5219 (epoch 9)

--- Validation ---
  Macro F1:          0.5219
  Balanced Accuracy: 0.5755
  Preictal      P=0.299  R=0.647  F1=0.409  (support=68, predicted=147)
  Ictal         P=0.700  R=0.500  F1=0.583  (support=14, predicted=10)
  Interictal    P=0.964  R=0.902  F1=0.932  (support=2453, predicted=2295)
  Postictal     P=0.120  R=0.253  F1=0.163  (support=75, predicted=158)

--- Test ---
  Macro F1:          0.4629
  Balanced Accuracy: 0.7772
  Preictal      P=0.084  R=1.000  F1=0.155  (support=67, predicted=800)
  Ictal         P=0.379  R=0.579  F1=0.458  (support=19, predicted=29)
  Interictal    P=0.996  R=0.637  F1=0.777  (support=2449, predicted=1566)
  Postictal     P=0.312  R=0.893  F1=0.462  (support=75, predicted=215)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 9 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
