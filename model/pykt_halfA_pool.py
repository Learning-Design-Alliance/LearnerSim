"""Pool pykt_halfA.py fold predictions onto Best-LR's rows (spent Algebra I 2006-07 half A cache, read-only; DataShop terms)
and compare AUC on the same rows, with a 200-draw learner bootstrap of the difference. Prints aggregates only.
    python -I pykt_halfA_pool.py <cache_dir> <pred_dir> > out/pykt-halfA-1107.json
"""
import json, sys, glob
import numpy as np
from sklearn.metrics import roc_auc_score
cache, outd = sys.argv[1], sys.argv[2]
z = np.load(f"{cache}/rows-main.npz"); u, y = z["user_id"], z["cfa"].astype(int)
uniq = np.unique(u); groups = np.array_split(np.random.default_rng(0).permutation(uniq), 5)
first = np.r_[True, u[1:] != u[:-1]]
res = {}
for m in ("dkt", "sakt", "akt"):
    if len(glob.glob(f"{outd}/{m}-f*.npy")) < 5: continue
    P = {k: np.full(len(u), np.nan) for k in (m, "Best-LR", "Best-LR-iter5000")}
    folds = []
    for f, tu in enumerate(groups):
        te = np.isin(u, tu)
        P[m][te] = np.load(f"{outd}/{m}-f{f}.npy")
        P["Best-LR"][te] = np.load(f"{cache}/jobs/harness-main-Best-LR-f{f}.npy")
        P["Best-LR-iter5000"][te] = np.load(f"{cache}/jobs/harness-main-Best-LR-iter5000-f{f}.npy")
        folds.append(json.load(open(f"{outd}/{m}-f{f}.json")))
    k = ~first
    a = {n: roc_auc_score(y[k], p[k]) for n, p in P.items()}
    d = [fo["auc"] - fo["best_lr_auc_same_rows"]["Best-LR"] for fo in folds]
    # bootstrap over learners for the pooled difference
    rng = np.random.default_rng(1); diffs = []
    idx_u = {uu: np.flatnonzero((u == uu) & k) for uu in uniq}
    for _ in range(200):
        s = np.concatenate([idx_u[uu] for uu in rng.choice(uniq, len(uniq))])
        diffs.append(roc_auc_score(y[s], P[m][s]) - roc_auc_score(y[s], P["Best-LR"][s]))
    res[m] = {"pooled_auc": a[m], "best_lr_pooled_same_rows": a["Best-LR"], "best_lr_iter5000_pooled_same_rows": a["Best-LR-iter5000"],
              "diff_vs_best_lr": a[m] - a["Best-LR"], "diff_ci95_learner_bootstrap_200": [float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))],
              "fold_diff_vs_best_lr": d, "epochs_run": [len(fo["history"]) for fo in folds], "best_val_epoch_hit_cap": [fo["history"][-1]["val_auc"] == fo["best_val_auc"] for fo in folds],
              "train_sec": [fo["train_sec"] for fo in folds], "n_params": folds[0]["n_params"], "scored_rows": int(k.sum()), "excluded_first_rows": int(first.sum())}
print(json.dumps(res, indent=1))
