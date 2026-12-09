#!/bin/bash
# Queued after run_preictal30.sh: chb08/chb10, current 8 channels, 20-min preictal, input = 60 windows (2 min) instead of 120.
until grep -q ALL_DONE logs_pre30_runner.txt 2>/dev/null; do sleep 60; done
D="D:/main_project/ic_project/ecg_data_folder"
for p in chb08 chb10; do
  o=4s_windows_${p}_seq60_noraw
  [ -f $o/${p}_train_balanced.npz ] || python -X utf8 -u pipeline_patient.py --patient_dir "$D/$p" --output_dir $o --seq_len 60 --raw_normalization none --seq_stride 4 --seed 42 > logs_${p}_seq60_pipeline.txt 2>&1 || { echo FAIL pipeline $p; continue; }
  python -X utf8 -u run_loso.py --data_dir $o --patient $p --summary "$D/$p/$p-summary.txt" --epochs 50 --out_dir results/loso_${p}_seq60 --resume > logs_${p}_seq60_loso.txt 2>&1 || echo FAIL loso $p
done
echo ALL_DONE
