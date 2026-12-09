============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5321 (epoch 12)

--- Validation ---
  Macro F1:          0.5321
  Balanced Accuracy: 0.5581
  Preictal      P=0.460  R=0.705  F1=0.556  (support=105, predicted=161)
  Ictal         P=0.444  R=0.286  F1=0.348  (support=14, predicted=9)
  Interictal    P=0.963  R=0.935  F1=0.949  (support=2416, predicted=2348)
  Postictal     P=0.250  R=0.307  F1=0.275  (support=75, predicted=92)

--- Test ---
  Macro F1:          0.5471
  Balanced Accuracy: 0.7744
  Preictal      P=0.142  R=0.969  F1=0.248  (support=128, predicted=871)
  Ictal         P=0.458  R=0.579  F1=0.512  (support=19, predicted=24)
  Interictal    P=0.992  R=0.657  F1=0.790  (support=2388, predicted=1580)
  Postictal     P=0.496  R=0.893  F1=0.638  (support=75, predicted=135)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 12 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
