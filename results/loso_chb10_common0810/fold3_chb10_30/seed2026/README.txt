============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6723 (epoch 12)

--- Validation ---
  Macro F1:          0.6723
  Balanced Accuracy: 0.6500
  Preictal      P=0.469  R=0.224  F1=0.303  (support=67, predicted=32)
  Ictal         P=0.900  R=0.529  F1=0.667  (support=17, predicted=10)
  Interictal    P=0.973  R=0.980  F1=0.977  (support=2454, predicted=2471)
  Postictal     P=0.650  R=0.867  F1=0.743  (support=75, predicted=100)

--- Test ---
  Macro F1:          0.3785
  Balanced Accuracy: 0.3283
  Preictal      P=0.000  R=0.000  F1=0.000  (support=68, predicted=100)
  Ictal         P=1.000  R=0.214  F1=0.353  (support=14, predicted=3)
  Interictal    P=0.957  R=0.965  F1=0.961  (support=3325, predicted=3354)
  Postictal     P=0.400  R=0.133  F1=0.200  (support=75, predicted=25)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 12 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
