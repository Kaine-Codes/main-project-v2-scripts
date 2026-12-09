============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.7271 (epoch 30)

--- Validation ---
  Macro F1:          0.7271
  Balanced Accuracy: 0.7009
  Preictal      P=0.487  R=0.548  F1=0.516  (support=104, predicted=117)
  Ictal         P=0.692  R=0.720  F1=0.706  (support=25, predicted=26)
  Interictal    P=0.952  R=0.959  F1=0.956  (support=1492, predicted=1503)
  Postictal     P=1.000  R=0.576  F1=0.731  (support=59, predicted=34)

--- Test ---
  Macro F1:          0.5264
  Balanced Accuracy: 0.5888
  Preictal      P=0.482  R=0.390  F1=0.432  (support=105, predicted=85)
  Ictal         P=0.297  R=0.710  F1=0.419  (support=31, predicted=74)
  Interictal    P=0.954  R=0.936  F1=0.945  (support=1475, predicted=1448)
  Postictal     P=0.301  R=0.319  F1=0.310  (support=69, predicted=73)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 30 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
