#!/bin/bash
# chb08/chb10 retrained on their own top-8 and on the common top-8 (one run at a time, RAM).
D="D:/main_project/ic_project/ecg_data_folder"
for spec in "chb08 chb08top" "chb10 chb10top" "chb08 common0810" "chb10 common0810"; do
  set -- $spec; p=$1; cs=$2; o=4s_windows_${p}_${cs}_noraw
  [ -f $o/${p}_train_balanced.npz ] || python -X utf8 -u pipeline_patient.py --patient_dir "$D/$p" --output_dir $o --channel_set $cs --raw_normalization none --seq_stride 4 --seed 42 > logs_${p}_${cs}_pipeline.txt 2>&1 || { echo FAIL pipeline $p $cs; continue; }
  python -X utf8 -u run_loso.py --data_dir $o --patient $p --summary "$D/$p/$p-summary.txt" --epochs 50 --out_dir results/loso_${p}_${cs} --resume > logs_${p}_${cs}_loso.txt 2>&1 || echo FAIL loso $p $cs
done
echo ALL_DONE
