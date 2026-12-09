#!/bin/bash
# chb08/chb10, current 8 channels, preictal label + alarm window = 30 min (instead of 20).
D="D:/main_project/ic_project/ecg_data_folder"
for p in chb08 chb10; do
  o=4s_windows_${p}_pre30_noraw
  [ -f $o/${p}_train_balanced.npz ] || python -X utf8 -u pipeline_patient.py --patient_dir "$D/$p" --output_dir $o --preictal_min 30 --raw_normalization none --seq_stride 4 --seed 42 > logs_${p}_pre30_pipeline.txt 2>&1 || { echo FAIL pipeline $p; continue; }
  python -X utf8 -u run_loso.py --data_dir $o --patient $p --summary "$D/$p/$p-summary.txt" --epochs 50 --sop_min 30 --out_dir results/loso_${p}_pre30 --resume > logs_${p}_pre30_loso.txt 2>&1 || echo FAIL loso $p
done
echo ALL_DONE
