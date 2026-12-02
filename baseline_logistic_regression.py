"""
baseline_logistic_regression.py
===============================
Per-window multinomial Logistic Regression baseline, scored with the SAME LOSO folds, balancing, and event
evaluator as the TCN (see baseline_common.py for the protocol and the caveats).

  python baseline_logistic_regression.py --data_dir 4s_windows_v4 --patient chb08 \
      --summary "CHB DATASET/chb08/chb08-summary.txt" --folds_json results/exp_019_loso_chb08/folds.json

Model: sklearn LogisticRegression (L2, lbfgs, multinomial), class_weight=None (balance comes from undersampling,
as in exp_019). Features are scaled with a scaler fitted on the balanced TRAIN set only.
C: fixed (--C_grid 1.0 by default). With several values, C is chosen PER FOLD AND SEED by validation window
macro-F1 (the same selection metric the TCN uses for its checkpoint) -- never by test results.
Saved per fold/seed: model.joblib (scaler + model + coefficients), predictions_val/test.npz.
Convergence of every fit is recorded in fits.csv (columns converged, n_iter).
"""
import argparse
import warnings

import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.preprocessing import RobustScaler, StandardScaler

import baseline_common as BC


def fit_one(Xb, yb, sb, Xva, yva, Xte, seed, args):
    if args.scaler == "robust":
        scaler = RobustScaler().fit(Xb)
    elif args.scaler == "standard":
        scaler = StandardScaler().fit(Xb)
    else:
        scaler = None
    tf = (lambda X: X) if scaler is None else scaler.transform
    Zb, Zva, Zte = tf(Xb), tf(Xva), tf(Xte)
    if args.clip > 0:
        Zb, Zva, Zte = (np.clip(z, -args.clip, args.clip) for z in (Zb, Zva, Zte))
    if args.soft_targets:
        Zfit, yfit, wfit = BC.expand_soft(Zb, sb)
    else:
        Zfit, yfit, wfit = Zb, yb, None
    best = None
    for C in args.C_grid:
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            m = LogisticRegression(C=C, solver="lbfgs", max_iter=args.max_iter, random_state=seed)
            m.fit(Zfit, yfit, sample_weight=wfit)
        conv = not any(issubclass(x.category, ConvergenceWarning) for x in w)
        f1 = f1_score(yva, BC.full_proba(m, Zva).argmax(1), average="macro", zero_division=0)
        if best is None or f1 > best[0]:
            best = (f1, C, m, conv)
    f1, C, m, conv = best
    Pv, Pt = BC.full_proba(m, Zva), BC.full_proba(m, Zte)
    info = {"C": C, "val_macro_f1": round(float(f1), 4), "converged": bool(conv),
            "n_iter": int(np.max(m.n_iter_)), "n_fit_rows": len(Zfit)}
    extras = {"mean_abs_coef_scaled": np.abs(m.coef_).mean(0)}
    for c, name in enumerate(["interictal", "preictal", "ictal", "postictal"]):
        extras[f"coef_{name}"] = m.coef_[c] if c < m.coef_.shape[0] else np.zeros(Xb.shape[1])
    return Pv, Pt, info, extras, {"scaler": scaler, "model": m, "coef": m.coef_, "intercept": m.intercept_}


if __name__ == "__main__":
    ap = BC.add_common_args(argparse.ArgumentParser(description=__doc__,
                                                    formatter_class=argparse.RawDescriptionHelpFormatter))
    ap.add_argument("--C_grid", type=float, nargs="+", default=[1.0],
                    help="inverse regularisation strength(s); several => chosen by VALIDATION macro-F1 per fold/seed")
    ap.add_argument("--max_iter", type=int, default=2000)
    ap.add_argument("--scaler", default="robust", choices=["robust", "standard", "none"])
    ap.add_argument("--clip", type=float, default=0.0, help="clip scaled features to +-clip (0 = off)")
    args = ap.parse_args()
    BC.run_baseline(args, "lr", fit_one, {
        "model": "LogisticRegression", "solver": "lbfgs", "penalty": "l2", "multinomial": True,
        "C_grid": args.C_grid, "max_iter": args.max_iter, "class_weight": None, "scaler": args.scaler,
        "clip": args.clip, "C_selection": "validation window macro-F1 (only if several values)"})
