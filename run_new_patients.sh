#!/bin/bash
# chb08 + chb10, same commands as HANDOFF_2026-12-02.md, one patient at a time (RAM).
set -e
D="D:/main_project/ic_project/ecg_data_folder"
for p in chb08 chb10; do
  python -X utf8 -u pipeline_patient.py --patient_dir "$D/$p" --output_dir 4s_windows_${p}_noraw --raw_normalization none --seq_stride 4 --seed 42 > logs_${p}_pipeline.txt 2>&1
  python -X utf8 -u run_loso.py --data_dir 4s_windows_${p}_noraw --patient $p --summary "$D/$p/$p-summary.txt" --epochs 50 --out_dir results/loso_$p --resume > logs_${p}_loso.txt 2>&1
done
echo ALL_DONE
