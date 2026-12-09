============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.2905 (epoch 39)

--- Validation ---
  Macro F1:          0.2905
  Balanced Accuracy: 0.3638
  Preictal      P=0.000  R=0.000  F1=0.000  (support=77, predicted=703)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=25)
  Interictal    P=0.975  R=0.815  F1=0.888  (support=5149, predicted=4307)
  Postictal     P=0.175  R=0.640  F1=0.274  (support=75, predicted=275)

--- Test ---
  Macro F1:          0.3986
  Balanced Accuracy: 0.5531
  Preictal      P=0.102  R=0.269  F1=0.148  (support=67, predicted=176)
  Ictal         P=0.182  R=0.200  F1=0.190  (support=10, predicted=11)
  Interictal    P=0.987  R=0.917  F1=0.951  (support=5158, predicted=4791)
  Postictal     P=0.187  R=0.827  F1=0.305  (support=75, predicted=332)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 39 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
