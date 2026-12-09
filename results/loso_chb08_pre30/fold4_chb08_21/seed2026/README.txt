============================================================
  Experiment: seed2026
============================================================

Selection metric: macro_f1
Best macro_f1: 0.5543 (epoch 43)

--- Validation ---
  Macro F1:          0.5543
  Balanced Accuracy: 0.6246
  Preictal      P=0.296  R=0.895  F1=0.444  (support=105, predicted=318)
  Ictal         P=0.640  R=0.552  F1=0.593  (support=29, predicted=25)
  Interictal    P=0.947  R=0.838  F1=0.889  (support=1471, predicted=1302)
  Postictal     P=0.457  R=0.213  F1=0.291  (support=75, predicted=35)

--- Test ---
  Macro F1:          0.5237
  Balanced Accuracy: 0.5081
  Preictal      P=0.000  R=0.000  F1=0.000  (support=105, predicted=159)
  Ictal         P=0.857  R=0.585  F1=0.696  (support=41, predicted=28)
  Interictal    P=0.897  R=0.860  F1=0.878  (support=1462, predicted=1402)
  Postictal     P=0.468  R=0.587  F1=0.521  (support=75, predicted=94)

Model parameters: 23,940
Channel sizes: [32, 32, 48, 48, 64, 64] (conv=depthwise)
Conv layers: 6 (1 per block), readout=last, norm=layer, receptive field=127 vs seq_len=120
Soft targets: True
Epochs trained: 43 (best) / 50 (max)
Feature scaling: robust
Class weighting: none
Oversampling: none
Seed: 2026
