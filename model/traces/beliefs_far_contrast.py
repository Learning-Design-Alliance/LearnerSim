# Beliefs audit trace (exploration, spent seeds only, N 500 via OVERRIDE): why the far contrast on tests is
# insensitive to A. Year-1 end. Full 4x4 coefficient matrices of self-concept (latent z(beta), and the V8F
# achievement shadow f_bach) on tests, on year practice accuracy, and on the update's own input (mean weekly zs).
import os, sys, json
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WM = str(layout.MODEL)
sys.path.insert(0, WM); os.chdir(WM)
import numpy as np
import world as W
import explore_selfconcept as E
seed = int(os.environ["SEED"])
T = E.T
ZS = []
_orig = W.weekly_beliefs
def wrapped(w):
    have = w.week_n > 0
    acc = np.where(have, w.week_correct / np.maximum(w.week_n, 1), np.nan)
    z = np.full_like(acc, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for c in np.unique(w.cls):
                m = w.cls == c; a = acc[m]
                z[m] = (a - np.nanmean(a, 0)) / (np.nanstd(a, 0) + 1e-6)
            zc = (acc - np.nanmean(acc, 0)) / (np.nanstd(acc, 0) + 1e-6)
    lam = W.V8E2_LAM if W.V8E2 else W.SC_LAMBDA
    ZS.append((lam * z + (1 - lam) * zc)[:, T])
    return _orig(w)
W.weekly_beliefs = wrapped
if os.environ.get("FREEZE") == "1":  # cut every route from beta to behaviour: attribution reads day-0 beta
    _attr = W.attribute
    def attr_frozen(w, idx, d, y, conf, p):
        return _attr(w, idx, d, y, 1 / (1 + np.exp(-w.beta0[idx, d])), p)
    W.attribute = attr_frozen
w = W.build(seed)
w.beta0 = w.beta.copy()
for day in range(W.SUMMER_AT):
    W.school_day(w)
tests, sc, cls = E.wave(w)
acc = E.GRADES[0]["acc"]
zs = np.nanmean(np.stack(ZS), 0)
zs = np.where(np.isnan(zs), 0, zs)
zs = E.z(zs)
fb = w.f_bach[:, T] if hasattr(w, "f_bach") else None
res = (w.beta - w.f_bach)[:, T] if fb is not None else None
names = ["maths", "science", "verbal", "history"]
def mat(Y, X):
    return [[round(float(c), 3) for c in E.ols(E.z(Y)[:, j], X)] for j in range(4)]
out = {"override": os.environ.get("OVERRIDE", ""), "seed": seed}
for xl, X in (("tests", tests), ("acc", acc), ("zs", zs)):
    out[f"R_{xl}"] = [[round(float(v), 3) for v in r] for r in np.corrcoef(X.T)]
    out[f"beta_on_{xl}"] = mat(sc, X)
    if fb is not None:
        out[f"fbach_on_{xl}"] = mat(fb, X)
    # variance share of the far contrast in the input, and how well tests carry it
    diff = np.column_stack([X[:, j] - X[:, [k for k in range(4) if k not in (j, T.index(W.FAMILY[T[j]]))]].mean(1) for j in range(4)])
    out[f"var_diff_over_var_own_{xl}"] = round(float(np.mean(diff.var(0) / X.var(0))), 3)
    if xl != "tests":
        dt = np.column_stack([tests[:, j] - tests[:, [k for k in range(4) if k not in (j, T.index(W.FAMILY[T[j]]))]].mean(1) for j in range(4)])
        out[f"r_diff_{xl}_with_test_diff"] = round(float(np.mean([np.corrcoef(diff[:, j], dt[:, j])[0, 1] for j in range(4)])), 3)
        out[f"r_own_{xl}_with_test"] = round(float(np.mean([np.corrcoef(X[:, j], tests[:, j])[0, 1] for j in range(4)])), 3)
if fb is not None:
    out["var_share_fbach_in_beta"] = round(float(np.mean(fb.var(0) / sc.var(0))), 3)
    out["r_fbach_resid"] = round(float(np.mean([np.corrcoef(fb[:, j], res[:, j])[0, 1] for j in range(4)])), 3)
if fb is not None:
    sr = w.sc_resid[:, T]
    abf = w.attr_counts[:, T, 0, 0].astype(float)  # failures attributed to ability
    nf = w.attr_counts[:, T, 0, :].sum(-1).astype(float)
    for lab, Y in (("res", res), ("sc_resid", sr), ("ab_fail", abf), ("ab_share", abf / np.maximum(nf, 1))):
        for xl, X in (("tests", tests), ("zs", zs)):
            out[f"{lab}_on_{xl}"] = mat(Y, X)
    out["var_res_parts"] = {"sigma_s_resid": round(float(((W.V8E2_S * W.V8E2_SIGMA * sr).var(0)).mean()), 3),
                            "res": round(float(res.var(0).mean()), 3), "fbach": round(float(fb.var(0).mean()), 3),
                            "beta": round(float(sc.var(0).mean()), 3)}
    out["r_res_sc_resid"] = round(float(np.mean([np.corrcoef(res[:, j], sr[:, j])[0, 1] for j in range(4)])), 3)
print(json.dumps(out), flush=True)
