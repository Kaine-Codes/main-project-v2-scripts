============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4700 (epoch 45)

--- Validation ---
  Macro F1:          0.4700
  Balanced Accuracy: 0.6338
  Preictal      P=0.198  R=0.353  F1=0.254  (support=68, predicted=121)
  Ictal         P=0.455  R=0.333  F1=0.385  (support=15, predicted=11)
  Interictal    P=0.983  R=0.876  F1=0.926  (support=3325, predicted=2963)
  Postictal     P=0.188  R=0.973  F1=0.315  (support=75, predicted=388)

--- Test ---
  Macro F1:          0.3149
  Balanced Accuracy: 0.5763
  Preictal      P=0.013  R=0.045  F1=0.020  (support=67, predicted=232)
  Ictal         P=0.195  R=0.500  F1=0.281  (support=16, predicted=41)
  Interictal    P=0.973  R=0.761  F1=0.854  (support=3367, predicted=2633)
  Postictal     P=0.056  R=1.000  F1=0.105  (support=32, predicted=576)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 45 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
