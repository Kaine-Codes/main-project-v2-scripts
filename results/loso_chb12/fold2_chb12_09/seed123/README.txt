============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5059 (epoch 25)

--- Validation ---
  Macro F1:          0.5059
  Balanced Accuracy: 0.5908
  Preictal      P=0.130  R=0.788  F1=0.223  (support=52, predicted=315)
  Ictal         P=0.640  R=0.615  F1=0.627  (support=26, predicted=25)
  Interictal    P=1.000  R=0.666  F1=0.800  (support=689, predicted=459)
  Postictal     P=0.512  R=0.293  F1=0.373  (support=75, predicted=43)

--- Test ---
  Macro F1:          0.4282
  Balanced Accuracy: 0.5970
  Preictal      P=0.221  R=0.611  F1=0.324  (support=108, predicted=299)
  Ictal         P=0.706  R=0.522  F1=0.600  (support=23, predicted=17)
  Interictal    P=0.983  R=0.658  F1=0.789  (support=711, predicted=476)
  Postictal     P=0.000  R=0.000  F1=0.000  (support=0, predicted=50)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 25 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
