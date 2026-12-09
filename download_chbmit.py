"""
download_chbmit.py  --  download / repair the CHB-MIT Scalp EEG Database (PhysioNet, v1.0.0), verified

Run it from (or point --dest at) your "CHB DATASET" folder. Files land in the PhysioNet layout:
    <dest>/chb01/chb01_01.edf ... <dest>/chb24/..., plus RECORDS, SHA256SUMS.txt, etc.

What it does
  1. downloads PhysioNet's SHA256SUMS.txt (the official checksum of every file in the dataset)
  2. for every listed file: if it already exists AND its SHA-256 matches -> skip (your good chb08/chb10 files stay);
     otherwise (missing, partial, corrupt) -> download it to <file>.part, verify the checksum, then move it into place
  3. resumes interrupted downloads (keeps <file>.part; uses HTTP Range), retries with back-off, runs N downloads
     in parallel, and prints a final list of anything that still failed
Safe to stop with Ctrl+C and run again: verified files are skipped, partial files resume.
Only the Python standard library is used (no pip install needed).

Examples (PowerShell):
    python download_chbmit.py                              # downloads PATIENTS into DEST (set at the top of the file)
    python download_chbmit.py --check_only                 # report what is missing/corrupt, download nothing
    python download_chbmit.py --patients chb10             # override the list from the command line
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_URL = "https://physionet.org/files/chbmit/1.0.0/"
CHUNK = 1 << 20
CACHE_NAME = ".verified_sha256.json"   # remembers files already verified (by size + mtime) so reruns are fast

# ---- EDIT THESE: which patients to download, and where ----
# Each goes into DEST/<patient>/ (folder reused if it exists, created if not). [] = whole dataset.
PATIENTS = ["chb08", "chb10"]
DEST = r"D:\main_project\ic_project\ecg_data_folder"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def fetch(url, timeout):
    req = urllib.request.Request(url, headers={"User-Agent": "chbmit-downloader/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def parse_sums(text):
    out = {}
    for line in text.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2 and len(parts[0]) == 64:
            out[parts[1].strip().lstrip("*").replace("\\", "/")] = parts[0].lower()
    return out


def download_one(rel, expected, dest, base_url, retries, timeout):
    """Returns (rel, status, bytes_downloaded). status: 'ok' or an error message."""
    final = os.path.join(dest, *rel.split("/"))
    part = final + ".part"
    os.makedirs(os.path.dirname(final) or ".", exist_ok=True)
    got = 0
    for attempt in range(1, retries + 1):
        try:
            start = os.path.getsize(part) if os.path.exists(part) else 0
            headers = {"User-Agent": "chbmit-downloader/1.0"}
            if start:
                headers["Range"] = f"bytes={start}-"
            req = urllib.request.Request(base_url + rel, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if start and r.status != 206:      # server ignored Range: start over
                    start = 0
                mode = "ab" if start else "wb"
                with open(part, mode) as f:
                    while True:
                        block = r.read(CHUNK)
                        if not block:
                            break
                        f.write(block)
                        got += len(block)
            digest = sha256_of(part)
            if digest == expected:
                os.replace(part, final)
                return rel, "ok", got
            os.remove(part)                         # corrupt: restart from zero next attempt
            err = "checksum mismatch after download"
        except urllib.error.HTTPError as e:
            if e.code == 416 and os.path.exists(part):   # Range past end: file may already be complete
                if sha256_of(part) == expected:
                    os.replace(part, final)
                    return rel, "ok", got
                os.remove(part)
            err = f"HTTP {e.code}"
        except (urllib.error.URLError, OSError, TimeoutError) as e:
            err = f"{type(e).__name__}: {e}"
        if attempt < retries:
            time.sleep(min(60, 5 * attempt))
    return rel, f"FAILED after {retries} attempts ({err})", got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", default=DEST, help="target folder (default: DEST at the top of this file)")
    ap.add_argument("--patients", nargs="+", default=PATIENTS or None,
                    help="only these patient folders, e.g. chb10 chb08 (default: PATIENTS at the top of this file)")
    ap.add_argument("--workers", type=int, default=4, help="parallel downloads (default 4; keep it modest)")
    ap.add_argument("--retries", type=int, default=5)
    ap.add_argument("--timeout", type=float, default=60.0, help="seconds without data before a retry")
    ap.add_argument("--check_only", action="store_true", help="verify existing files and report; download nothing")
    ap.add_argument("--base_url", default=BASE_URL)
    a = ap.parse_args()

    dest = os.path.abspath(a.dest)
    os.makedirs(dest, exist_ok=True)
    print(f"Destination: {dest}\nSource:      {a.base_url}")

    sums_path = os.path.join(dest, "SHA256SUMS.txt")
    try:
        text = fetch(a.base_url + "SHA256SUMS.txt", a.timeout).decode("utf-8", "replace")
        with open(sums_path, "w", encoding="utf-8") as f:
            f.write(text)
    except Exception as e:
        if not os.path.exists(sums_path):
            raise SystemExit(f"Could not download SHA256SUMS.txt ({e}) and no local copy exists.")
        print(f"[warn] could not refresh SHA256SUMS.txt ({e}); using the local copy")
        text = open(sums_path, encoding="utf-8").read()
    sums = parse_sums(text)
    sums.pop("SHA256SUMS.txt", None)
    if a.patients:
        want = {p.strip("/\\") for p in a.patients}
        sums = {k: v for k, v in sums.items() if k.split("/")[0] in want}
        missing_p = want - {k.split("/")[0] for k in sums}
        if missing_p:
            raise SystemExit(f"Not in the dataset listing: {sorted(missing_p)}")
    print(f"{len(sums)} files listed")

    cache_path = os.path.join(dest, CACHE_NAME)
    try:
        cache = json.load(open(cache_path))
    except Exception:
        cache = {}

    print("Checking existing files (first run hashes everything already on disk; later runs are fast) ...")
    todo, ok, partial_bytes = [], 0, 0
    for i, (rel, expected) in enumerate(sorted(sums.items()), 1):
        path = os.path.join(dest, *rel.split("/"))
        if os.path.exists(path):
            st = os.stat(path)
            key = f"{st.st_size}:{int(st.st_mtime)}"
            if cache.get(rel) == [key, expected] or sha256_of(path) == expected:
                cache[rel] = [key, expected]
                ok += 1
                continue
            print(f"  corrupt / incomplete: {rel}")
        if os.path.exists(path + ".part"):
            partial_bytes += os.path.getsize(path + ".part")
        todo.append(rel)
        if i % 100 == 0:
            print(f"  ... {i}/{len(sums)} checked")
    json.dump(cache, open(cache_path, "w"))
    print(f"{ok} files verified OK, {len(todo)} to download"
          + (f" ({partial_bytes / 1e9:.2f} GB already partially downloaded)" if partial_bytes else ""))

    if a.check_only or not todo:
        if todo:
            print("Missing or corrupt:\n  " + "\n  ".join(todo))
        print("Done (check only)." if a.check_only else "Everything is complete and verified.")
        sys.exit(1 if todo else 0)

    free_gb = shutil.disk_usage(dest).free / 1e9
    print(f"Free disk space: {free_gb:.1f} GB (the full dataset is ~42.6 GB)")

    t0, done_bytes, failed = time.time(), 0, []
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(download_one, rel, sums[rel], dest, a.base_url, a.retries, a.timeout): rel for rel in todo}
        for n, fut in enumerate(as_completed(futs), 1):
            rel, status, got = fut.result()
            done_bytes += got
            rate = done_bytes / 1e6 / max(1.0, time.time() - t0)
            if status == "ok":
                path = os.path.join(dest, *rel.split("/"))
                st = os.stat(path)
                cache[rel] = [f"{st.st_size}:{int(st.st_mtime)}", sums[rel]]
                if n % 10 == 0 or n == len(todo):
                    json.dump(cache, open(cache_path, "w"))
            else:
                failed.append((rel, status))
            print(f"[{n}/{len(todo)}] {status if status != 'ok' else 'ok':>4}  {rel}   "
                  f"({done_bytes / 1e9:.2f} GB this run, {rate:.1f} MB/s)", flush=True)
    json.dump(cache, open(cache_path, "w"))
    print(f"\nFinished in {(time.time() - t0) / 60:.1f} min. {len(todo) - len(failed)} downloaded and verified.")
    if failed:
        print("STILL FAILING (run the same command again to retry):")
        for rel, status in failed:
            print(f"  {rel}: {status}")
        sys.exit(1)
    print("All files complete and verified against SHA256SUMS.txt.")


if __name__ == "__main__":
    main()
