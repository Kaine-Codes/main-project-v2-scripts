"""
compare_raw_normalization.py  --  does the raw-signal z-score change what the model sees? (read-only, seconds)

Build the same patient twice with pipeline_patient.py, identical flags except
  --raw_normalization baseline   (current: per-channel z-score with fixed per-patient constants)
  --raw_normalization none       (no raw normalization; features computed on the raw volts)
then:
    python compare_raw_normalization.py --a 4s_windows_chb10 --b 4s_windows_chb10_noraw --patient chb10

Both builds are passed through the SAME feature RobustScaler procedure the TCN uses (fit on the training
partition, per feature, applied to val/test). The script reports, per feature type, how many scaled values
differ, the 99.9th-percentile and maximum difference in robust units (1 unit = one interquartile range).
Expected from the maths: every feature is identical except zero_crossing_rate, which shifts slightly because
the z-score also subtracts a small per-channel mean before crossings are counted.
"""
import argparse
import json
import os

import numpy as np
from sklearn.preprocessing import RobustScaler


def load(d, pid, part):
    z = np.load(os.path.join(d, f"{pid}_{part}.npz"), allow_pickle=False)
    return z["features"], z["labels"], [str(x) for x in z["feature_names"]]


def scaled(Xtr, Xother):
    """RobustScaler per feature over all (sequence, timestep) rows, exactly like eeg_tcn.build_dataloaders."""
    n, t, f = Xtr.shape
    sc = RobustScaler().fit(Xtr.reshape(-1, f).astype(np.float64))
    return [sc.transform(x.reshape(-1, x.shape[-1]).astype(np.float64)).reshape(x.shape) for x in (Xtr, *Xother)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a", required=True, help="data dir built with --raw_normalization baseline")
    ap.add_argument("--b", required=True, help="data dir built with --raw_normalization none")
    ap.add_argument("--patient", required=True)
    a = ap.parse_args()

    ca = json.load(open(os.path.join(a.a, f"{a.patient}_config.json")))
    cb = json.load(open(os.path.join(a.b, f"{a.patient}_config.json")))
    print(f"A: {a.a}  raw_normalization={ca.get('raw_normalization')}")
    print(f"B: {a.b}  raw_normalization={cb.get('raw_normalization')}")
    for k in ("channel_set", "feature_set", "window_sec", "overlap", "seq_len", "seq_stride", "filter_mode",
              "label_scheme", "train_files", "val_files", "test_files"):
        if ca.get(k) != cb.get(k):
            raise SystemExit(f"Builds differ in '{k}' ({ca.get(k)} vs {cb.get(k)}): not comparable.")

    parts = {}
    for p in ("train", "val", "test"):
        Xa, ya, names = load(a.a, a.patient, p)
        Xb, yb, names_b = load(a.b, a.patient, p)
        assert names == names_b and Xa.shape == Xb.shape and np.array_equal(ya, yb), f"{p}: shapes/labels differ"
        parts[p] = (Xa, Xb)
    # features are stored (N, seq_len, F) or (N, F, seq_len)? the pipeline stores (N, seq_len, F)
    Xa_tr, Xb_tr = parts["train"]
    if Xa_tr.shape[-1] != len(names):
        raise SystemExit(f"Unexpected feature layout {Xa_tr.shape}")
    sa = scaled(Xa_tr, [parts["val"][0], parts["test"][0]])
    sb = scaled(Xb_tr, [parts["val"][1], parts["test"][1]])

    ftypes = sorted({n.split("_", 1)[1] for n in names}, key=lambda s: [n.split("_", 1)[1] for n in names].index(s))
    print(f"\n{len(names)} features, train/val/test sequences {[x[0].shape[0] for x in parts.values()]}")
    print("\nPer feature type, after the RobustScaler (robust units), over train/val/test:")
    print(f"  {'feature':22s} {'% values differing':>19s} {'99.9th pct |diff|':>18s} {'max |diff|':>11s}")
    p999_all = 0.0
    for ft in ftypes:
        cols = [i for i, n in enumerate(names) if n.split("_", 1)[1] == ft]
        d = np.concatenate([np.abs(x[..., cols] - y[..., cols]).ravel() for x, y in zip(sa, sb)])
        frac = float((d > 1e-6).mean() * 100)
        p999 = float(np.quantile(d, 0.999))
        p999_all = max(p999_all, p999)
        print(f"  {ft:22s} {frac:18.2f}% {p999:18.2e} {d.max():11.2e}")
    print(f"\nLargest 99.9th-percentile difference: {p999_all:.3f} robust units")
    if p999_all < 1e-3:
        print("=> IDENTICAL inputs: the raw z-score is redundant once the features are RobustScaled.")
    elif p999_all < 0.1:
        print("=> NEAR-IDENTICAL inputs (small zero-crossing-rate shifts only). Dropping the raw z-score should not "
              "change results; confirm once with the frozen TCN.")
    else:
        print("=> The inputs differ noticeably; re-run the frozen TCN on both builds before deciding.")


if __name__ == "__main__":
    main()
