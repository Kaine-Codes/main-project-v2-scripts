============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.6217 (epoch 37)

--- Validation ---
  Macro F1:          0.6217
  Balanced Accuracy: 0.6794
  Preictal      P=0.288  R=0.448  F1=0.351  (support=67, predicted=104)
  Ictal         P=0.405  R=0.680  F1=0.507  (support=25, predicted=42)
  Interictal    P=0.960  R=0.929  F1=0.944  (support=1529, predicted=1479)
  Postictal     P=0.709  R=0.661  F1=0.684  (support=59, predicted=55)

--- Test ---
  Macro F1:          0.4997
  Balanced Accuracy: 0.6791
  Preictal      P=0.462  R=0.910  F1=0.613  (support=67, predicted=132)
  Ictal         P=0.210  R=0.710  F1=0.324  (support=31, predicted=105)
  Interictal    P=0.955  R=0.821  F1=0.883  (support=1513, predicted=1300)
  Postictal     P=0.133  R=0.275  F1=0.179  (support=69, predicted=143)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 37 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
