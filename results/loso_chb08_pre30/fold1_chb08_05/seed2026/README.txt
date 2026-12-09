============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7662 (epoch 20)

--- Validation ---
  Macro F1:          0.7662
  Balanced Accuracy: 0.7447
  Preictal      P=0.555  R=0.587  F1=0.570  (support=104, predicted=110)
  Ictal         P=0.789  R=0.600  F1=0.682  (support=25, predicted=19)
  Interictal    P=0.960  R=0.962  F1=0.961  (support=1492, predicted=1495)
  Postictal     P=0.875  R=0.831  F1=0.852  (support=59, predicted=56)

--- Test ---
  Macro F1:          0.6000
  Balanced Accuracy: 0.6282
  Preictal      P=0.463  R=0.590  F1=0.519  (support=105, predicted=134)
  Ictal         P=0.700  R=0.677  F1=0.689  (support=31, predicted=30)
  Interictal    P=0.938  R=0.897  F1=0.917  (support=1475, predicted=1411)
  Postictal     P=0.229  R=0.348  F1=0.276  (support=69, predicted=105)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
