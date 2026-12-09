============================================================
  Experiment: seed123
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5164 (epoch 43)

--- Validation ---
  Macro F1:          0.5164
  Balanced Accuracy: 0.6503
  Preictal      P=0.136  R=0.537  F1=0.218  (support=67, predicted=264)
  Ictal         P=0.415  R=0.537  F1=0.468  (support=41, predicted=53)
  Interictal    P=0.955  R=0.781  F1=0.859  (support=1500, predicted=1226)
  Postictal     P=0.400  R=0.747  F1=0.521  (support=75, predicted=140)

--- Test ---
  Macro F1:          0.6110
  Balanced Accuracy: 0.7035
  Preictal      P=0.162  R=0.418  F1=0.233  (support=67, predicted=173)
  Ictal         P=0.682  R=0.536  F1=0.600  (support=28, predicted=22)
  Interictal    P=0.965  R=0.860  F1=0.910  (support=1510, predicted=1346)
  Postictal     P=0.540  R=1.000  F1=0.701  (support=75, predicted=139)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 43 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 123
