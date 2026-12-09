============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5671 (epoch 11)

--- Validation ---
  Macro F1:          0.5671
  Balanced Accuracy: 0.6029
  Preictal      P=0.494  R=0.819  F1=0.616  (support=105, predicted=174)
  Ictal         P=0.545  R=0.429  F1=0.480  (support=14, predicted=11)
  Interictal    P=0.965  R=0.938  F1=0.951  (support=2416, predicted=2346)
  Postictal     P=0.215  R=0.227  F1=0.221  (support=75, predicted=79)

--- Test ---
  Macro F1:          0.5178
  Balanced Accuracy: 0.7484
  Preictal      P=0.148  R=0.914  F1=0.255  (support=128, predicted=790)
  Ictal         P=0.244  R=0.579  F1=0.344  (support=19, predicted=45)
  Interictal    P=0.985  R=0.687  F1=0.810  (support=2388, predicted=1666)
  Postictal     P=0.560  R=0.813  F1=0.663  (support=75, predicted=109)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 11 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
