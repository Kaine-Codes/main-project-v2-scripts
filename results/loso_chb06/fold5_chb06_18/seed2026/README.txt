============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3155 (epoch 36)

--- Validation ---
  Macro F1:          0.3155
  Balanced Accuracy: 0.3566
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=649)
  Ictal         P=0.059  R=0.100  F1=0.074  (support=10, predicted=17)
  Interictal    P=0.962  R=0.766  F1=0.853  (support=3388, predicted=2698)
  Postictal     P=0.239  R=0.560  F1=0.335  (support=75, predicted=176)

--- Test ---
  Macro F1:          0.3454
  Balanced Accuracy: 0.3458
  Preictal      P=0.035  R=0.074  F1=0.048  (support=68, predicted=142)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=1)
  Interictal    P=0.931  R=0.881  F1=0.906  (support=1219, predicted=1153)
  Postictal     P=0.429  R=0.429  F1=0.429  (support=14, predicted=14)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 36 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
