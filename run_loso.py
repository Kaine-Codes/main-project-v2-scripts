"""
run_loso.py  (v2)
=================
Leave-one-seizure-out cross-validation for ONE patient, >= 3 seeds, event-level results.

Re-uses the sequences built by pipeline_patient.py ({pid}_train/val/test.npz + config), re-partitions
them by EDF file, trains eeg_tcn.EEG_TCN per fold/seed, then evaluates with evaluate_events.py.

FOLDS (n = number of seizure files, e.g. 5 for CHB08)
  fold i : TEST  = seizure file i + the i-th chronological chunk of the non-seizure files
           VAL   = seizure file i+1 (cyclic) + the (i+1)-th chunk  -> checkpoint choice + THRESHOLD choice
           TRAIN = everything else (Interictal + Postictal undersampled to the Preictal count)

WHAT IS REPORTED (per variant raw / prior, mean +- SD over seeds, pooled over the 5 test seizures)
  * strict sensitivity (alarm edge inside the 20-min pre-onset window) and, separately, the number of
    seizures where an EARLY alarm was already ON when the window opened ("early-persisting");
  * false alarms / hour, and how many false alarms were early alarms that persisted into a window;
  * mean lead time WITH the number of detected seizures behind it (per-seizure leads are kept in
    loso_events.json);
  * rows "val@0.25", "val@0.5", "val@1": each fold's threshold is chosen on that fold's VALIDATION predictions
    for a PRE-DECLARED false-alarm budget (evaluate_events.select_threshold, --fa_targets, FA/h) and frozen
    before looking at test;
  * variant "ens": the average of the seeds' probabilities per fold (a 3-model ensemble; no SD, one value);
  * every alarm edge (time, kind, counted as FA?, distance to nearest seizure) in loso_events.json.
The fixed-threshold rows (0.3..0.9) are a diagnostic sweep: do not pick the best one on test data.

THRESHOLD ANALYSIS (added 2026-12-02)
  At the end of every run (training or --only_eval) threshold_analysis.py is called on the run folder:
  per-patient sweep plots (sensitivity / FA/h / trade-off curve / per-seizure heatmap), confusion matrices
  of the best checkpoints (also appended to README*.txt) and a false-alarm context analysis, written to
  <out_dir>/threshold_analysis[_tag]/. --no_threshold_analysis switches it off; --analysis_thr_grid and
  --fa_context_thr change the sweep grid / the threshold of the false-alarm analysis. It only reads saved
  predictions, so a failure there never loses training results (re-run: python threshold_analysis.py
  --exp_dir <out_dir>).

CALIBRATION LEAK
  Default: the raw-EEG calibration mean/std inside the .npz files was fitted on the ORIGINAL train files
  (some are test files in a fold). I expect the effect to be near zero (see README of this change) but it
  is not proven. --recalibrate removes it exactly: for every fold, features are REGENERATED from the EDFs
  with a calibration fitted on that fold's training EDFs only (slow: ~one pipeline_patient run per fold;
  needs mne + the EDFs + pipeline_patient.py/preprocess_chbmit.py).

Usage:
  python run_loso.py --data_dir 4s_windows_v2 --patient chb08 --summary "CHB DATASET/chb08/chb08-summary.txt" \
      --seeds 42 123 2026 --epochs 50                     # -> results/exp_NNN_loso_chb08
  python run_loso.py ... --recalibrate --edf_dir "CHB DATASET/chb08"
  # re-score saved predictions (no training), predictions possibly stored elsewhere:
  python run_loso.py --data_dir 4s_windows_v2 --patient chb08 --summary ... --out_dir results/exp_018_loso_chb08 \
      --only_eval --smooth_k 5 [--pred_dir other/folder]
"""
import argparse
import csv
import glob
import json
import os
import re
import time
from collections import defaultdict
from dataclasses import asdict, replace

import numpy as np

import evaluate_events as EV

THR_GRID = EV.THR_GRID


# ----------------------------------------------------------------------------- numbering
def next_exp_id(results_dir):
    """Same rule as eeg_tcn.get_next_experiment_id: highest exp_NNN in results_dir + 1."""
    os.makedirs(results_dir, exist_ok=True)
    mx = 0
    for path in glob.glob(os.path.join(results_dir, "exp_*")):
        m = re.match(r"exp_(\d+)", os.path.basename(path))
        if m:
            mx = max(mx, int(m.group(1)))
    return f"exp_{mx + 1:03d}"


# ----------------------------------------------------------------------------- data
def load_all(data_dir, pid):
    cfg = json.load(open(os.path.join(data_dir, f"{pid}_config.json")))
    per_file, feat_names = {}, None
    for part in ("train", "val", "test"):
        a = np.load(os.path.join(data_dir, f"{pid}_{part}.npz"))
        X, y, g = a["features"], a["labels"], a["groups"]
        soft = a["soft_labels"] if "soft_labels" in a.files else np.eye(4, dtype=np.float32)[y]
        feat_names = a["feature_names"]
        for gi, fname in enumerate(cfg[f"{part}_files"]):
            m = g == gi
            if m.any():
                per_file[fname] = (X[m], y[m], soft[m])       # order inside a file preserved
    return cfg, per_file, feat_names


def regenerate_fold(fold, cfg, edf_dir, summary):
    """EXACT fix of the calibration leak: recompute calibration from THIS fold's training EDFs only and
    regenerate every file's features with it. Reuses the pipeline's own functions (not run in the
    sandbox where this was written -- test on one fold first)."""
    from dataclasses import fields
    import pipeline_patient as PP
    pcfg = PP.PipelineConfig(**{f.name: cfg[f.name] for f in fields(PP.PipelineConfig) if f.name in cfg})
    pcfg.patient_dir = edf_dir

    def info(fn):
        return {"path": os.path.join(edf_dir, fn), "filename": fn}

    calib_mean = calib_std = None
    if pcfg.raw_normalization == "baseline":
        calib_mean, calib_std, n = PP.compute_training_calibration([info(f) for f in fold["train"]],
                                                                   summary, pcfg)
        print(f"  [recalibrate] fold {fold['id']}: calibration from {len(fold['train'])} TRAIN EDFs, "
              f"{n:,} interictal samples")
    allf = list(fold["train"]) + list(fold["val"]) + list(fold["test"])
    X, y, g, s = PP.process_partition([info(f) for f in allf], summary, pcfg, calib_mean, calib_std, "FOLD")
    if X is None:
        raise SystemExit("regenerate_fold: no usable data")
    per_file = {}
    for gi, f in enumerate(allf):
        m = g == gi
        if m.any():
            per_file[f] = (X[m], y[m], s[m])
    return per_file, calib_mean, calib_std


def make_part(files, per_file):
    Xs, ys, ss, gs = [], [], [], []
    for gi, f in enumerate(files):
        if f not in per_file:
            continue
        X, y, s = per_file[f]
        Xs.append(X); ys.append(y); ss.append(s)
        gs.append(np.full(len(y), gi, dtype=np.int32))      # gi = index in the fold's file list
    return (np.concatenate(Xs), np.concatenate(ys), np.concatenate(ss), np.concatenate(gs))


def make_folds(files, seizure_map):
    files = sorted(files)
    sz = [f for f in files if seizure_map.get(f)]
    ns = [f for f in files if not seizure_map.get(f)]
    n = len(sz)
    if n < 3:
        raise SystemExit(f"Need >= 3 seizure files for LOSO, found {n}")
    chunks = [list(c) for c in np.array_split(np.array(ns, dtype=object), n)]
    folds = []
    for i in range(n):
        test = sorted([sz[i]] + chunks[i])
        val = sorted([sz[(i + 1) % n]] + chunks[(i + 1) % n])
        train = sorted(set(files) - set(test) - set(val))
        folds.append({"id": i, "test_seizure_file": sz[i], "train": train, "val": val, "test": test})
    return folds


def balance_idx(y, seed, inter_ratio=1.0, post_ratio=1.0):
    """Undersample Interictal / Postictal to ratio x (Preictal count). ratio 1 = the old behaviour
    (equal counts); ratio 0 = keep ALL sequences of that class."""
    rng = np.random.default_rng(seed)
    counts = np.bincount(y, minlength=4)
    base = int(counts[1])
    if base == 0:
        raise SystemExit("No Preictal sequences in this fold's training set")
    keep = []
    for c in range(4):
        idx = np.where(y == c)[0]
        ratio = inter_ratio if c == 0 else post_ratio if c == 3 else None
        if ratio is not None and ratio > 0 and len(idx) > int(round(ratio * base)):
            idx = rng.choice(idx, int(round(ratio * base)), replace=False)
        keep.append(idx)
    keep = np.concatenate(keep)
    rng.shuffle(keep)
    return keep


# ----------------------------------------------------------------------------- training
def train_one(seed_dir, tr, va, te, in_ch, seq_len, seed, args):
    import torch
    import eeg_tcn as T
    torch.manual_seed(seed)
    np.random.seed(seed)
    tl, vl = T.build_dataloaders(tr, va, batch_size=args.batch_size, num_workers=0, seq_len=seq_len,
                                 feature_scaling=args.feature_scaling, soft_targets=args.soft_targets)
    model = T.EEG_TCN(in_channels=in_ch, kernel_size=3, dropout=0.2,
                      channel_sizes=tuple(int(c) for c in args.channel_sizes.split(",")),
                      convs_per_block=1, readout="last", norm="layer", conv=args.conv)
    model.check_receptive_field(seq_len)
    cfg = T.TrainConfig(epochs=args.epochs, lr=args.lr, batch_size=args.batch_size,
                        out_path=os.path.join(seed_dir, "best_model.pth"), test_npz=te,
                        class_weighting=args.class_weighting, early_stopping=False,
                        lr_scheduler="none", seq_len=seq_len, selection_metric="macro_f1",
                        feature_scaling=args.feature_scaling, seed=seed,
                        soft_targets=args.soft_targets)
    T.train_model(model, tl, vl, cfg, exp_dir=seed_dir,
                  exp_config={"seed": seed, "train_npz": tr, "val_npz": va, "test_npz": te})


# ----------------------------------------------------------------------------- predictions
def pred_path(root, fold_dirname, seed, split):
    return os.path.join(root, fold_dirname, f"seed{seed}", f"predictions_{split}.npz")


def diagnose_missing(path):
    d = os.path.dirname(path)
    lines = [f"  missing predictions file: {path}"]
    if os.path.isdir(d):
        lines.append(f"  the folder exists but contains: {sorted(os.listdir(d))}")
    else:
        parent = os.path.dirname(d)
        if os.path.isdir(parent):
            lines.append(f"  folder {d} does not exist; {parent} contains: {sorted(os.listdir(parent))[:12]}")
        else:
            lines.append(f"  neither {d} nor its parent exist (wrong --out_dir / --pred_dir?)")
    lines.append("  hints: use --pred_dir to point at where the predictions really are; the seed must have been "
                 "trained; predictions_*.npz only exist for runs made with the patched eeg_tcn.py.")
    return "\n".join(lines)


# ----------------------------------------------------------------------------- aggregation
def pool(rows):
    g = defaultdict(list)
    for r in rows:
        g[(r["variant"], r["thr_key"], r["seed"])].append(r)
    out = {}
    for k, rs in g.items():
        n = sum(r["n_seizures"] for r in rs)
        ex = sum(r["exposure_h"] for r in rs)
        leads = [l for r in rs for l in r["leads_s"]]
        hits = sum(r["hits"] for r in rs)
        early = sum(r["early"] for r in rs)
        fa = sum(r["fa"] for r in rs)
        out[k] = {"n": n, "hits": hits, "early": early, "sens": hits / n, "sens_len": (hits + early) / n,
                  "fa": fa, "fa_early": sum(r["fa_early"] for r in rs),
                  "fa_h": fa / ex if ex else float("nan"),
                  "lead_min": float(np.mean(leads)) / 60 if leads else float("nan")}
    return out


def sd(x):
    return float(np.std(x, ddof=1)) if len(x) > 1 else 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--patient", default="chb08")
    ap.add_argument("--out_dir", default=None,
                    help="default: results/exp_NNN_loso_<patient> (auto-numbered, same counter as eeg_tcn.py)")
    ap.add_argument("--results_dir", default="results")
    ap.add_argument("--summary", default=None)
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 123, 2026])
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--batch_size", type=int, default=64)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--channel_sizes", default="32,32,48,48,64,64")
    ap.add_argument("--conv", default="depthwise", choices=["depthwise", "standard"],
                    help="TCN conv type: depthwise-separable (default, as in exp_019-021) or standard causal Conv1d")
    ap.add_argument("--feature_scaling", default="robust", choices=["none", "robust"])
    ap.add_argument("--class_weighting", default="none", choices=["none", "inverse_freq"])
    ap.add_argument("--no_soft_targets", action="store_true")
    ap.add_argument("--smooth_k", type=int, default=3)
    ap.add_argument("--fa_targets", type=float, nargs="+", default=[0.25, 0.5, 1.0],
                    help="validation FA/h budgets for the validation-chosen thresholds (default 0.25 0.5 1.0)")
    ap.add_argument("--persist_n", type=int, default=1,
                    help="alarm only after N consecutive decisions above threshold (1 = off)")
    ap.add_argument("--sop_min", type=float, default=20.0,
                    help="pre-onset window (min) in which an alarm counts as a hit (primary: 20)")
    ap.add_argument("--sph_min", type=float, default=0.0,
                    help="alarms later than this many minutes before onset are not hits (default 0)")
    ap.add_argument("--no_ctx_zones", action="store_true",
                    help="do not exclude pre/post zones of seizures in NEIGHBOURING files from the FA count")
    ap.add_argument("--no_ensemble", action="store_true")
    ap.add_argument("--inter_ratio", type=float, default=1.0,
                    help="training Interictal sequences = ratio x Preictal count (1 = old behaviour, "
                         "0 = use ALL interictal data)")
    ap.add_argument("--post_ratio", type=float, default=1.0,
                    help="same for Postictal (default 1)")
    ap.add_argument("--recalibrate", action="store_true",
                    help="regenerate each fold's features from the EDFs with training-only calibration")
    ap.add_argument("--edf_dir", default=None, help="folder with the EDFs (default: patient_dir in the config)")
    ap.add_argument("--resume", action="store_true", help="skip runs whose predictions_test.npz exists")
    ap.add_argument("--only_eval", action="store_true", help="never train; evaluate existing predictions")
    ap.add_argument("--pred_dir", default=None,
                    help="with --only_eval: read predictions from this experiment folder instead of --out_dir")
    ap.add_argument("--no_threshold_analysis", action="store_true",
                    help="skip threshold_analysis.py at the end (sweep plots, confusion matrices, FA context)")
    ap.add_argument("--analysis_thr_grid", type=float, nargs="+", default=list(THR_GRID),
                    help="thresholds for the threshold analysis (default 0.1 ... 0.9)")
    ap.add_argument("--fa_context_thr", type=float, default=0.5,
                    help="threshold at which false alarms are analysed in context (default 0.5 = primary)")
    args = ap.parse_args()
    args.soft_targets = not args.no_soft_targets
    if args.pred_dir and not args.only_eval:
        raise SystemExit("--pred_dir only makes sense together with --only_eval")

    if args.out_dir is None:
        if args.only_eval:
            raise SystemExit("--only_eval needs --out_dir (where the fold folders / outputs live)")
        args.out_dir = os.path.join(args.results_dir, f"{next_exp_id(args.results_dir)}_loso_{args.patient}")
    os.makedirs(args.out_dir, exist_ok=True)
    pred_root = args.pred_dir or args.out_dir
    print(f"Experiment folder: {args.out_dir}" + (f"   (predictions read from {pred_root})" if args.pred_dir else ""))

    cfg_path = os.path.join(args.data_dir, f"{args.patient}_config.json")
    folds_path = os.path.join(args.out_dir, "folds.json")
    per_file = feat_names = None
    if args.only_eval and os.path.isfile(folds_path):
        cfg = json.load(open(cfg_path))
        folds = json.load(open(folds_path))["folds"]
        files = sorted({f for fo in folds for f in fo["train"] + fo["val"] + fo["test"]})
    else:
        cfg, per_file, feat_names = load_all(args.data_dir, args.patient)
        files = sorted(per_file)
        folds = None
    summary = args.summary or glob.glob(os.path.join(cfg["patient_dir"], "*-summary.txt"))[0]
    smap = EV.load_seizure_map(files, summary)
    if folds is None:
        folds = make_folds(files, smap)
    seq_len, stride, hop, win = EV.seq_params(cfg)
    edf_dir = args.edf_dir or cfg["patient_dir"]
    base = EV.EventParams(smooth_k=args.smooth_k, min_on_n=args.persist_n, sop_sec=args.sop_min * 60,
                          sph_sec=args.sph_min * 60)
    ctx_map = {} if args.no_ctx_zones else EV.load_ctx_map(files, summary, base.sop_sec + base.post_excl_sec)
    n_ctx = sum(len(v) for v in ctx_map.values())
    print(f"alarm params: smooth_k={base.smooth_k} persist_n={base.min_on_n} window={args.sop_min:g} min "
          f"sph={args.sph_min:g} min | cross-file zones: {n_ctx if ctx_map else 'off/unavailable'}")
    vkeys = [f"val@{t:g}" for t in args.fa_targets]

    print(f"{len(files)} files, {sum(1 for f in files if smap[f])} seizure files, {len(folds)} folds, "
          f"seeds {args.seeds}" + ("  [RECALIBRATE per fold]" if args.recalibrate and not args.only_eval else ""))
    for f in folds:
        print(f"  fold {f['id']}: test={f['test']}  val={f['val']}  (train {len(f['train'])} files)")
    if not args.only_eval or not os.path.isfile(folds_path):
        json.dump({"folds": folds, "args": vars(args)}, open(folds_path, "w"), indent=2)

    rows, seizure_rows, sel_log, missing = [], [], [], []
    collapse = np.array([0, 1, 2, 0])
    from sklearn.metrics import f1_score

    def record(vname, seed_key, fold, P, Pv, y_true, gte, gva, vsmap):
        f1_3 = f1_score(collapse[y_true], collapse[P.argmax(1)], average="macro", zero_division=0)
        todo = [(thr, thr) for thr in THR_GRID]
        if Pv is not None:
            vctx = {f: ctx_map.get(f, []) for f in fold["val"]}
            for ft, key in zip(args.fa_targets, vkeys):
                thr_sel, info = EV.select_threshold(Pv, gva, fold["val"], vsmap, seq_len, stride, hop, win,
                                                    args.smooth_k, ft, base=base, ctx_map=vctx)
                todo.append((key, thr_sel))
                sel_log.append({"variant": vname, "fold": fold["id"], "seed": seed_key, "key": key,
                                "thr": thr_sel, "reason": info["reason"]})
        else:
            print(f"  [warn] no validation predictions: the val@ rows are skipped for {vname}/{seed_key}")
        for key, thr in todo:
            res = EV.evaluate_partition(P, gte, fold["test"], smap, seq_len, stride, hop, win,
                                        replace(base, thr_on=thr), ctx_map)
            s_ = EV.summarize(res)
            keep_detail = key == 0.5 or isinstance(key, str)
            rows.append({"variant": vname, "thr_key": key, "thr": thr, "seed": seed_key, "fold": fold["id"],
                         "n_seizures": s_["n_seizures"], "hits": s_["hits"], "early": s_["early_persisting"],
                         "fa": s_["false_alarms"], "fa_early": s_["fa_early_persisting"],
                         "exposure_h": res["exposure_h"], "f1_3class": f1_3, "leads_s": s_["leads_s"],
                         "alarms": res["alarms"] if keep_detail else None})
            if keep_detail:
                for z in res["seizures"]:
                    seizure_rows.append({"variant": vname, "thr_key": key, "thr": thr, "seed": seed_key,
                                         "fold": fold["id"], **z})

    for fold in folds:
        fold_preds = {}
        fdn = f"fold{fold['id']}_{fold['test_seizure_file'].replace('.edf', '')}"
        fdir = os.path.join(args.out_dir, fdn)
        os.makedirs(fdir, exist_ok=True)
        va_npz, te_npz, fc_path = (os.path.join(fdir, "val.npz"), os.path.join(fdir, "test.npz"),
                                   os.path.join(fdir, "fold_config.json"))

        Xtr = ytr = str_ = None
        if args.only_eval and all(os.path.isfile(p) for p in (va_npz, te_npz, fc_path)):
            gva, gte = np.load(va_npz)["groups"], np.load(te_npz)["groups"]
            fc = json.load(open(fc_path))
            pi_true, pi_bal = fc["train_distribution"], fc["train_balanced_distribution"]
        else:
            if args.only_eval and per_file is None:
                raise SystemExit(f"--only_eval: {fdir} lacks val.npz/test.npz/fold_config.json and --out_dir has "
                                 f"no earlier run to read them from. Run once without --only_eval, or point "
                                 f"--out_dir at the original experiment folder (use --pred_dir for predictions).")
            pf, cm, cs = (per_file, None, None)
            if args.recalibrate and not args.only_eval:
                pf, cm, cs = regenerate_fold(fold, cfg, edf_dir, summary)
            Xtr, ytr, str_, _ = make_part(fold["train"], pf)
            Xva, yva, sva, gva = make_part(fold["val"], pf)
            Xte, yte, ste, gte = make_part(fold["test"], pf)
            np.savez(va_npz, features=Xva, labels=yva, soft_labels=sva, groups=gva, feature_names=feat_names)
            np.savez(te_npz, features=Xte, labels=yte, soft_labels=ste, groups=gte, feature_names=feat_names)
            pi_true = np.bincount(ytr, minlength=4).tolist()
            if pi_true[1] == 0:  # e.g. chb11 fold 1: the only training seizure has no recorded preictal period
                print(f"\n[warn] fold {fold['id']} (test {fold['test_seizure_file']}) SKIPPED: "
                      f"0 Preictal sequences in its training set, cannot train. Train dist {pi_true}")
                continue
            pi_bal = np.bincount(ytr[balance_idx(ytr, 0, args.inter_ratio, args.post_ratio)], minlength=4).tolist()
            fc = {**cfg, "val_files": fold["val"], "test_files": fold["test"], "train_files": fold["train"],
                  "train_distribution": pi_true, "train_balanced_distribution": pi_bal,
                  "recalibrated": bool(args.recalibrate),
                  "calibration_mean": None if cm is None else np.asarray(cm).tolist(),
                  "calibration_std": None if cs is None else np.asarray(cs).tolist()}
            json.dump(fc, open(fc_path, "w"), indent=2, default=str)
        print(f"\n=== fold {fold['id']} (test seizure {fold['test_seizure_file']}) "
              f"train dist {pi_true} -> balanced {pi_bal}")
        in_ch = None if Xtr is None else Xtr.shape[-1]

        for seed in args.seeds:
            sdir = os.path.join(args.out_dir, fdn, f"seed{seed}")
            p_test = pred_path(pred_root, fdn, seed, "test")
            p_val = pred_path(pred_root, fdn, seed, "val")
            if not args.only_eval and not (args.resume and os.path.isfile(p_test)):
                os.makedirs(sdir, exist_ok=True)
                keep = balance_idx(ytr, seed, args.inter_ratio, args.post_ratio)
                tr_npz = os.path.join(sdir, "train_bal.npz")
                np.savez(tr_npz, features=Xtr[keep], labels=ytr[keep], soft_labels=str_[keep],
                         groups=np.zeros(len(keep), dtype=np.int32), feature_names=feat_names)
                t0 = time.time()
                train_one(sdir, tr_npz, va_npz, te_npz, in_ch, seq_len, seed, args)
                os.remove(tr_npz)
                print(f"  seed {seed} done in {time.time() - t0:.0f}s")
            if not os.path.isfile(p_test):
                print(diagnose_missing(p_test))
                missing.append(p_test)
                continue

            pr = np.load(p_test)
            probs, y_true = pr["probs"], pr["y_true"]
            if len(probs) != len(gte):
                raise SystemExit(f"{p_test}: {len(probs)} predictions but test.npz has {len(gte)} sequences "
                                 f"-- predictions come from a different data/fold definition.")
            vprobs = None
            if os.path.isfile(p_val):
                vprobs = np.load(p_val)["probs"]
                if len(vprobs) != len(gva):
                    raise SystemExit(f"{p_val}: {len(vprobs)} predictions but val.npz has {len(gva)} sequences")
            else:
                print(f"  [warn] no validation predictions ({p_val}): the val@ rows are skipped for seed {seed}")

            vsmap = {f: smap[f] for f in fold["val"]}
            fold_preds[seed] = (probs, vprobs)
            for vname in ("raw", "prior"):
                f_ = (lambda P: P) if vname == "raw" else (lambda P: EV.prior_correct(P, pi_bal, pi_true))
                record(vname, seed, fold, f_(probs), None if vprobs is None else f_(vprobs), y_true, gte, gva, vsmap)

        if (not args.no_ensemble) and len(fold_preds) >= 2:
            Pe = np.mean([p[0] for p in fold_preds.values()], axis=0)
            vs = [p[1] for p in fold_preds.values()]
            Pve = np.mean(vs, axis=0) if all(v is not None for v in vs) else None
            record("ens", 0, fold, Pe, Pve, y_true, gte, gva, {f: smap[f] for f in fold["val"]})

    if missing and not rows:
        raise SystemExit(f"\nNothing evaluated: all {len(missing)} prediction files are missing (see above).")
    if missing:
        print(f"\n[warn] {len(missing)} prediction file(s) were missing and skipped.")

    # ------------------------------------------------------------------ report
    pooled = pool(rows)
    keys = THR_GRID + vkeys
    summary_rows = []
    present = [v for v in ("raw", "ens", "prior") if any(r["variant"] == v for r in rows)]
    print("\n" + "=" * 104)
    print(f"LOSO RESULTS  ({len(folds)} folds; pooled over all test seizures per seed, mean +- SD over seeds; "
          f"ens = one ensemble of the seeds)")
    print("=" * 104)
    for vname in present:
        seeds_v = sorted({r["seed"] for r in rows if r["variant"] == vname})
        print(f"\n[{vname}] seeds {seeds_v}")
        print("   thr    | strict sens        | +early-persist | FA/h          | early-pers FA | lead min (n detected/seed)")
        for key in keys:
            ps = [pooled[(vname, key, s_)] for s_ in seeds_v if (vname, key, s_) in pooled]
            if not ps:
                continue
            g = lambda f: np.array([p[f] for p in ps], float)
            lead = g("lead_min")
            r = {"variant": vname, "thr": key, "n_seeds": len(ps),
                 "sens_mean": g("sens").mean(), "sens_sd": sd(g("sens")),
                 "sens_lenient_mean": g("sens_len").mean(),
                 "fa_h_mean": np.nanmean(g("fa_h")), "fa_h_sd": sd(g("fa_h")),
                 "fa_early_mean": g("fa_early").mean(),
                 "lead_min_mean": float(np.nanmean(lead)) if np.isfinite(lead).any() else float("nan"),
                 "hits_per_seed": g("hits").mean(), "early_per_seed": g("early").mean(), "n_per_seed": ps[0]["n"]}
            summary_rows.append(r)
            tag_k = f"{key:.1f}" if not isinstance(key, str) else key
            print(f"   {tag_k:<7}| {r['sens_mean']:.2f}+-{r['sens_sd']:.2f} ({r['hits_per_seed']:.1f}/{r['n_per_seed']})"
                  f" | {r['sens_lenient_mean']:.2f} (+{r['early_per_seed']:.1f})"
                  f"     | {r['fa_h_mean']:.2f}+-{r['fa_h_sd']:.2f}   | {r['fa_early_mean']:.1f}"
                  f"           | {r['lead_min_mean']:.1f} ({r['hits_per_seed']:.1f})")
        f1s = [np.mean([r["f1_3class"] for r in rows if r["variant"] == vname and r["seed"] == s_
                        and r["thr_key"] == 0.5]) for s_ in seeds_v]
        print(f"   3-class window macro-F1 at thr 0.5 (mean over folds, then seeds): {np.mean(f1s):.3f} +- {sd(f1s):.3f}")
    print("\n   val@X rows: per-fold threshold chosen on that fold's VALIDATION predictions for a budget of X "
          "false alarms/h, frozen before test. Chosen thresholds [raw]:")
    for key in vkeys:
        by = defaultdict(list)
        for x in sel_log:
            if x["variant"] == "raw" and x["key"] == key:
                by[x["fold"]].append(x["thr"])
        print(f"     {key}: " + "  ".join(f"fold{k}: {v}" for k, v in sorted(by.items())))

    print("\nPer-seizure outcomes (strict rule): hit / early-persisting / miss over seeds; leads in minutes:")
    for vname in [v for v in present if v != "prior"]:
        for key in [0.5] + vkeys:
            by = defaultdict(list)
            for z in seizure_rows:
                if z["variant"] == vname and z["thr_key"] == key:
                    by[z["file"]].append(z)
            for f, zs in sorted(by.items()):
                o = [z["outcome"] for z in zs]
                leads = [round(z["lead_s"] / 60, 1) for z in zs if z["hit"]]
                lab = f"thr {key}" if not isinstance(key, str) else key
                print(f"   [{vname} {lab}] {f}: hit {o.count('hit')} / early-pers. "
                      f"{o.count('early_alarm_persisting')} / miss {o.count('miss')}   leads {leads}")

    print("\nFalse alarms at thr 0.5 [raw]: same time in several seeds = systematic, not seed noise")
    cnt = defaultdict(lambda: {"seeds": set(), "rec": None})
    for r in rows:
        if r["variant"] == "raw" and r["thr_key"] == 0.5 and r["alarms"]:
            for a in r["alarms"]:
                if a["counted_fa"]:
                    k = (a["file"], int(round(a["t_s"] / 60)))
                    cnt[k]["seeds"].add(r["seed"]); cnt[k]["rec"] = a
    for (f, tm), v in sorted(cnt.items()):
        a = v["rec"]
        rel = f"{a['rel_onset_s']/60:+.0f} min vs nearest onset" if a["rel_onset_s"] is not None else "no seizure in file"
        print(f"   {f} t~{tm:3d} min  seeds {sorted(v['seeds'])}  {rel}"
              + ("  [persists into a pre-onset window]" if a["persists_into_window"] else ""))
    if not cnt:
        print("   (none)")

    tag = ""
    if args.only_eval:
        tag = f"_eval_k{args.smooth_k}"
        if args.persist_n != 1: tag += f"_p{args.persist_n}"
        if args.sop_min != 20: tag += f"_sop{args.sop_min:g}"
        if args.sph_min != 0: tag += f"_sph{args.sph_min:g}"
        if args.no_ctx_zones: tag += "_noctx"
    with open(os.path.join(args.out_dir, f"loso_summary{tag}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(summary_rows[0]))
        w.writeheader(); w.writerows(summary_rows)
    json.dump({"rows": rows, "seizures": seizure_rows, "val_selected_thresholds": sel_log,
               "fa_targets": args.fa_targets, "alarm_params": asdict(base)},
              open(os.path.join(args.out_dir, f"loso_events{tag}.json"), "w"), indent=1, default=float)
    with open(os.path.join(args.out_dir, f"README{tag}.txt"), "w") as fh:
        fh.write(f"LOSO experiment {os.path.basename(args.out_dir)}  patient={args.patient}\n")
        fh.write(f"folds={len(folds)} seeds={args.seeds} epochs={args.epochs} lr={args.lr} "
                 f"channel_sizes={args.channel_sizes} conv={getattr(args, 'conv', 'depthwise')} feature_scaling={args.feature_scaling} "
                 f"class_weighting={args.class_weighting} soft_targets={args.soft_targets} smooth_k={args.smooth_k} "
                 f"fa_targets={args.fa_targets} persist_n={args.persist_n} sop_min={args.sop_min} "
                 f"sph_min={args.sph_min} inter_ratio={args.inter_ratio} post_ratio={args.post_ratio} ctx_zones={not args.no_ctx_zones} "
                 f"cross_file_labels={cfg.get('cross_file_labels', False)} "
                 f"recalibrated_per_fold={args.recalibrate} data_dir={args.data_dir}\n")
        if feat_names is None:
            try:
                feat_names = np.load(te_npz)["feature_names"]
            except Exception:
                pass
        if feat_names is not None:
            fh.write(f"features: {len(feat_names)} inputs, e.g. {feat_names[0]} ... {feat_names[-1]}\n")
        for r in summary_rows:
            if r["thr"] == 0.5 or isinstance(r["thr"], str):
                fh.write(f"[{r['variant']}] {r['thr']}: strict sens {r['sens_mean']:.2f}+-{r['sens_sd']:.2f} "
                         f"(+{r['early_per_seed']:.1f} early-persisting) FA/h {r['fa_h_mean']:.2f}+-{r['fa_h_sd']:.2f} "
                         f"lead {r['lead_min_mean']:.1f} min over {r['hits_per_seed']:.1f} detected/seed\n")
    print(f"\nSaved loso_summary{tag}.csv, loso_events{tag}.json (alarm timestamps), README{tag}.txt in {args.out_dir}")

    # ------------------------------------------------------------------ threshold analysis (2026-12-02)
    if not args.no_threshold_analysis:
        try:
            import threshold_analysis as TA
            TA.run_analysis(args.out_dir, summary=summary, pred_dir=args.pred_dir, seeds=args.seeds,
                            thr_grid=args.analysis_thr_grid, fa_thr=args.fa_context_thr,
                            smooth_k=args.smooth_k, persist_n=args.persist_n, sop_min=args.sop_min,
                            sph_min=args.sph_min, ctx_zones=not args.no_ctx_zones, tag=tag)
        except Exception as e:                                           # noqa: BLE001
            print(f"\n[warn] threshold analysis failed: {e!r}\n       All LOSO results above are saved. Re-run "
                  f"it alone with:  python threshold_analysis.py --exp_dir {args.out_dir}")


if __name__ == "__main__":
    main()