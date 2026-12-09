============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6687 (epoch 49)

--- Validation ---
  Macro F1:          0.6687
  Balanced Accuracy: 0.6904
  Preictal      P=0.376  R=0.478  F1=0.421  (support=67, predicted=85)
  Ictal         P=0.900  R=0.529  F1=0.667  (support=17, predicted=10)
  Interictal    P=0.976  R=0.955  F1=0.965  (support=2454, predicted=2400)
  Postictal     P=0.508  R=0.800  F1=0.622  (support=75, predicted=118)

--- Test ---
  Macro F1:          0.4594
  Balanced Accuracy: 0.4077
  Preictal      P=0.080  R=0.029  F1=0.043  (support=68, predicted=25)
  Ictal         P=0.857  R=0.429  F1=0.571  (support=14, predicted=7)
  Interictal    P=0.961  R=0.986  F1=0.973  (support=3325, predicted=3413)
  Postictal     P=0.378  R=0.187  F1=0.250  (support=75, predicted=37)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 49 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
