============================================================
  Experiment: seed42
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5797 (epoch 47)

--- Validation ---
  Macro F1:          0.5797
  Balanced Accuracy: 0.7092
  Preictal      P=0.179  R=0.618  F1=0.277  (support=68, predicted=235)
  Ictal         P=0.700  R=0.467  F1=0.560  (support=15, predicted=10)
  Interictal    P=0.986  R=0.912  F1=0.948  (support=3325, predicted=3077)
  Postictal     P=0.391  R=0.840  F1=0.534  (support=75, predicted=161)

--- Test ---
  Macro F1:          0.3912
  Balanced Accuracy: 0.6662
  Preictal      P=0.169  R=0.313  F1=0.220  (support=67, predicted=124)
  Ictal         P=0.133  R=0.500  F1=0.211  (support=16, predicted=60)
  Interictal    P=0.982  R=0.883  F1=0.930  (support=3367, predicted=3027)
  Postictal     P=0.114  R=0.969  F1=0.205  (support=32, predicted=271)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 47 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 42
