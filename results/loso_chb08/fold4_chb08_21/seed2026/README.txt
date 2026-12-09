============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5210 (epoch 47)

--- Validation ---
  Macro F1:          0.5210
  Balanced Accuracy: 0.5918
  Preictal      P=0.186  R=0.721  F1=0.296  (support=68, predicted=263)
  Ictal         P=0.615  R=0.552  F1=0.582  (support=29, predicted=26)
  Interictal    P=0.943  R=0.842  F1=0.889  (support=1508, predicted=1346)
  Postictal     P=0.422  R=0.253  F1=0.317  (support=75, predicted=45)

--- Test ---
  Macro F1:          0.4959
  Balanced Accuracy: 0.5165
  Preictal      P=0.008  R=0.030  F1=0.013  (support=67, predicted=251)
  Ictal         P=0.649  R=0.585  F1=0.615  (support=41, predicted=37)
  Interictal    P=0.924  R=0.784  F1=0.848  (support=1500, predicted=1273)
  Postictal     P=0.410  R=0.667  F1=0.508  (support=75, predicted=122)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
