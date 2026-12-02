"""
baseline_random_forest.py
=========================
Per-window Random Forest baseline, scored with the SAME LOSO folds, balancing and event evaluator as the TCN
(see baseline_common.py).

  python baseline_random_forest.py --data_dir 4s_windows_v4 --patient chb08 \
      --summary "CHB DATASET/chb08/chb08-summary.txt" --folds_json results/exp_019_loso_chb08/folds.json

Fixed, deliberately modest hyper-parameters (no tuning): 300 trees, max_depth 8, min_samples_leaf 5,
max_features sqrt, class_weight None, no feature scaling. (Training sets are only ~700 rows, so deep forests would
simply memorise.) Feature importance saved to feature_importance_rf.csv:
  impurity_importance  -- mean decrease in impurity; BIASED toward high-variance / many-valued features and
                          computed on the training set, treat as descriptive only;
  perm_importance_val_macroF1 -- permutation importance on the VALIDATION partition (macro-F1 drop); never test data.
"""
import argparse

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score

import baseline_common as BC


def fit_one(Xb, yb, sb, Xva, yva, Xte, seed, args):
    if args.soft_targets:
        Xfit, yfit, wfit = BC.expand_soft(Xb, sb)
    else:
        Xfit, yfit, wfit = Xb, yb, None
    m = RandomForestClassifier(n_estimators=args.n_estimators, max_depth=args.max_depth,
                               min_samples_leaf=args.min_samples_leaf, max_features=args.max_features,
                               class_weight=None, n_jobs=args.n_jobs, random_state=seed)
    m.fit(Xfit, yfit, sample_weight=wfit)
    Pv, Pt = BC.full_proba(m, Xva), BC.full_proba(m, Xte)
    f1 = f1_score(yva, Pv.argmax(1), average="macro", zero_division=0)
    extras = {"impurity_importance": m.feature_importances_}
    if args.perm_importance:
        pi = permutation_importance(m, Xva, yva, scoring="f1_macro", n_repeats=args.perm_repeats,
                                    random_state=seed, n_jobs=args.n_jobs)
        extras["perm_importance_val_macroF1"] = pi.importances_mean
    info = {"val_macro_f1": round(float(f1), 4), "n_fit_rows": len(Xfit), "n_trees": m.n_estimators,
            "train_macro_f1": round(float(f1_score(yb, m.predict(Xb), average="macro", zero_division=0)), 4)}
    return Pv, Pt, info, extras, {"model": m}


if __name__ == "__main__":
    ap = BC.add_common_args(argparse.ArgumentParser(description=__doc__,
                                                    formatter_class=argparse.RawDescriptionHelpFormatter))
    ap.add_argument("--n_estimators", type=int, default=300)
    ap.add_argument("--max_depth", type=int, default=8)
    ap.add_argument("--min_samples_leaf", type=int, default=5)
    ap.add_argument("--max_features", default="sqrt")
    ap.add_argument("--n_jobs", type=int, default=-1)
    ap.add_argument("--no_perm_importance", dest="perm_importance", action="store_false")
    ap.add_argument("--perm_repeats", type=int, default=5)
    args = ap.parse_args()
    BC.run_baseline(args, "rf", fit_one, {
        "model": "RandomForestClassifier", "n_estimators": args.n_estimators, "max_depth": args.max_depth,
        "min_samples_leaf": args.min_samples_leaf, "max_features": args.max_features, "class_weight": None,
        "scaling": "none", "permutation_importance_on": "validation" if args.perm_importance else "off"})
