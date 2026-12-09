============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5488 (epoch 21)

--- Validation ---
  Macro F1:          0.5488
  Balanced Accuracy: 0.7085
  Preictal      P=0.161  R=0.612  F1=0.255  (support=67, predicted=254)
  Ictal         P=0.511  R=0.585  F1=0.545  (support=41, predicted=47)
  Interictal    P=0.967  R=0.783  F1=0.866  (support=1500, predicted=1215)
  Postictal     P=0.383  R=0.853  F1=0.529  (support=75, predicted=167)

--- Test ---
  Macro F1:          0.5837
  Balanced Accuracy: 0.6793
  Preictal      P=0.110  R=0.328  F1=0.165  (support=67, predicted=200)
  Ictal         P=0.773  R=0.607  F1=0.680  (support=28, predicted=22)
  Interictal    P=0.958  R=0.822  F1=0.885  (support=1510, predicted=1295)
  Postictal     P=0.442  R=0.960  F1=0.605  (support=75, predicted=163)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 21 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
