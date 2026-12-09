============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4862 (epoch 20)

--- Validation ---
  Macro F1:          0.4862
  Balanced Accuracy: 0.5077
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=21)
  Ictal         P=0.690  R=0.714  F1=0.702  (support=28, predicted=29)
  Interictal    P=0.922  R=0.930  F1=0.926  (support=1510, predicted=1522)
  Postictal     P=0.269  R=0.387  F1=0.317  (support=75, predicted=108)

--- Test ---
  Macro F1:          0.4506
  Balanced Accuracy: 0.4545
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=0)
  Ictal         P=0.615  R=0.640  F1=0.627  (support=25, predicted=26)
  Interictal    P=0.928  R=0.974  F1=0.951  (support=1529, predicted=1606)
  Postictal     P=0.250  R=0.203  F1=0.224  (support=59, predicted=48)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 20 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
