"""
check_patient.py  --  pre-flight check of a CHB-MIT patient folder before building data (read-only, seconds)

    python check_patient.py --patient_dir "CHB DATASET/chb10" --channel_set c

Reports, without loading any signal data (EDF headers only):
  1. every EDF: duration, sampling rate, and which channels of the chosen set are MISSING
     (pipeline_patient.py stops with an error on the first file that lacks a channel)
  2. EDFs listed in the summary but absent from the folder, and the reverse
  3. every seizure: file, onset/offset, time since the previous seizure on the patient clock;
     flags seizures closer than preictal + postictal to the previous one (their preictal window
     overlaps the previous seizure's ictal/postictal period, so 'early warning' is ill-defined)
  4. the LOSO folds run_loso.py will build (test / validation seizure file per fold)
Unreadable EDFs (corrupt / incomplete download) are reported by name and size instead of crashing.
Optional: --sha256sums SHA256SUMS.txt (PhysioNet's checksum list for CHB-MIT) verifies every EDF byte-for-byte.
Exit code 1 if any file is unreadable, fails its checksum, or misses a channel.
"""
import argparse
import glob
import hashlib
import os
import sys

from preprocess_chbmit import (CHANNEL_SETS, POSTICTAL_SEC, PREICTAL_SEC, parse_file_clock_times,
                               parse_seizure_summary)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--patient_dir", required=True)
    ap.add_argument("--channel_set", default="c", choices=list(CHANNEL_SETS))
    ap.add_argument("--summary", default=None)
    ap.add_argument("--exclude_files", nargs="+", default=[])
    ap.add_argument("--sha256sums", default=None,
                    help="PhysioNet SHA256SUMS.txt for CHB-MIT; verifies every EDF in the folder (reads each file once)")
    a = ap.parse_args()
    import mne

    summary = a.summary or (glob.glob(os.path.join(a.patient_dir, "*-summary.txt")) or [None])[0]
    if not summary:
        raise SystemExit(f"No *-summary.txt in {a.patient_dir}")
    chans = CHANNEL_SETS[a.channel_set]
    excl = {f if f.endswith(".edf") else f + ".edf" for f in a.exclude_files}
    edfs = sorted(os.path.basename(p) for p in glob.glob(os.path.join(a.patient_dir, "*.edf")))
    edfs = [f for f in edfs if f not in excl]
    clock = parse_file_clock_times(summary)

    print(f"Patient folder: {a.patient_dir}\nSummary: {summary}\nChannel set {a.channel_set}: {chans}\n")
    sums = {}
    if a.sha256sums:
        for line in open(a.sha256sums, encoding="utf-8", errors="replace"):
            parts = line.split()
            if len(parts) == 2:
                sums[os.path.basename(parts[1].lstrip("*"))] = parts[0].lower()

    print("1. EDF headers" + (" + SHA-256 checksums" if sums else ""))
    bad, unreadable, badsum, total_h = [], [], [], 0.0
    for f in edfs:
        path = os.path.join(a.patient_dir, f)
        size_mb = os.path.getsize(path) / 1e6
        with open(path, "rb") as fh:
            head = fh.read(8)
        if sums:
            h = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    h.update(chunk)
            if f not in sums:
                print(f"   {f:18s} (not in the checksum list)")
            elif h.hexdigest() != sums[f]:
                badsum.append(f)
                print(f"   {f:18s} CHECKSUM MISMATCH ({size_mb:.1f} MB) -> re-download this file")
        try:
            raw = mne.io.read_raw_edf(path, preload=False, verbose="ERROR")
        except Exception as e:
            unreadable.append(f)
            print(f"   {f:18s} UNREADABLE ({size_mb:.1f} MB, first bytes {head!r}): {type(e).__name__}: {e}"
                  f" -> corrupt or incomplete download; re-download this file")
            continue
        dur = raw.n_times / raw.info["sfreq"]
        total_h += dur / 3600
        missing = [c for c in chans if c not in raw.ch_names]
        if missing:
            bad.append(f)
        print(f"   {f:18s} {dur / 3600:5.2f} h  {raw.info['sfreq']:.0f} Hz  {len(raw.ch_names):2d} ch"
              + (f"  MISSING: {missing}" if missing else "  ok"))
    print(f"   -> {len(edfs)} EDFs, {total_h:.1f} h readable, {len(unreadable)} unreadable, "
          f"{len(bad)} with missing channels" + (f", {len(badsum)} checksum mismatches" if sums else ""))

    print("\n2. Summary vs folder")
    in_summary = set(clock)
    only_summary = sorted(in_summary - set(edfs) - excl)
    only_folder = sorted(set(edfs) - in_summary)
    print(f"   in summary but not in folder: {only_summary or 'none'}")
    print(f"   in folder but no clock times in summary: {only_folder or 'none'}")

    print("\n3. Seizures (patient clock)")
    sz = []
    for f in edfs:
        try:
            for on, off in parse_seizure_summary(summary, f):
                t0 = clock.get(f, (None,))[0]
                sz.append((t0 + on if t0 is not None else None, f, on, off))
        except ValueError:
            pass
    sz.sort(key=lambda x: (x[0] is None, x[0] or 0))
    zone = PREICTAL_SEC + POSTICTAL_SEC
    prev_end = None
    for abs_on, f, on, off in sz:
        gap = (abs_on - prev_end) / 60 if (abs_on is not None and prev_end is not None) else None
        flag = "  <-- CLUSTER: closer than preictal+postictal to the previous seizure" if gap is not None and gap * 60 < zone else ""
        print(f"   {f:18s} onset {on:7.0f} s  offset {off:7.0f} s  ({off - on:4.0f} s)"
              + (f"  {gap:7.1f} min after previous seizure ended" if gap is not None else "") + flag)
        if abs_on is not None:
            prev_end = abs_on + (off - on)
    sz_files = sorted({f for _, f, _, _ in sz})
    print(f"   -> {len(sz)} seizures in {len(sz_files)} files"
          + ("  (WARNING: some file has >1 seizure; LOSO holds out whole files)" if len(sz) != len(sz_files) else ""))

    print("\n4. LOSO folds run_loso.py will build")
    try:
        from run_loso import make_folds
        smap = {}
        for f in edfs:
            try:
                smap[f] = parse_seizure_summary(summary, f)
            except ValueError:
                smap[f] = []
        for fo in make_folds(edfs, smap):
            vsz = [x for x in fo["val"] if smap.get(x)]
            print(f"   fold {fo['id']}: test {fo['test_seizure_file']:16s} val {vsz[0] if vsz else '-':16s} "
                  f"train seizures {sum(1 for x in fo['train'] if smap.get(x))}  "
                  f"files train/val/test {len(fo['train'])}/{len(fo['val'])}/{len(fo['test'])}")
    except SystemExit as e:
        print(f"   cannot build folds: {e}")

    if unreadable or badsum:
        print(f"\nSTOP: re-download these file(s) before building data: {sorted(set(unreadable) | set(badsum))}")
        sys.exit(1)
    if bad:
        print(f"\nSTOP: {len(bad)} file(s) miss channels of set {a.channel_set}: {bad}. "
              f"Exclude them with --exclude_files or choose another channel set.")
        sys.exit(1)
    print("\nOK: every EDF has all channels of the set.")


if __name__ == "__main__":
    main()