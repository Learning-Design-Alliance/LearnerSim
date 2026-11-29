"""Fresh-eyes audit of levels 1-4 for flight 1's two stage-A real-test misses, C2 (IAFM_delta_positive) and
P8_pre_post_dis (PROCESS 28; the record is traces/audit_C2_P8.md). Reads no corpus and nothing unpublished; spent
seeds only (0); one core; tunes nothing, and nothing it prints is a verdict.

  python3 traces/audit_C2_P8.py --planted [--seeds N]   # level 3: iafm.py on planted rates .03-.08 (synthetic logs)
  OVERRIDE="<arm>" python3 traces/audit_C2_P8.py --world <tag> --seed 0
        # a light run of the main world (school days and the summer decay, as patterns.main changes w) with W.attempt
        # instrumented: for every logged short-item answer it records the component's theta/L before and after the
        # attempt, so the change between a learner's consecutive opportunities splits into the attempt's own gain and
        # everything between (lessons, forgetting, intrinsic growth, composites, transfer, help given). It then fits
        # the harness (iafm.stats_from_log) on the same log, reads P8's instruments as patterns.main does, and the
        # latent year-2 change. Output: traces/audit_C2_P8/<tag>-seed<s>.json
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
OUT = HERE / "traces" / "audit_C2_P8"


def planted(nseeds: int = 3):
    import iafm
    res = {}
    for d in (0.03, 0.05, 0.08):
        vals = [iafm.stats_from_log(iafm.synthetic_logs(2000 + s, delta=d), sensitivity=False)["IAFM_delta"]
                for s in range(nseeds)]
        res[f"delta_{d}"] = {"recovered": vals, "mean": float(np.mean(vals))}
        print(d, res[f"delta_{d}"], flush=True)
    OUT.mkdir(exist_ok=True)
    (OUT / "planted.json").write_text(json.dumps(res, indent=1) + "\n")


def world(tag: str, seed: int):
    import iafm
    import patterns as P
    import world as W
    t0 = time.time()
    rec = []  # per logged call: (frac_before, frac_after) for short items (nan elsewhere), in log order
    inner = W.attempt

    def wrapped(w, idx, d, k_short, e_comp, *a, **k):
        if not k.get("log", True):
            return inner(w, idx, d, k_short, e_comp, *a, **k)
        ks = np.asarray(k_short)
        short = ks >= 0
        kc = np.maximum(ks, 0)
        L = w.limit()
        fb = np.where(short, w.theta[idx, kc] / L[idx, kc], np.nan)
        y = inner(w, idx, d, k_short, e_comp, *a, **k)
        L = w.limit()
        fa = np.where(short, w.theta[idx, kc] / L[idx, kc], np.nan)
        rec.append((fb, fa))
        return y

    W.attempt = wrapped
    w = W.build(seed)
    mcomp = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    out = {"tag": tag, "seed": seed}
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(day))
            pre = W.test_score(w, W.MATHS)
            out["P8_rel_pre"] = P.parallel_rel(w, seed, 0)
            th_pre = w.theta[:, mcomp].copy()
        W.school_day(w)
    post = W.test_score(w, W.MATHS)
    out["P8_rel_post"] = P.parallel_rel(w, seed, 1)
    out["P8_pre_post"] = P.corr(pre, post)
    out["P8_pre_post_dis"] = out["P8_pre_post"] / np.sqrt(out["P8_rel_pre"] * out["P8_rel_post"])
    th_post = w.theta[:, mcomp]
    # latent year 2: level on the components each test covers (pre: 0-4 taught by day 180; post: 0-7), and the change
    # on the components 0-4 both cover
    a0, a1 = th_pre[:, :5].mean(1), th_post.mean(1)
    g = th_post[:, :5].mean(1) - th_pre[:, :5].mean(1)
    out["latent_r_pre_post_theta"] = P.corr(a0, a1)
    out["latent_r_pre_post_theta_same_comps"] = P.corr(a0, th_post[:, :5].mean(1))
    out["latent_r_pre_gain_same_comps"] = P.corr(a0, g)
    out["latent_gain_sd_over_pre_sd_same_comps"] = float(g.std(ddof=1) / a0.std(ddof=1))
    out["latent_gain_mean_over_pre_sd_same_comps"] = float(g.mean() / a0.std(ddof=1))
    lg = W.logs(w)
    fb = np.concatenate([r[0] for r in rec])
    fa = np.concatenate([r[1] for r in rec])
    assert len(fb) == len(lg["comp"]), (len(fb), len(lg["comp"]))
    out["log_rows"] = int(len(fb))
    # the harness's own keys on this log
    st = iafm.stats_from_log(lg, sensitivity=True)
    out.update({k: v for k, v in st.items() if k in ("IAFM_theta", "IAFM_delta", "IAFM_delta_cap20", "IAFM_theta_cap20",
                                                       "IAFM_sd_theta_i", "IAFM_sd_delta_i")})
    # response format: 60% of practice items are multiple choice (world.MC_SHARE) with a .25 guess floor, which
    # compresses an observed-logit slope; the source's steps are tutor steps. Same fit on each format's rows alone, T
    # still counting every opportunity (rows of the other format are dropped after T is assigned).
    mc_row = np.asarray(w.item_mc)[np.asarray(lg["item"]).astype(np.int64)]
    out["mc_share_rows"] = float(mc_row[lg["comp"] >= 0].mean())
    for fmt, keep in (("cr", ~mc_row), ("mc", mc_row)):
        ds = []
        for dmn in (0, 1, 2, 3):
            # iafm.prepare has no row filter: rebuild its rows and T, then select by format
            m = (np.asarray(lg["domain"]) == dmn) & (np.asarray(lg["comp"]) >= 0)
            rows = np.flatnonzero(m)
            key = lg["learner"][rows].astype(np.int64) * 64 + lg["comp"][rows].astype(np.int64)
            order = np.argsort(key, kind="stable")
            ks = key[order]
            first = np.r_[True, ks[1:] != ks[:-1]]
            ts = np.arange(len(ks)) - np.maximum.accumulate(np.where(first, np.arange(len(ks)), 0))
            Tr = np.empty_like(ts)
            Tr[order] = ts
            sel = (Tr < iafm.MAX_OPP) & keep[rows]
            rr = rows[sel]
            yy = (lg["correct"][rr].astype(bool) & (lg["help"][rr] == 0)).astype(float)
            ds.append(iafm.fit_iafm(lg["learner"][rr].astype(np.int64), lg["comp"][rr].astype(np.int64),
                                    Tr[sel].astype(float), yy)["delta"])
        out[f"IAFM_delta_{fmt}_only"] = float(np.mean(ds))
        out[f"IAFM_delta_{fmt}_only_by_domain"] = ds
    # decomposition on the harness's rows (taught domains, short items, T < 9), per opportunity step T -> T+1
    dec = {}
    for dmn in (0, 1, 2, 3):
        m = (lg["domain"] == dmn) & (lg["comp"] >= 0)
        rows = np.flatnonzero(m)
        key = lg["learner"][rows].astype(np.int64) * 64 + lg["comp"][rows].astype(np.int64)
        order = np.argsort(key, kind="stable")
        r, ks = rows[order], key[order]
        same = ks[1:] == ks[:-1]
        first = np.r_[True, ~same]
        T = np.arange(len(ks)) - np.maximum.accumulate(np.where(first, np.arange(len(ks)), 0))
        nxt = same & (T[:-1] < iafm.MAX_OPP - 1)  # consecutive opportunities inside the harness's window
        i0, i1 = r[:-1][nxt], r[1:][nxt]
        own = fa[i0] - fb[i0]
        between = fb[i1] - fa[i0]
        days = (lg["day"][i1] - lg["day"][i0]).astype(float)
        y = (lg["correct"].astype(bool) & (lg["help"] == 0)).astype(float)
        sel = r[T < iafm.MAX_OPP]
        x = fb[sel]
        # observation link: logistic slope of harness success on theta/L, pooled (a rough d logit / d frac)
        from scipy.optimize import minimize
        X = np.column_stack([np.ones(len(x)), x])
        nll = lambda b: float(np.logaddexp(0, X @ b).sum() - (y[sel] * (X @ b)).sum())
        b = minimize(nll, np.zeros(2), method="BFGS").x
        dec[dmn] = {"own_gain_frac": float(own.mean()), "between_frac": float(between.mean()),
                    "net_frac_per_opp": float((own + between).mean()),
                    "days_between_mean": float(days.mean()), "share_same_day": float((days == 0).mean()),
                    "frac_at_T0": float(fb[r[T == 0]].mean()), "frac_at_T8": float(fb[r[T == 8]].mean()),
                    "logit_slope_per_frac": float(b[1]),
                    "implied_delta_net": float(b[1] * (own + between).mean()),
                    "implied_delta_own_only": float(b[1] * own.mean())}
    out["decomposition"] = dec
    out["seconds"] = round(time.time() - t0)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{tag}-seed{seed}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--planted" in a:
        planted(int(a[a.index("--seeds") + 1]) if "--seeds" in a else 3)
    elif "--world" in a:
        world(a[a.index("--world") + 1], int(a[a.index("--seed") + 1]) if "--seed" in a else 0)
    else:
        print(__doc__)
