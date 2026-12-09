============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6196 (epoch 15)

--- Validation ---
  Macro F1:          0.6196
  Balanced Accuracy: 0.6986
  Preictal      P=0.233  R=0.522  F1=0.323  (support=67, predicted=150)
  Ictal         P=0.552  R=0.640  F1=0.593  (support=25, predicted=29)
  Interictal    P=0.970  R=0.903  F1=0.936  (support=1529, predicted=1423)
  Postictal     P=0.551  R=0.729  F1=0.628  (support=59, predicted=78)

--- Test ---
  Macro F1:          0.4896
  Balanced Accuracy: 0.6783
  Preictal      P=0.295  R=0.910  F1=0.445  (support=67, predicted=207)
  Ictal         P=0.307  R=0.742  F1=0.434  (support=31, predicted=75)
  Interictal    P=0.990  R=0.843  F1=0.911  (support=1513, predicted=1289)
  Postictal     P=0.138  R=0.217  F1=0.169  (support=69, predicted=109)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 15 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
