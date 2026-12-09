============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4463 (epoch 11)

--- Validation ---
  Macro F1:          0.4463
  Balanced Accuracy: 0.4720
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=23)
  Ictal         P=0.708  R=0.607  F1=0.654  (support=28, predicted=24)
  Interictal    P=0.917  R=0.881  F1=0.899  (support=1510, predicted=1450)
  Postictal     P=0.164  R=0.400  F1=0.233  (support=75, predicted=183)

--- Test ---
  Macro F1:          0.4643
  Balanced Accuracy: 0.4583
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=3)
  Ictal         P=0.750  R=0.600  F1=0.667  (support=25, predicted=20)
  Interictal    P=0.927  R=0.962  F1=0.944  (support=1529, predicted=1586)
  Postictal     P=0.225  R=0.271  F1=0.246  (support=59, predicted=71)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 11 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
