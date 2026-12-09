============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5961 (epoch 23)

--- Validation ---
  Macro F1:          0.5961
  Balanced Accuracy: 0.6809
  Preictal      P=0.121  R=0.522  F1=0.196  (support=67, predicted=290)
  Ictal         P=0.926  R=0.610  F1=0.735  (support=41, predicted=27)
  Interictal    P=0.960  R=0.791  F1=0.868  (support=1500, predicted=1236)
  Postictal     P=0.462  R=0.800  F1=0.585  (support=75, predicted=130)

--- Test ---
  Macro F1:          0.5917
  Balanced Accuracy: 0.7071
  Preictal      P=0.152  R=0.522  F1=0.236  (support=67, predicted=230)
  Ictal         P=1.000  R=0.500  F1=0.667  (support=28, predicted=14)
  Interictal    P=0.970  R=0.806  F1=0.881  (support=1510, predicted=1254)
  Postictal     P=0.412  R=1.000  F1=0.584  (support=75, predicted=182)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 23 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
