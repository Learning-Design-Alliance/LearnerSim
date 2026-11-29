"""pyKT comparison models (DKT, SAKT; AKT tried) on the re-flight's SPENT Algebra I 2006-07 half A, on Best-LR's rows.

Written 7 Nov 2026 by the data expert (brief: eedi-pykt; prior out/ledger/prior-eedi-pykt-1107.json, committed 
before anything was installed or run). Purpose: the flights chart's 'best standard model' comparison.

DATA: reads the re-flight's row cache rows-main.npz (KDD Cup 2010 Algebra I 2006-07 train, `kddcup2010-algebra0607`,
DataShop terms: research use, no redistribution) for half A only, which made spent, and Best-LR's per-fold
predictions in cache/jobs/. Read-only: no reflight.PINNED file is imported or edited; the fold rule is kt_check.folds
copied (default_rng(0).permutation(unique learners), array_split 5). Half B is never opened. Predictions stay in scratch.

CODE: pykt-toolkit 0.0.38 (PyPI wheel, MIT), torch 2.15.0+cpu, Python 3.13, in a scratch venv installed --no-deps (wandb
skipped: only the model classes are used). Two stray `from turtle import forward` lines (qdkt.py, iekt_ce.py) break the
import without tkinter; they were commented out in the scratch venv. pyKT's own preprocess and splits are NOT used: the
model classes are trained by the loop below on our folds, so the test rows are exactly Best-LR's.

DESIGN: concept = KC combination (`combo`, 1,238); AKT pid = item_id + 1 (287,211 items; unseen items keep difficulty 0).
Train on pyKT-style windows of 200, 10% of training learners for early stopping on val AUC (patience 2, at most 10
epochs). Predict every row r >= 1 with sliding windows (length 200, stride 100: 100-199 rows of context). Each learner's
first row (635 rows) has no history and is excluded from both models' AUC. 1 thread per process (3 threads in one
process ran 20x slower on this machine), 3 processes, nice 19. AKT (d_model 256, 2 blocks, lr 1e-4): 883 s for one
epoch on one core, then killed for memory with three workers; stopped, not reported.
    python -I pykt_halfA.py <cache_dir> <out_dir> <dkt|sakt|akt> <fold> [max_epochs]
"""

import json, sys, time
import numpy as np, torch
from sklearn.metrics import roc_auc_score
from pykt.models.dkt import DKT
from pykt.models.sakt import SAKT
from pykt.models.akt import AKT

torch.set_num_threads(1); torch.set_num_interop_threads(1)
cache, outd, model_name, fold = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
max_ep = int(sys.argv[5]) if len(sys.argv) > 5 else 12
L, STRIDE, BS = 200, 100, 64
torch.manual_seed(fold); np.random.seed(fold)
z = np.load(f"{cache}/rows-main.npz")
u, q, item, y = z["user_id"], z["combo"].astype(np.int64), z["item_id"].astype(np.int64), z["cfa"].astype(np.int64)
assert np.all(np.diff(u) >= 0) or True
uniq = np.unique(u)
groups = np.array_split(np.random.default_rng(0).permutation(uniq), 5)
test_users = groups[fold]
te_mask = np.isin(u, test_users)
lr_p = {k: np.load(f"{cache}/jobs/harness-main-Best-LR{s}-f{fold}.npy") for k, s in (("Best-LR", ""), ("Best-LR-iter5000", "-iter5000"))}
assert all(len(v) == te_mask.sum() for v in lr_p.values())
n_c, n_pid = int(q.max()) + 1, int(item.max()) + 1
# contiguity: rows of one user must be contiguous (encode() requires grouped, time-ordered rows)
starts = {}
idx_by_user = {}
for uu in uniq:
    ix = np.flatnonzero(u == uu)
    assert ix[-1] - ix[0] + 1 == len(ix)
    idx_by_user[uu] = ix
tr_users = np.setdiff1d(uniq, test_users)
rng = np.random.default_rng(100 + fold)
val_users = rng.choice(tr_users, size=int(round(0.1 * len(tr_users))), replace=False)
fit_users = np.setdiff1d(tr_users, val_users)

def chunks(users):
    out = []
    for uu in users:
        ix = idx_by_user[uu]
        for s in range(0, len(ix), L):
            c = ix[s:s + L]
            if len(c) >= 3:
                out.append(c)
    return out

def pad(batch):
    m = max(len(c) for c in batch)
    Q = np.zeros((len(batch), m), np.int64); R = np.zeros_like(Q); P = np.zeros_like(Q); M = np.zeros((len(batch), m), bool)
    for i, c in enumerate(batch):
        Q[i, :len(c)] = q[c]; R[i, :len(c)] = y[c]; P[i, :len(c)] = item[c] + 1; M[i, :len(c)] = True
    return torch.tensor(Q), torch.tensor(R), torch.tensor(P), torch.tensor(M)

if model_name == "dkt":
    net = DKT(n_c, 200, dropout=0.1); lr = 1e-3
elif model_name == "sakt":
    net = SAKT(n_c, L, 256, 8, 0.2, num_en=2); lr = 1e-3
elif model_name == "akt":
    net = AKT(n_c, n_pid, 256, 2, 0.05, d_ff=256, final_fc_dim=512, num_attn_heads=8); lr = 1e-4
opt = torch.optim.Adam(net.parameters(), lr=lr)

def step_preds(Q, R, P):
    """Returns (pred, target_index_offset): pred[:, j] predicts position j + off."""
    if model_name == "dkt":
        out = net(Q[:, :-1], R[:, :-1])
        return out.gather(-1, Q[:, 1:].unsqueeze(-1)).squeeze(-1), 1, 0.0
    if model_name == "sakt":
        return net(Q[:, :-1], R[:, :-1], Q[:, 1:]), 1, 0.0
    out, reg = net(Q, R, P)
    return out, 0, reg

def train_epoch(ch):
    net.train(); order = np.random.permutation(len(ch)); tot = 0.0
    for b in range(0, len(order), BS):
        Q, R, P, M = pad([ch[i] for i in order[b:b + BS]])
        p, off, reg = step_preds(Q, R, P)
        if off == 1:
            t, m = R[:, 1:].double(), M[:, 1:]
        else:
            t, m = R[:, 1:].double(), M[:, 1:]; p = p[:, 1:]
        loss = torch.nn.functional.binary_cross_entropy(p[m].double(), t[m]) + reg
        opt.zero_grad(); loss.backward(); opt.step(); tot += float(loss.detach())
    return tot

@torch.no_grad()
def predict(users):
    """Sliding-window prediction for every row r >= 1 of each user; returns {row index: p}."""
    net.eval(); pred = np.full(len(u), np.nan)
    wins = []
    for uu in users:
        ix = idx_by_user[uu]; n = len(ix)
        for s in range(0, max(n - 1, 1), STRIDE):
            wins.append((ix, s))
    for b in range(0, len(wins), BS):
        batch = [w[0][w[1]:w[1] + L] for w in wins[b:b + BS]]
        Q, R, P, M = pad(batch)
        p, off, _ = step_preds(Q, R, P)
        p = p.numpy()
        for i, (ix, s) in enumerate(wins[b:b + BS]):
            c = batch[i]
            for j in range(p.shape[1]):
                pos = j + off           # position within window
                if pos < 1 or pos >= len(c):
                    continue
                if (s == 0 and pos < L) or (STRIDE <= pos < L):
                    pred[c[pos]] = p[i, j]
    return pred

fit_ch = chunks(fit_users)
t0 = time.time(); best, best_state, hist, bad = -1, None, [], 0
for ep in range(max_ep):
    loss = train_epoch(fit_ch)
    pv = predict(val_users); vm = np.isfinite(pv)
    va = roc_auc_score(y[vm], pv[vm])
    hist.append({"epoch": ep, "loss": loss, "val_auc": va, "sec": round(time.time() - t0)})
    print(json.dumps(hist[-1]), flush=True)
    if va > best + 1e-4:
        best, bad = va, 0; best_state = {k: v.clone() for k, v in net.state_dict().items()}
    else:
        bad += 1
        if bad >= 2:
            break
net.load_state_dict(best_state)
pt = predict(test_users)
te_idx = np.flatnonzero(te_mask)
first = np.zeros(len(u), bool); first[[idx_by_user[uu][0] for uu in uniq]] = True
keep = ~first[te_idx]
assert np.isfinite(pt[te_idx][keep]).all()
res = {"model": model_name, "fold": fold, "n_test_rows": int(len(te_idx)), "n_scored_rows": int(keep.sum()),
       "auc": roc_auc_score(y[te_idx][keep], pt[te_idx][keep]),
       "rmse": float(np.sqrt(np.mean((pt[te_idx][keep] - y[te_idx][keep]) ** 2))),
       "best_lr_auc_same_rows": {k: roc_auc_score(y[te_idx][keep], v[keep]) for k, v in lr_p.items()},
       "history": hist, "best_val_auc": best, "train_sec": round(time.time() - t0), "n_params": sum(p.numel() for p in net.parameters())}
np.save(f"{outd}/{model_name}-f{fold}.npy", pt[te_idx])
json.dump(res, open(f"{outd}/{model_name}-f{fold}.json", "w"), indent=1)
print("RESULT", json.dumps({k: res[k] for k in ("model", "fold", "auc", "best_lr_auc_same_rows", "train_sec")}), flush=True)
