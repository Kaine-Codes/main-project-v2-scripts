============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4479 (epoch 50)

--- Validation ---
  Macro F1:          0.4479
  Balanced Accuracy: 0.4410
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=28)
  Ictal         P=0.875  R=0.677  F1=0.764  (support=31, predicted=24)
  Interictal    P=0.917  R=0.898  F1=0.908  (support=1573, predicted=1541)
  Postictal     P=0.088  R=0.188  F1=0.120  (support=69, predicted=147)

--- Test ---
  Macro F1:          0.5362
  Balanced Accuracy: 0.5345
  Preictal      P=0.011  R=0.029  F1=0.016  (support=68, predicted=177)
  Ictal         P=0.741  R=0.690  F1=0.714  (support=29, predicted=27)
  Interictal    P=0.929  R=0.859  F1=0.893  (support=1568, predicted=1450)
  Postictal     P=0.488  R=0.560  F1=0.522  (support=75, predicted=86)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
