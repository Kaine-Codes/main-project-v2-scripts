"""
compare_data_configs.py  --  confirm two pipeline_patient.py builds differ ONLY where intended (read-only)

    python compare_data_configs.py 4s_windows_v4/chb08_config.json 4s_windows_v4_d/chb08_config.json

Prints every setting that differs. For a clean channel-set comparison the only differences should be
channel_set, feature_names, output_dir, the per-channel calibration_mean/std (and exclude_files, which older
builds did not record). Label distributions and sequence counts should be identical.
The train/val/test file lists MUST be identical, otherwise the comparison is confounded.
"""
import json
import sys

EXPECTED = {"channel_set", "feature_names", "output_dir", "exclude_files", "channels",
            "calibration_mean", "calibration_std"}   # per-channel constants: differ whenever the channels differ


def main(a_path, b_path):
    a, b = json.load(open(a_path)), json.load(open(b_path))
    keys = sorted(set(a) | set(b))
    diffs = [k for k in keys if a.get(k, "<missing>") != b.get(k, "<missing>")]
    bad = []
    for k in diffs:
        tag = "expected" if k in EXPECTED else "CHECK"
        va, vb = a.get(k, "<missing>"), b.get(k, "<missing>")
        if isinstance(va, list) and len(va) > 6:
            va = f"[{len(va)} items]"
        if isinstance(vb, list) and len(vb) > 6:
            vb = f"[{len(vb)} items]"
        print(f"  [{tag:8s}] {k}: {va}  ->  {vb}")
        if tag == "CHECK":
            bad.append(k)
    same_files = all(a.get(k) == b.get(k) for k in ("train_files", "val_files", "test_files"))
    print(f"\ntrain/val/test file lists identical: {same_files}")
    print(f"n features: {len(a.get('feature_names', []))} -> {len(b.get('feature_names', []))}")
    if same_files and not bad:
        print("OK: the builds differ only in the channel set.")
    else:
        print(f"NOT CLEAN: unexpected differences in {bad or ['file lists']} -- do not compare runs on these builds.")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
