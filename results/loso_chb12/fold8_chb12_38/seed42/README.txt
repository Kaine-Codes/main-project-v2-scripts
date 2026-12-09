============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.4898 (epoch 10)

--- Validation ---
  Macro F1:          0.4898
  Balanced Accuracy: 0.4523
  Preictal      P=0.706  R=0.497  F1=0.584  (support=193, predicted=136)
  Ictal         P=0.800  R=0.281  F1=0.416  (support=57, predicted=20)
  Interictal    P=0.740  R=0.924  F1=0.822  (support=515, predicted=643)
  Postictal     P=0.195  R=0.107  F1=0.138  (support=75, predicted=41)

--- Test ---
  Macro F1:          0.3470
  Balanced Accuracy: 0.3710
  Preictal      P=0.339  R=0.257  F1=0.293  (support=167, predicted=127)
  Ictal         P=0.333  R=0.206  F1=0.255  (support=63, predicted=39)
  Interictal    P=0.754  R=0.712  F1=0.732  (support=584, predicted=552)
  Postictal     P=0.066  R=0.308  F1=0.108  (support=26, predicted=122)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 10 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
