============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3560 (epoch 46)

--- Validation ---
  Macro F1:          0.3560
  Balanced Accuracy: 0.3291
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=4)
  Ictal         P=0.750  R=0.250  F1=0.375  (support=12, predicted=4)
  Interictal    P=0.957  R=0.973  F1=0.965  (support=3329, predicted=3383)
  Postictal     P=0.076  R=0.093  F1=0.084  (support=75, predicted=92)

--- Test ---
  Macro F1:          0.4811
  Balanced Accuracy: 0.4433
  Preictal      P=0.306  R=0.441  F1=0.361  (support=68, predicted=98)
  Ictal         P=1.000  R=0.214  F1=0.353  (support=14, predicted=3)
  Interictal    P=0.955  R=0.971  F1=0.963  (support=2453, predicted=2495)
  Postictal     P=0.786  R=0.147  F1=0.247  (support=75, predicted=14)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 46 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
