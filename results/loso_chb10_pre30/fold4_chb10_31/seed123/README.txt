============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5127 (epoch 31)

--- Validation ---
  Macro F1:          0.5127
  Balanced Accuracy: 0.6088
  Preictal      P=0.094  R=0.484  F1=0.157  (support=128, predicted=660)
  Ictal         P=0.346  R=0.474  F1=0.400  (support=19, predicted=26)
  Interictal    P=0.952  R=0.730  F1=0.827  (support=2388, predicted=1831)
  Postictal     P=0.602  R=0.747  F1=0.667  (support=75, predicted=93)

--- Test ---
  Macro F1:          0.6193
  Balanced Accuracy: 0.6479
  Preictal      P=0.317  R=0.695  F1=0.436  (support=105, predicted=230)
  Ictal         P=0.800  R=0.471  F1=0.593  (support=17, predicted=10)
  Interictal    P=0.966  R=0.919  F1=0.942  (support=2416, predicted=2298)
  Postictal     P=0.507  R=0.507  F1=0.507  (support=75, predicted=75)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 31 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
