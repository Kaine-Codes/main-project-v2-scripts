============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3792 (epoch 36)

--- Validation ---
  Macro F1:          0.3792
  Balanced Accuracy: 0.4112
  Preictal      P=0.287  R=0.574  F1=0.382  (support=68, predicted=136)
  Ictal         P=0.286  R=0.143  F1=0.190  (support=14, predicted=7)
  Interictal    P=0.952  R=0.915  F1=0.933  (support=2453, predicted=2359)
  Postictal     P=0.009  R=0.013  F1=0.011  (support=75, predicted=108)

--- Test ---
  Macro F1:          0.4267
  Balanced Accuracy: 0.7888
  Preictal      P=0.103  R=1.000  F1=0.187  (support=67, predicted=650)
  Ictal         P=0.123  R=0.474  F1=0.196  (support=19, predicted=73)
  Interictal    P=0.999  R=0.682  F1=0.810  (support=2449, predicted=1670)
  Postictal     P=0.346  R=1.000  F1=0.514  (support=75, predicted=217)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 36 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
