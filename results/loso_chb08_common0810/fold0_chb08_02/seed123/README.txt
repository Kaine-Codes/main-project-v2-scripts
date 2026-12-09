============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5220 (epoch 50)

--- Validation ---
  Macro F1:          0.5220
  Balanced Accuracy: 0.6287
  Preictal      P=0.283  R=0.731  F1=0.408  (support=67, predicted=173)
  Ictal         P=0.575  R=0.742  F1=0.648  (support=31, predicted=40)
  Interictal    P=0.948  R=0.839  F1=0.890  (support=1513, predicted=1338)
  Postictal     P=0.109  R=0.203  F1=0.141  (support=69, predicted=129)

--- Test ---
  Macro F1:          0.4361
  Balanced Accuracy: 0.5806
  Preictal      P=0.011  R=0.029  F1=0.016  (support=68, predicted=185)
  Ictal         P=0.741  R=0.690  F1=0.714  (support=29, predicted=27)
  Interictal    P=0.929  R=0.617  F1=0.741  (support=1508, predicted=1001)
  Postictal     P=0.158  R=0.987  F1=0.273  (support=75, predicted=467)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
