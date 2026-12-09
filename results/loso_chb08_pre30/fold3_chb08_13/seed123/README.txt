============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5744 (epoch 26)

--- Validation ---
  Macro F1:          0.5744
  Balanced Accuracy: 0.6767
  Preictal      P=0.214  R=0.524  F1=0.304  (support=105, predicted=257)
  Ictal         P=0.537  R=0.537  F1=0.537  (support=41, predicted=41)
  Interictal    P=0.947  R=0.806  F1=0.871  (support=1462, predicted=1245)
  Postictal     P=0.450  R=0.840  F1=0.586  (support=75, predicted=140)

--- Test ---
  Macro F1:          0.6080
  Balanced Accuracy: 0.6950
  Preictal      P=0.270  R=0.381  F1=0.316  (support=105, predicted=148)
  Ictal         P=0.652  R=0.536  F1=0.588  (support=28, predicted=23)
  Interictal    P=0.946  R=0.863  F1=0.903  (support=1472, predicted=1344)
  Postictal     P=0.455  R=1.000  F1=0.625  (support=75, predicted=165)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 26 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
