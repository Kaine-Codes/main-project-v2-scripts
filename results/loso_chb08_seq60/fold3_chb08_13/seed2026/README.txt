============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5690 (epoch 18)

--- Validation ---
  Macro F1:          0.5690
  Balanced Accuracy: 0.6668
  Preictal      P=0.081  R=0.448  F1=0.137  (support=67, predicted=371)
  Ictal         P=0.897  R=0.634  F1=0.743  (support=41, predicted=29)
  Interictal    P=0.958  R=0.732  F1=0.830  (support=1560, predicted=1192)
  Postictal     P=0.424  R=0.853  F1=0.566  (support=75, predicted=151)

--- Test ---
  Macro F1:          0.5771
  Balanced Accuracy: 0.7171
  Preictal      P=0.152  R=0.552  F1=0.239  (support=67, predicted=243)
  Ictal         P=1.000  R=0.536  F1=0.698  (support=28, predicted=15)
  Interictal    P=0.971  R=0.780  F1=0.865  (support=1570, predicted=1261)
  Postictal     P=0.339  R=1.000  F1=0.507  (support=75, predicted=221)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 18 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
