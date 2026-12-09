============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3470 (epoch 3)

--- Validation ---
  Macro F1:          0.3470
  Balanced Accuracy: 0.3711
  Preictal      P=0.289  R=0.611  F1=0.392  (support=167, predicted=353)
  Ictal         P=0.429  R=0.143  F1=0.214  (support=63, predicted=21)
  Interictal    P=0.804  R=0.577  F1=0.672  (support=584, predicted=419)
  Postictal     P=0.085  R=0.154  F1=0.110  (support=26, predicted=47)

--- Test ---
  Macro F1:          0.2493
  Balanced Accuracy: 0.3025
  Preictal      P=0.124  R=0.511  F1=0.199  (support=45, predicted=186)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=11, predicted=3)
  Interictal    P=0.921  R=0.647  F1=0.760  (support=688, predicted=483)
  Postictal     P=0.030  R=0.052  F1=0.038  (support=96, predicted=168)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 3 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
