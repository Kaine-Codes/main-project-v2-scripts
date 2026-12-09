============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4298 (epoch 28)

--- Validation ---
  Macro F1:          0.4298
  Balanced Accuracy: 0.4397
  Preictal      P=0.188  R=0.128  F1=0.152  (support=235, predicted=160)
  Ictal         P=0.750  R=0.107  F1=0.188  (support=28, predicted=4)
  Interictal    P=0.934  R=0.924  F1=0.929  (support=4826, predicted=4776)
  Postictal     P=0.361  R=0.600  F1=0.451  (support=225, predicted=374)

--- Test ---
  Macro F1:          0.2771
  Balanced Accuracy: 0.4476
  Preictal      P=0.023  R=0.343  F1=0.043  (support=67, predicted=1006)
  Ictal         P=0.059  R=0.100  F1=0.074  (support=10, predicted=17)
  Interictal    P=0.977  R=0.614  F1=0.754  (support=3388, predicted=2129)
  Postictal     P=0.142  R=0.733  F1=0.238  (support=75, predicted=388)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 28 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
