"""
check_best_epochs.py  --  did a LOSO experiment's chosen checkpoints come from late epochs?

run_loso.py trains every fold/seed for the full --epochs (no early stopping) and keeps the checkpoint with
the best VALIDATION macro-F1. So training longer only changes the result if the best epoch lands after the
shorter run would have stopped. This script reads best_epoch from every fold*/seed*/config.json (falls back to
the "epoch" stored inside best_model.pth) and reports how many fall after --cutoff.

Example (is exp_019's 60-epoch run comparable with 020/021's 50?):
    python check_best_epochs.py results/exp_019_loso_chb08 results/exp_020_loso_chb08 results/exp_021_loso_chb08 --cutoff 50

Read-only: it changes nothing. Needs torch only if a config.json lacks best_epoch.
"""
import argparse
import glob
import json
import os


def best_epoch(seed_dir):
    cfg = os.path.join(seed_dir, "config.json")
    if os.path.isfile(cfg):
        with open(cfg) as f:
            d = json.load(f)
        for k in ("best_epoch",):
            if k in d:
                return int(d[k]), "config.json"
        for v in d.values():
            if isinstance(v, dict) and "best_epoch" in v:
                return int(v["best_epoch"]), "config.json"
    ck = os.path.join(seed_dir, "best_model.pth")
    if os.path.isfile(ck):
        import torch
        return int(torch.load(ck, map_location="cpu", weights_only=False)["epoch"]), "best_model.pth"
    return None, "not found"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("exp_dirs", nargs="+")
    ap.add_argument("--cutoff", type=int, default=50, help="flag best epochs greater than this")
    a = ap.parse_args()
    for exp in a.exp_dirs:
        rows = []
        for sd in sorted(glob.glob(os.path.join(exp, "fold*", "seed*"))):
            ep, src = best_epoch(sd)
            rows.append((os.path.relpath(sd, exp), ep, src))
        print(f"\n=== {exp}")
        if not rows:
            print("  no fold*/seed* folders found")
            continue
        for name, ep, src in rows:
            flag = "  <-- after cutoff" if ep is not None and ep > a.cutoff else ""
            print(f"  {name:40s} best_epoch={ep}  ({src}){flag}")
        eps = [e for _, e, _ in rows if e is not None]
        late = sum(e > a.cutoff for e in eps)
        print(f"  {late}/{len(eps)} checkpoints come from epochs > {a.cutoff}"
              + (f"; range {min(eps)}-{max(eps)}" if eps else ""))
        if eps and late == 0:
            print(f"  => every chosen checkpoint is from epoch <= {a.cutoff}: a {a.cutoff}-epoch run with the same "
                  f"seeds would very likely pick the same checkpoints (identical up to GPU/CPU nondeterminism).")
        elif late:
            print(f"  => {late} checkpoint(s) come from the extra epochs: the comparison with a {a.cutoff}-epoch run "
                  f"is confounded for those folds/seeds.")


if __name__ == "__main__":
    main()
