============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4668 (epoch 39)

--- Validation ---
  Macro F1:          0.4668
  Balanced Accuracy: 0.4604
  Preictal      P=0.442  R=0.541  F1=0.486  (support=183, predicted=224)
  Ictal         P=0.533  R=0.200  F1=0.291  (support=40, predicted=15)
  Interictal    P=0.836  R=0.780  F1=0.807  (support=542, predicted=506)
  Postictal     P=0.253  R=0.320  F1=0.282  (support=75, predicted=95)

--- Test ---
  Macro F1:          0.3670
  Balanced Accuracy: 0.4029
  Preictal      P=0.239  R=0.126  F1=0.165  (support=135, predicted=71)
  Ictal         P=0.218  R=0.462  F1=0.296  (support=26, predicted=55)
  Interictal    P=0.928  R=0.925  F1=0.927  (support=1019, predicted=1016)
  Postictal     P=0.067  R=0.099  F1=0.080  (support=81, predicted=119)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
