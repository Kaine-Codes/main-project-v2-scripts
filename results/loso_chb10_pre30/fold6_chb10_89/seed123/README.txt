============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3563 (epoch 16)

--- Validation ---
  Macro F1:          0.3563
  Balanced Accuracy: 0.3149
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=178)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.944  R=0.930  F1=0.936  (support=3291, predicted=3242)
  Postictal     P=0.100  R=0.080  F1=0.089  (support=75, predicted=60)

--- Test ---
  Macro F1:          0.4991
  Balanced Accuracy: 0.4648
  Preictal      P=0.716  R=0.600  F1=0.653  (support=105, predicted=88)
  Ictal         P=0.500  R=0.214  F1=0.300  (support=14, predicted=6)
  Interictal    P=0.951  R=0.965  F1=0.958  (support=2416, predicted=2451)
  Postictal     P=0.092  R=0.080  F1=0.086  (support=75, predicted=65)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 16 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
