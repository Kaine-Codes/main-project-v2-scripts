============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3010 (epoch 23)

--- Validation ---
  Macro F1:          0.3010
  Balanced Accuracy: 0.4084
  Preictal      P=0.074  R=0.577  F1=0.132  (support=71, predicted=552)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=20, predicted=1)
  Interictal    P=0.965  R=0.863  F1=0.911  (support=4927, predicted=4406)
  Postictal     P=0.139  R=0.193  F1=0.162  (support=150, predicted=209)

--- Test ---
  Macro F1:          0.3815
  Balanced Accuracy: 0.4299
  Preictal      P=0.078  R=0.081  F1=0.079  (support=235, predicted=244)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=28, predicted=5)
  Interictal    P=0.937  R=0.906  F1=0.921  (support=4826, predicted=4662)
  Postictal     P=0.409  R=0.733  F1=0.525  (support=225, predicted=403)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 23 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
