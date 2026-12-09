============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3628 (epoch 25)

--- Validation ---
  Macro F1:          0.3628
  Balanced Accuracy: 0.5593
  Preictal      P=0.045  R=0.075  F1=0.056  (support=67, predicted=112)
  Ictal         P=0.076  R=0.438  F1=0.130  (support=16, predicted=92)
  Interictal    P=0.976  R=0.912  F1=0.943  (support=3367, predicted=3149)
  Postictal     P=0.202  R=0.812  F1=0.323  (support=32, predicted=129)

--- Test ---
  Macro F1:          0.2598
  Balanced Accuracy: 0.2486
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=46)
  Ictal         P=0.154  R=0.167  F1=0.160  (support=12, predicted=13)
  Interictal    P=0.948  R=0.814  F1=0.876  (support=3329, predicted=2861)
  Postictal     P=0.002  R=0.013  F1=0.003  (support=75, predicted=563)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 25 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
