============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5378 (epoch 48)

--- Validation ---
  Macro F1:          0.5378
  Balanced Accuracy: 0.5697
  Preictal      P=0.180  R=0.577  F1=0.274  (support=52, predicted=167)
  Ictal         P=0.529  R=0.346  F1=0.419  (support=26, predicted=17)
  Interictal    P=0.985  R=0.849  F1=0.912  (support=689, predicted=594)
  Postictal     P=0.594  R=0.507  F1=0.547  (support=75, predicted=64)

--- Test ---
  Macro F1:          0.3917
  Balanced Accuracy: 0.4801
  Preictal      P=0.199  R=0.296  F1=0.238  (support=108, predicted=161)
  Ictal         P=0.615  R=0.348  F1=0.444  (support=23, predicted=13)
  Interictal    P=0.995  R=0.796  F1=0.884  (support=711, predicted=569)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=0, predicted=99)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 48 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
