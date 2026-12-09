============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6455 (epoch 49)

--- Validation ---
  Macro F1:          0.6455
  Balanced Accuracy: 0.6034
  Preictal      P=0.437  R=0.463  F1=0.449  (support=67, predicted=71)
  Ictal         P=0.889  R=0.471  F1=0.615  (support=17, predicted=9)
  Interictal    P=0.968  R=0.974  F1=0.971  (support=2454, predicted=2469)
  Postictal     P=0.594  R=0.507  F1=0.547  (support=75, predicted=64)

--- Test ---
  Macro F1:          0.4110
  Balanced Accuracy: 0.3656
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=69)
  Ictal         P=0.833  R=0.357  F1=0.500  (support=14, predicted=6)
  Interictal    P=0.959  R=0.972  F1=0.965  (support=3325, predicted=3370)
  Postictal     P=0.270  R=0.133  F1=0.179  (support=75, predicted=37)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 49 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
