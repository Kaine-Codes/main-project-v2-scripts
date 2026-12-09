============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6790 (epoch 32)

--- Validation ---
  Macro F1:          0.6790
  Balanced Accuracy: 0.6727
  Preictal      P=0.235  R=0.403  F1=0.297  (support=67, predicted=115)
  Ictal         P=0.714  R=0.600  F1=0.652  (support=25, predicted=21)
  Interictal    P=0.963  R=0.942  F1=0.952  (support=1589, predicted=1555)
  Postictal     P=0.898  R=0.746  F1=0.815  (support=59, predicted=49)

--- Test ---
  Macro F1:          0.5633
  Balanced Accuracy: 0.6395
  Preictal      P=0.296  R=0.627  F1=0.402  (support=67, predicted=142)
  Ictal         P=0.595  R=0.710  F1=0.647  (support=31, predicted=37)
  Interictal    P=0.951  R=0.888  F1=0.918  (support=1573, predicted=1469)
  Postictal     P=0.250  R=0.333  F1=0.286  (support=69, predicted=92)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 32 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
