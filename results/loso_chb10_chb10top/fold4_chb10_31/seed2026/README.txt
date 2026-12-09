============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4733 (epoch 40)

--- Validation ---
  Macro F1:          0.4733
  Balanced Accuracy: 0.7340
  Preictal      P=0.078  R=0.836  F1=0.143  (support=67, predicted=718)
  Ictal         P=0.474  R=0.474  F1=0.474  (support=19, predicted=19)
  Interictal    P=0.990  R=0.666  F1=0.797  (support=2449, predicted=1648)
  Postictal     P=0.320  R=0.960  F1=0.480  (support=75, predicted=225)

--- Test ---
  Macro F1:          0.5350
  Balanced Accuracy: 0.7167
  Preictal      P=0.143  R=0.627  F1=0.233  (support=67, predicted=294)
  Ictal         P=0.412  R=0.412  F1=0.412  (support=17, predicted=17)
  Interictal    P=0.987  R=0.855  F1=0.916  (support=2454, predicted=2125)
  Postictal     P=0.412  R=0.973  F1=0.579  (support=75, predicted=177)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 40 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
