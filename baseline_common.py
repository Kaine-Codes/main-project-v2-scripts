"""
baseline_common.py
==================
Shared protocol code for baseline_logistic_regression.py and baseline_random_forest.py.

WHAT THE BASELINES ARE
----------------------
A per-window classifier: the input is ONE 4 s feature vector (the LAST window of every stored TCN
sequence, X[:, -1, :], e.g. 8 channels x 10 features = 80 values) and the label is that window's
hard label (= label of the sequence's last window = what the TCN is scored on). No temporal context.

WHY THE COMPARISON IS FAIR (nothing is re-implemented)
------------------------------------------------------
  * data      : run_loso.load_all  (same .npz sequences, same config)
  * folds     : the folds.json of an existing LOSO experiment (--folds_json) or run_loso.make_folds
  * balancing : run_loso.balance_idx (same undersampling of Interictal/Postictal, TRAIN only, same seeds)
  * scoring   : predictions are written in the folder layout `run_loso.py --only_eval` reads, and this script then
                CALLS run_loso.py --only_eval. Alarm score, smoothing, hysteresis, strict 20-min hit rule, refractory
                period, exclusion zones, validation-chosen thresholds, ensemble, per-seizure results and alarm logs
                all come from evaluate_events.py through run_loso.py, i.e. the SAME code that scored the TCN.
Validation data are used only for (a) optional hyper-parameter choice by validation macro-F1 (LR C-grid) and
(b) the validation-chosen threshold rows of run_loso. Test data are never used for any choice.

Differences from the TCN that you must keep in mind when comparing
  - Labels: like the TCN, the baselines train on the SOFT (fuzzy) labels by default, via weighted duplicates
    (one copy of each window per class, weighted by its soft probability; for LR this is exactly soft-target
    cross-entropy, for RF it is the closest equivalent). Use --hard_targets for the argmax-label variant.
  - The TCN sees 4 min of context (120 windows); the baselines see one 4 s window.
  - Feature scaling: RobustScaler fitted on the balanced TRAIN set (LR). RF is not scaled.
  - Known caveat shared with the TCN runs: per-patient raw z-score constants inside the .npz were fitted on the
    ORIGINAL training files (see run_loso.py 'CALIBRATION LEAK').
"""
import argparse
import csv
import glob
import json
import os
import subprocess
import sys
import time
from dataclasses import asdict

import numpy as np

import evaluate_events as EV
import run_loso as RL


def context_summary(X):
    """X (n, seq_len, F) -> (n, 4F): last value, mean, std and least-squares slope over the sequence.
    Uses only windows up to the decision window (the stored sequence ends there), so it stays causal."""
    t = np.arange(X.shape[1], dtype=np.float32)
    t = (t - t.mean()) / (((t - t.mean()) ** 2).sum())
    slope = np.einsum("t,ntf->nf", t, X)
    return np.concatenate([X[:, -1, :], X.mean(1), X.std(1), slope], axis=1).astype(np.float32)


def add_common_args(ap):
    ap.add_argument("--data_dir", required=True, help="folder with {patient}_config.json and *_train/val/test.npz "
                                                      "(the one the TCN LOSO runs used, e.g. 4s_windows_v4)")
    ap.add_argument("--patient", default="chb08")
    ap.add_argument("--summary", default=None)
    ap.add_argument("--folds_json", default=None,
                    help="folds.json of an existing LOSO experiment, e.g. results/exp_019_loso_chb08/folds.json "
                         "(recommended: guarantees identical folds). Default: run_loso.make_folds.")
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 123, 2026])
    ap.add_argument("--results_dir", default="results")
    ap.add_argument("--out_dir", default=None, help="default: results/exp_NNN_<tag>_<patient> (auto-numbered)")
    ap.add_argument("--inter_ratio", type=float, default=1.0,
                    help="training Interictal = ratio x Preictal count (1 = exp_019 behaviour, 0 = keep all)")
    ap.add_argument("--post_ratio", type=float, default=1.0)
    ap.add_argument("--hard_targets", dest="soft_targets", action="store_false",
                    help="train on hard (argmax) labels instead of the soft labels the TCN uses (default: soft)")
    ap.set_defaults(soft_targets=True)
    # evaluation settings forwarded to run_loso.py --only_eval (keep equal to the TCN's for comparison)
    ap.add_argument("--smooth_k", type=int, default=3)
    ap.add_argument("--persist_n", type=int, default=1)
    ap.add_argument("--sop_min", type=float, default=20.0)
    ap.add_argument("--sph_min", type=float, default=0.0)
    ap.add_argument("--no_eval", action="store_true", help="only write predictions; print the eval command")
    ap.add_argument("--context", default="none", choices=["none", "summary"],
                    help="none (default): one 4 s window, no temporal context. summary: same 4-min stored sequence the "
                         "TCN sees, compressed to last + mean + std + slope of every feature (4x features). Causal: the "
                         "sequence ends at the decision window. Run this as a SEPARATE experiment after the plain one.")
    return ap


def expand_soft(X, soft):
    """Weighted duplicates: one copy of each row per class with weight = soft probability (zeros dropped).
    Weighted hard-label CE on this set == soft-target CE on the original rows."""
    xs, ys, ws = [], [], []
    for c in range(soft.shape[1]):
        m = soft[:, c] > 1e-6
        xs.append(X[m]); ys.append(np.full(int(m.sum()), c)); ws.append(soft[m, c])
    return np.concatenate(xs), np.concatenate(ys), np.concatenate(ws).astype(np.float64)


def full_proba(model, X, n_classes=4):
    P = model.predict_proba(X)
    out = np.zeros((len(X), n_classes), np.float32)
    out[:, np.asarray(model.classes_, int)] = P
    return out


def run_baseline(args, tag, fit_one, config_extra):
    """fit_one(Xb, yb, sb, Xva, yva, Xte, seed, args) ->
         (P_val[n,4], P_test[n,4], info: dict(scalars), extras: dict(name -> array[n_features]), artifacts: dict)"""
    t_start = time.time()
    cfg, per_file, feat_names = RL.load_all(args.data_dir, args.patient)
    feat_names = [str(x) for x in feat_names]
    chans = list(dict.fromkeys(n.split("_")[0] for n in feat_names))   # feature names look like FT10-T8_hjorth_activity
    X0 = next(iter(per_file.values()))[0]
    print("=" * 70)
    print(f"BASELINE '{tag}'  patient={args.patient}")
    print("=" * 70)
    print(f"data_dir={args.data_dir}  seq array shape (one file) = {X0.shape}  -> using last timestep only")
    print(f"n_features per window = {X0.shape[-1]} | channel_set={cfg.get('channel_set')} "
          f"feature_set={cfg.get('feature_set')} | window={cfg['window_sec']}s overlap={cfg['overlap']} "
          f"seq_len={cfg['seq_len']} seq_stride={cfg['seq_stride']} | filter={cfg.get('filter_mode')} "
          f"label_scheme={cfg.get('label_scheme')} cross_file_labels={cfg.get('cross_file_labels')}")
    print(f"first/last feature: {feat_names[0]} ... {feat_names[-1]}")
    if args.context == "summary":
        per_last = {f: (context_summary(X), y, s) for f, (X, y, s) in per_file.items()}
        feat_names = ([f"{n}__last" for n in feat_names] + [f"{n}__mean" for n in feat_names]
                      + [f"{n}__std" for n in feat_names] + [f"{n}__slope" for n in feat_names])
        print(f"context=summary: {X0.shape[1]}-window sequence -> last/mean/std/slope = {len(feat_names)} features")
    else:
        per_last = {f: (X[:, -1, :].copy(), y, s) for f, (X, y, s) in per_file.items()}
    del per_file

    files = sorted(per_last)
    summary = args.summary or glob.glob(os.path.join(cfg["patient_dir"], "*-summary.txt"))[0]
    smap = EV.load_seizure_map(files, summary)
    if args.folds_json:
        folds = json.load(open(args.folds_json))["folds"]
        used = {x for fo in folds for k in ("train", "val", "test") for x in fo[k]}
        if used != set(files):
            raise SystemExit(f"folds_json files differ from the data files.\n only in folds: {sorted(used - set(files))}"
                             f"\n only in data : {sorted(set(files) - used)}")
        print(f"folds from {args.folds_json}")
    else:
        folds = RL.make_folds(files, smap)
        print("folds rebuilt with run_loso.make_folds (use --folds_json to guarantee identical folds)")

    tag_full = tag + ("_ctx" if args.context == "summary" else "") + ("" if args.soft_targets else "_hard")
    out_dir = args.out_dir or os.path.join(args.results_dir, f"{RL.next_exp_id(args.results_dir)}_{tag_full}_{args.patient}")
    os.makedirs(out_dir, exist_ok=True)
    print(f"output folder: {out_dir}")
    json.dump({"folds": folds, "args": vars(args)}, open(os.path.join(out_dir, "folds.json"), "w"), indent=2)

    fit_rows, extras_acc = [], {}
    for fold in folds:
        fdn = f"fold{fold['id']}_{fold['test_seizure_file'].replace('.edf', '')}"
        fdir = os.path.join(out_dir, fdn)
        os.makedirs(fdir, exist_ok=True)
        Xtr, ytr, str_, _ = RL.make_part(fold["train"], per_last)
        Xva, yva, sva, gva = RL.make_part(fold["val"], per_last)
        Xte, yte, ste, gte = RL.make_part(fold["test"], per_last)
        np.savez(os.path.join(fdir, "val.npz"), labels=yva, soft_labels=sva, groups=gva)
        np.savez(os.path.join(fdir, "test.npz"), labels=yte, soft_labels=ste, groups=gte)
        pi_true = np.bincount(ytr, minlength=4).tolist()
        pi_bal = np.bincount(ytr[RL.balance_idx(ytr, 0, args.inter_ratio, args.post_ratio)], minlength=4).tolist()
        fc = {**cfg, "val_files": fold["val"], "test_files": fold["test"], "train_files": fold["train"],
              "train_distribution": pi_true, "train_balanced_distribution": pi_bal, "baseline": tag}
        json.dump(fc, open(os.path.join(fdir, "fold_config.json"), "w"), indent=2, default=str)
        n_tr_seiz = sum(1 for f in fold["train"] if smap[f])
        print(f"\n=== fold {fold['id']} test={fold['test_seizure_file']} | train seizures {n_tr_seiz} | "
              f"train dist {pi_true} -> balanced {pi_bal} | val n={len(yva)} test n={len(yte)}")
        for seed in args.seeds:
            sdir = os.path.join(fdir, f"seed{seed}")
            os.makedirs(sdir, exist_ok=True)
            keep = RL.balance_idx(ytr, seed, args.inter_ratio, args.post_ratio)
            Xb, yb, sb = Xtr[keep], ytr[keep], str_[keep]
            t0 = time.time()
            Pv, Pt, info, extras, artifacts = fit_one(Xb, yb, sb, Xva, yva, Xte, seed, args)
            assert Pv.shape == (len(yva), 4) and Pt.shape == (len(yte), 4)
            for name, P, y in (("val", Pv, yva), ("test", Pt, yte)):
                np.savez_compressed(os.path.join(sdir, f"predictions_{name}.npz"), probs=P.astype(np.float32),
                                    y_true=y, y_pred=P.argmax(1))
            if artifacts:
                import joblib
                joblib.dump(artifacts, os.path.join(sdir, "model.joblib"))
            row = {"fold": fold["id"], "seed": seed, "n_train_balanced": len(yb),
                   "train_class_counts": json.dumps(np.bincount(yb, minlength=4).tolist()),
                   "seconds": round(time.time() - t0, 1), **info}
            fit_rows.append(row)
            for k, v in extras.items():
                extras_acc.setdefault(k, []).append(np.asarray(v, float))
            print(f"  seed {seed}: {json.dumps({k: v for k, v in info.items()})} ({row['seconds']}s)")

    keys = sorted({k for r in fit_rows for k in r})
    with open(os.path.join(out_dir, "fits.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(fit_rows)
    if extras_acc:
        with open(os.path.join(out_dir, f"feature_importance_{tag}.csv"), "w", newline="") as fh:
            names = sorted(extras_acc)
            cols = ["feature"] + [f"{n}_{s}" for n in names for s in ("mean", "sd")]
            w = csv.writer(fh); w.writerow(cols)
            for i, fn in enumerate(feat_names):
                row = [fn]
                for n in names:
                    arr = np.stack(extras_acc[n])[:, i]
                    row += [float(arr.mean()), float(arr.std(ddof=1)) if len(arr) > 1 else 0.0]
                w.writerow(row)
    json.dump({"tag": tag, "args": vars(args), "model_config": config_extra, "feature_names": feat_names,
               "channel_names_from_features": chans, "data_config": {k: cfg.get(k) for k in (
                   "channel_set", "feature_set", "window_sec", "overlap", "seq_len", "seq_stride", "filter_mode",
                   "label_scheme", "cross_file_labels", "raw_normalization", "label_scheme", "output_dir")},
               "n_folds": len(folds), "seeds": args.seeds, "runtime_s": time.time() - t_start},
              open(os.path.join(out_dir, "config.json"), "w"), indent=2, default=str)
    with open(os.path.join(out_dir, "README_baseline.txt"), "w") as fh:
        fh.write(f"Baseline '{tag}' on {args.patient} | data_dir={args.data_dir} | folds={len(folds)} seeds={args.seeds}\n"
                 f"Input ({args.context}): " + ("last-timestep feature vector of each stored sequence, no temporal context, "
                 if args.context == "none" else "last/mean/std/slope of each feature over the stored 4-min sequence, ")
                 + f"({len(feat_names)} features). Labels: {'soft (weighted duplicates)' if args.soft_targets else 'hard'}.\n"
                 f"Balancing: inter_ratio={args.inter_ratio} post_ratio={args.post_ratio} (run_loso.balance_idx, TRAIN only).\n"
                 f"Model config: {json.dumps(config_extra)}\n"
                 f"Event scoring: run_loso.py --only_eval (evaluate_events.py) smooth_k={args.smooth_k} "
                 f"persist_n={args.persist_n} sop_min={args.sop_min} sph_min={args.sph_min}.\n"
                 f"Compare with the TCN by sensitivity at matched FA/h, not by window F1.\n")

    cmd = [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "run_loso.py"),
           "--data_dir", args.data_dir, "--patient", args.patient, "--summary", summary, "--out_dir", out_dir,
           "--only_eval", "--seeds", *[str(s) for s in args.seeds], "--smooth_k", str(args.smooth_k),
           "--persist_n", str(args.persist_n), "--sop_min", str(args.sop_min), "--sph_min", str(args.sph_min)]
    printable = " ".join(f'"{c}"' if " " in c else c for c in cmd[1:])
    open(os.path.join(out_dir, "eval_command.txt"), "w").write("python " + printable + "\n")
    if args.no_eval:
        print(f"\nPredictions written. Score them with:\n  python {printable}")
        return out_dir
    print("\n" + "=" * 70 + "\nEVENT-LEVEL EVALUATION (run_loso.py --only_eval, same evaluator as the TCN)\n" + "=" * 70)
    sys.stdout.flush()
    rc = subprocess.call(cmd)
    if rc != 0:
        raise SystemExit(f"run_loso.py --only_eval failed (exit {rc}). Predictions are in {out_dir}; "
                         f"rerun the command in {out_dir}/eval_command.txt")
    print(f"\nDONE. Results in {out_dir}  (loso_summary_eval_k{args.smooth_k}.csv, loso_events_eval_k{args.smooth_k}.json, "
          f"README_eval_k{args.smooth_k}.txt, fits.csv)")
    return out_dir