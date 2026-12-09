============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3188 (epoch 24)

--- Validation ---
  Macro F1:          0.3188
  Balanced Accuracy: 0.3200
  Preictal      P=0.241  R=0.425  F1=0.308  (support=167, predicted=294)
  Ictal         P=0.372  R=0.254  F1=0.302  (support=63, predicted=43)
  Interictal    P=0.745  R=0.601  F1=0.665  (support=584, predicted=471)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=26, predicted=32)

--- Test ---
  Macro F1:          0.2282
  Balanced Accuracy: 0.2181
  Preictal      P=0.029  R=0.044  F1=0.035  (support=45, predicted=68)
  Ictal         P=0.143  R=0.091  F1=0.111  (support=11, predicted=7)
  Interictal    P=0.798  R=0.737  F1=0.766  (support=688, predicted=635)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=96, predicted=130)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 24 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
