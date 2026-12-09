============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3246 (epoch 12)

--- Validation ---
  Macro F1:          0.3246
  Balanced Accuracy: 0.4777
  Preictal      P=0.013  R=0.194  F1=0.024  (support=67, predicted=1003)
  Ictal         P=0.214  R=0.360  F1=0.269  (support=25, predicted=42)
  Interictal    P=0.989  R=0.836  F1=0.906  (support=10165, predicted=8592)
  Postictal     P=0.055  R=0.521  F1=0.099  (support=73, predicted=693)

--- Test ---
  Macro F1:          0.4007
  Balanced Accuracy: 0.5769
  Preictal      P=0.017  R=0.338  F1=0.033  (support=68, predicted=1315)
  Ictal         P=0.310  R=0.474  F1=0.375  (support=19, predicted=29)
  Interictal    P=0.992  R=0.821  F1=0.899  (support=7939, predicted=6572)
  Postictal     P=0.190  R=0.674  F1=0.296  (support=43, predicted=153)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 12 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
