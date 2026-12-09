============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3461 (epoch 44)

--- Validation ---
  Macro F1:          0.3461
  Balanced Accuracy: 0.3280
  Preictal      P=0.014  R=0.100  F1=0.024  (support=10, predicted=72)
  Ictal         P=0.923  R=0.273  F1=0.421  (support=44, predicted=13)
  Interictal    P=0.878  R=0.913  F1=0.895  (support=711, predicted=739)
  Postictal     P=0.125  R=0.027  F1=0.044  (support=75, predicted=16)

--- Test ---
  Macro F1:          0.3463
  Balanced Accuracy: 0.3186
  Preictal      P=0.051  R=0.044  F1=0.047  (support=68, predicted=59)
  Ictal         P=1.000  R=0.250  F1=0.400  (support=12, predicted=3)
  Interictal    P=0.850  R=0.954  F1=0.899  (support=539, predicted=605)
  Postictal     P=0.074  R=0.027  F1=0.039  (support=75, predicted=27)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 44 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
