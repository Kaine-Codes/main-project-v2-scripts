============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3534 (epoch 14)

--- Validation ---
  Macro F1:          0.3534
  Balanced Accuracy: 0.4409
  Preictal      P=0.006  R=0.134  F1=0.012  (support=67, predicted=1386)
  Ictal         P=0.800  R=0.320  F1=0.457  (support=25, predicted=10)
  Interictal    P=0.987  R=0.775  F1=0.868  (support=10165, predicted=7981)
  Postictal     P=0.041  R=0.534  F1=0.076  (support=73, predicted=953)

--- Test ---
  Macro F1:          0.3464
  Balanced Accuracy: 0.5313
  Preictal      P=0.019  R=0.368  F1=0.036  (support=68, predicted=1340)
  Ictal         P=0.333  R=0.105  F1=0.160  (support=19, predicted=6)
  Interictal    P=0.992  R=0.815  F1=0.895  (support=7939, predicted=6522)
  Postictal     P=0.179  R=0.837  F1=0.295  (support=43, predicted=201)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 14 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
