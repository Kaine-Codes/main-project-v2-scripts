============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4785 (epoch 43)

--- Validation ---
  Macro F1:          0.4785
  Balanced Accuracy: 0.7883
  Preictal      P=0.098  R=0.970  F1=0.179  (support=67, predicted=660)
  Ictal         P=0.189  R=0.526  F1=0.278  (support=19, predicted=53)
  Interictal    P=0.996  R=0.710  F1=0.829  (support=2449, predicted=1746)
  Postictal     P=0.470  R=0.947  F1=0.628  (support=75, predicted=151)

--- Test ---
  Macro F1:          0.5750
  Balanced Accuracy: 0.6583
  Preictal      P=0.155  R=0.716  F1=0.255  (support=67, predicted=310)
  Ictal         P=0.692  R=0.529  F1=0.600  (support=17, predicted=13)
  Interictal    P=0.974  R=0.881  F1=0.925  (support=2454, predicted=2219)
  Postictal     P=0.535  R=0.507  F1=0.521  (support=75, predicted=71)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 43 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
