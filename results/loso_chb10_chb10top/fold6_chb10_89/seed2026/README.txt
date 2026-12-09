============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3490 (epoch 50)

--- Validation ---
  Macro F1:          0.3490
  Balanced Accuracy: 0.3147
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=4)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.956  R=0.969  F1=0.962  (support=3329, predicted=3373)
  Postictal     P=0.029  R=0.040  F1=0.034  (support=75, predicted=103)

--- Test ---
  Macro F1:          0.4401
  Balanced Accuracy: 0.3943
  Preictal      P=0.600  R=0.221  F1=0.323  (support=68, predicted=25)
  Ictal         P=0.571  R=0.286  F1=0.381  (support=14, predicted=7)
  Interictal    P=0.948  R=0.964  F1=0.956  (support=2453, predicted=2494)
  Postictal     P=0.095  R=0.107  F1=0.101  (support=75, predicted=84)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 50 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
