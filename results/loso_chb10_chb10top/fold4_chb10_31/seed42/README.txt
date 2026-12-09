============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4422 (epoch 33)

--- Validation ---
  Macro F1:          0.4422
  Balanced Accuracy: 0.7449
  Preictal      P=0.074  R=0.806  F1=0.135  (support=67, predicted=731)
  Ictal         P=0.208  R=0.526  F1=0.299  (support=19, predicted=48)
  Interictal    P=0.991  R=0.661  F1=0.793  (support=2449, predicted=1633)
  Postictal     P=0.374  R=0.987  F1=0.542  (support=75, predicted=198)

--- Test ---
  Macro F1:          0.5323
  Balanced Accuracy: 0.7288
  Preictal      P=0.108  R=0.582  F1=0.183  (support=67, predicted=360)
  Ictal         P=0.346  R=0.529  F1=0.419  (support=17, predicted=26)
  Interictal    P=0.985  R=0.830  F1=0.901  (support=2454, predicted=2069)
  Postictal     P=0.462  R=0.973  F1=0.627  (support=75, predicted=158)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 33 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
