============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3460 (epoch 8)

--- Validation ---
  Macro F1:          0.3460
  Balanced Accuracy: 0.6151
  Preictal      P=0.008  R=0.500  F1=0.015  (support=68, predicted=4508)
  Ictal         P=0.041  R=0.400  F1=0.074  (support=15, predicted=147)
  Interictal    P=0.994  R=0.587  F1=0.738  (support=11437, predicted=6753)
  Postictal     P=0.390  R=0.973  F1=0.557  (support=75, predicted=187)

--- Test ---
  Macro F1:          0.3712
  Balanced Accuracy: 0.5637
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=102)
  Ictal         P=0.538  R=0.438  F1=0.483  (support=16, predicted=13)
  Interictal    P=0.994  R=0.865  F1=0.925  (support=7634, predicted=6646)
  Postictal     P=0.040  R=0.952  F1=0.077  (support=42, predicted=998)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 8 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
