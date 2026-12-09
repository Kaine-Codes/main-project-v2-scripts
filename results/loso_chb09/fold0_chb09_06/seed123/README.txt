============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3945 (epoch 41)

--- Validation ---
  Macro F1:          0.3945
  Balanced Accuracy: 0.4398
  Preictal      P=0.128  R=0.037  F1=0.057  (support=135, predicted=39)
  Ictal         P=0.643  R=0.529  F1=0.581  (support=34, predicted=28)
  Interictal    P=0.973  R=0.813  F1=0.885  (support=10302, predicted=8605)
  Postictal     P=0.029  R=0.380  F1=0.054  (support=150, predicted=1949)

--- Test ---
  Macro F1:          0.2638
  Balanced Accuracy: 0.4353
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=545)
  Ictal         P=0.044  R=0.400  F1=0.079  (support=15, predicted=136)
  Interictal    P=0.988  R=0.848  F1=0.913  (support=11437, predicted=9812)
  Postictal     P=0.034  R=0.493  F1=0.063  (support=75, predicted=1102)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 41 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
