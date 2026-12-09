============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4232 (epoch 15)

--- Validation ---
  Macro F1:          0.4232
  Balanced Accuracy: 0.6404
  Preictal      P=0.097  R=0.547  F1=0.165  (support=128, predicted=721)
  Ictal         P=0.314  R=0.579  F1=0.407  (support=19, predicted=35)
  Interictal    P=0.952  R=0.636  F1=0.762  (support=2388, predicted=1594)
  Postictal     P=0.231  R=0.800  F1=0.358  (support=75, predicted=260)

--- Test ---
  Macro F1:          0.5653
  Balanced Accuracy: 0.6378
  Preictal      P=0.290  R=0.848  F1=0.432  (support=105, predicted=307)
  Ictal         P=0.800  R=0.471  F1=0.593  (support=17, predicted=10)
  Interictal    P=0.972  R=0.886  F1=0.927  (support=2416, predicted=2203)
  Postictal     P=0.280  R=0.347  F1=0.310  (support=75, predicted=93)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 15 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
