============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3116 (epoch 42)

--- Validation ---
  Macro F1:          0.3116
  Balanced Accuracy: 0.4748
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=60)
  Ictal         P=0.116  R=0.400  F1=0.180  (support=25, predicted=86)
  Interictal    P=0.989  R=0.924  F1=0.955  (support=10165, predicted=9500)
  Postictal     P=0.061  R=0.575  F1=0.111  (support=73, predicted=684)

--- Test ---
  Macro F1:          0.3684
  Balanced Accuracy: 0.5390
  Preictal      P=0.012  R=0.029  F1=0.017  (support=68, predicted=172)
  Ictal         P=0.200  R=0.316  F1=0.245  (support=19, predicted=30)
  Interictal    P=0.993  R=0.950  F1=0.971  (support=7939, predicted=7603)
  Postictal     P=0.140  R=0.860  F1=0.241  (support=43, predicted=264)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 42 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
