============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5544 (epoch 23)

--- Validation ---
  Macro F1:          0.5544
  Balanced Accuracy: 0.5688
  Preictal      P=0.096  R=0.134  F1=0.112  (support=67, predicted=94)
  Ictal         P=0.667  R=0.643  F1=0.655  (support=28, predicted=27)
  Interictal    P=0.937  R=0.911  F1=0.924  (support=1570, predicted=1527)
  Postictal     P=0.478  R=0.587  F1=0.527  (support=75, predicted=92)

--- Test ---
  Macro F1:          0.4805
  Balanced Accuracy: 0.4587
  Preictal      P=0.000  R=0.000  F1=0.000  (support=67, predicted=6)
  Ictal         P=0.750  R=0.600  F1=0.667  (support=25, predicted=20)
  Interictal    P=0.931  R=0.980  F1=0.955  (support=1589, predicted=1673)
  Postictal     P=0.366  R=0.254  F1=0.300  (support=59, predicted=41)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 23 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
