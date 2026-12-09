============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5480 (epoch 27)

--- Validation ---
  Macro F1:          0.5480
  Balanced Accuracy: 0.6629
  Preictal      P=0.117  R=0.552  F1=0.194  (support=67, predicted=315)
  Ictal         P=0.595  R=0.537  F1=0.564  (support=41, predicted=37)
  Interictal    P=0.960  R=0.776  F1=0.859  (support=1560, predicted=1261)
  Postictal     P=0.454  R=0.787  F1=0.576  (support=75, predicted=130)

--- Test ---
  Macro F1:          0.5904
  Balanced Accuracy: 0.7260
  Preictal      P=0.193  R=0.552  F1=0.286  (support=67, predicted=192)
  Ictal         P=0.714  R=0.536  F1=0.612  (support=28, predicted=21)
  Interictal    P=0.970  R=0.829  F1=0.894  (support=1570, predicted=1342)
  Postictal     P=0.400  R=0.987  F1=0.569  (support=75, predicted=185)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=60
Soft targets: True
Epochs trained: 27 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
