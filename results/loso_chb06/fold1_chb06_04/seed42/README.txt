============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3788 (epoch 23)

--- Validation ---
  Macro F1:          0.3788
  Balanced Accuracy: 0.5703
  Preictal      P=0.066  R=0.373  F1=0.113  (support=67, predicted=377)
  Ictal         P=0.222  R=0.200  F1=0.211  (support=10, predicted=9)
  Interictal    P=0.989  R=0.868  F1=0.925  (support=5158, predicted=4528)
  Postictal     P=0.159  R=0.840  F1=0.268  (support=75, predicted=396)

--- Test ---
  Macro F1:          0.3092
  Balanced Accuracy: 0.3707
  Preictal      P=0.022  R=0.380  F1=0.041  (support=71, predicted=1246)
  Ictal         P=0.056  R=0.050  F1=0.053  (support=20, predicted=18)
  Interictal    P=0.964  R=0.732  F1=0.832  (support=4927, predicted=3745)
  Postictal     P=0.302  R=0.320  F1=0.311  (support=150, predicted=159)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 23 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
