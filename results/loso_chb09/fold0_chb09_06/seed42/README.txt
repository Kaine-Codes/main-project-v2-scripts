============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3610 (epoch 40)

--- Validation ---
  Macro F1:          0.3610
  Balanced Accuracy: 0.4564
  Preictal      P=0.000  R=0.000  F1=0.000  (support=135, predicted=13)
  Ictal         P=0.472  R=0.500  F1=0.486  (support=34, predicted=36)
  Interictal    P=0.974  R=0.812  F1=0.886  (support=10302, predicted=8590)
  Postictal     P=0.039  R=0.513  F1=0.072  (support=150, predicted=1982)

--- Test ---
  Macro F1:          0.2664
  Balanced Accuracy: 0.5415
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=28)
  Ictal         P=0.043  R=0.467  F1=0.078  (support=15, predicted=164)
  Interictal    P=0.991  R=0.846  F1=0.913  (support=11437, predicted=9762)
  Postictal     P=0.039  R=0.853  F1=0.075  (support=75, predicted=1641)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
