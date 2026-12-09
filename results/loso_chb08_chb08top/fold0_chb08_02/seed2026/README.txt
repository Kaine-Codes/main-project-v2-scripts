============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5786 (epoch 16)

--- Validation ---
  Macro F1:          0.5786
  Balanced Accuracy: 0.6356
  Preictal      P=0.140  R=0.284  F1=0.187  (support=67, predicted=136)
  Ictal         P=0.750  R=0.677  F1=0.712  (support=31, predicted=28)
  Interictal    P=0.947  R=0.871  F1=0.907  (support=1513, predicted=1392)
  Postictal     P=0.395  R=0.710  F1=0.508  (support=69, predicted=124)

--- Test ---
  Macro F1:          0.5510
  Balanced Accuracy: 0.5553
  Preictal      P=0.061  R=0.235  F1=0.097  (support=68, predicted=261)
  Ictal         P=0.800  R=0.690  F1=0.741  (support=29, predicted=25)
  Interictal    P=0.930  R=0.816  F1=0.869  (support=1508, predicted=1324)
  Postictal     P=0.514  R=0.480  F1=0.497  (support=75, predicted=70)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 16 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
