============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3546 (epoch 14)

--- Validation ---
  Macro F1:          0.3546
  Balanced Accuracy: 0.3114
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=259)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.942  R=0.902  F1=0.922  (support=3291, predicted=3151)
  Postictal     P=0.100  R=0.093  F1=0.097  (support=75, predicted=70)

--- Test ---
  Macro F1:          0.3648
  Balanced Accuracy: 0.3325
  Preictal      P=0.246  R=0.152  F1=0.188  (support=105, predicted=65)
  Ictal         P=0.600  R=0.214  F1=0.316  (support=14, predicted=5)
  Interictal    P=0.930  R=0.937  F1=0.933  (support=2416, predicted=2434)
  Postictal     P=0.019  R=0.027  F1=0.022  (support=75, predicted=106)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 14 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
