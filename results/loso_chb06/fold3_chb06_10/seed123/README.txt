============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.3619 (epoch 34)

--- Validation ---
  Macro F1:          0.3619
  Balanced Accuracy: 0.6464
  Preictal      P=0.057  R=0.615  F1=0.105  (support=26, predicted=280)
  Ictal         P=0.056  R=0.222  F1=0.089  (support=9, predicted=36)
  Interictal    P=0.994  R=0.841  F1=0.912  (support=3430, predicted=2902)
  Postictal     P=0.211  R=0.907  F1=0.343  (support=75, predicted=322)

--- Test ---
  Macro F1:          0.2606
  Balanced Accuracy: 0.3968
  Preictal      P=0.005  R=0.052  F1=0.009  (support=77, predicted=775)
  Ictal         P=0.000  R=0.000  F1=0.000  (support=9, predicted=32)
  Interictal    P=0.978  R=0.748  F1=0.848  (support=5149, predicted=3941)
  Postictal     P=0.105  R=0.787  F1=0.185  (support=75, predicted=562)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 34 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
