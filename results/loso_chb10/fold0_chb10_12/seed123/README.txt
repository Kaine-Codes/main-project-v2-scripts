============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3024 (epoch 34)

--- Validation ---
  Macro F1:          0.3024
  Balanced Accuracy: 0.5988
  Preictal      P=0.059  R=0.090  F1=0.071  (support=67, predicted=101)
  Ictal         P=0.078  R=0.500  F1=0.134  (support=16, predicted=103)
  Interictal    P=0.975  R=0.806  F1=0.882  (support=3367, predicted=2782)
  Postictal     P=0.065  R=1.000  F1=0.121  (support=32, predicted=496)

--- Test ---
  Macro F1:          0.3405
  Balanced Accuracy: 0.3378
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=71)
  Ictal         P=0.500  R=0.250  F1=0.333  (support=12, predicted=6)
  Interictal    P=0.957  R=0.914  F1=0.935  (support=3329, predicted=3181)
  Postictal     P=0.062  R=0.187  F1=0.093  (support=75, predicted=225)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 34 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
