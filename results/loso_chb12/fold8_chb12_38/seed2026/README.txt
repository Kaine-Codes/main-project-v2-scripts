============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4541 (epoch 20)

--- Validation ---
  Macro F1:          0.4541
  Balanced Accuracy: 0.4133
  Preictal      P=0.771  R=0.332  F1=0.464  (support=193, predicted=83)
  Ictal         P=0.882  R=0.263  F1=0.405  (support=57, predicted=17)
  Interictal    P=0.696  R=0.965  F1=0.809  (support=515, predicted=714)
  Postictal     P=0.269  R=0.093  F1=0.139  (support=75, predicted=26)

--- Test ---
  Macro F1:          0.3239
  Balanced Accuracy: 0.3083
  Preictal      P=0.302  R=0.174  F1=0.221  (support=167, predicted=96)
  Ictal         P=0.414  R=0.190  F1=0.261  (support=63, predicted=29)
  Interictal    P=0.763  R=0.830  F1=0.795  (support=584, predicted=636)
  Postictal     P=0.013  R=0.038  F1=0.019  (support=26, predicted=79)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
