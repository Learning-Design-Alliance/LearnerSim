"""Part L scorer: the recovery test of the E3 that flies in flight 2 (preflight2.run_e3: accept-+ sparse-item
pooling item_pool=("eb", 1), + gap term gap_term="step+dose@all"). Rules, priors and the verdict rule:
out/audit/flown-e3-recovery-registration-2026-11-10.md (Part L) and out/ledger/prior-flown-e3-recovery.json, both committed before any run.
Reads no corpus: the simulator's worlds only (estimator_recovery.py --cache), per-claim rows from
estimator_recovery.py --partj in EST_SCRATCH.

    python3 estimator_recovery_flown.py [--jobs DIR]   # -> out/estimator/recovery-flown-2026-11-10.json, prints a summary

--jobs: the directory holding the job json (partj/ for base, partl/ for the others); default out/estimator.

Arms (job tags of estimator_recovery.py --partj): base (both options off, Part J's code path), flown (both on),
pool (item pool only) and gap (gap term only). The verdict reads base and flown on seeds 0, 1, 39, 40 pooled per
OBS_2PL setting; pool and gap run on seeds 0-1 and are reported only (attribution).
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np

import estimator_recovery as R

HERE = Path(__file__).resolve().parent
SCR = Path(os.environ.get("EST_SCRATCH", "/tmp/estimator-recovery"))
OUTF = HERE / "out" / "estimator" / "recovery-flown-2026-11-10.json"
TAGS = {"base": "", "flown": "-pooleb1-gapstepdose-all", "pool": "-pooleb1", "gap": "-gapstepdose-all"}
SEEDS = {"base": (0, 1, 39, 40), "flown": (0, 1, 39, 40), "pool": (0, 1), "gap": (0, 1)}
WORLDS = ("W0", "W1off", "W2")
HI_BINS = (5, 6)   # 16-31, 32+
B = 200
JOBS = R.OUT


def job(arm, seed, obs):
    d = JOBS / ("partl" if TAGS[arm] else "partj")
    return json.loads((d / f"job{TAGS[arm]}-seed{seed}-obs{obs}.json").read_text())


def pool(arm, seeds, obs, wn):
    Z = [np.load(SCR / f"rows-partj{TAGS[arm]}-seed{s}-obs{obs}.npz") for s in seeds]
    keys = [k for k in Z[0].files if k.startswith(wn + "_")]
    D = {k[len(wn) + 1:]: np.concatenate([z[k] for z in Z]) for k in keys}
    D["seedkey"] = np.concatenate([np.full(len(z[f"{wn}_k"]), s) for z, s in zip(Z, seeds)]) * 10 ** 6 + D["l"]
    return D


def strata(D):
    b = R.bin_of(D["n"])
    out = {"all": np.ones(len(b), bool)}
    for j in range(len(R.BINS)):
        out[f"bin {R.BIN_NAMES[j]}"] = b == j
    mcs = D["mc_share"]
    out.update({"MC none": mcs == 0, "MC some": (mcs > 0) & (mcs < 1), "MC all": mcs == 1})
    rs = D["rep_share"]
    okr = ~np.isnan(rs)
    if okr.any():
        t1, t2 = np.percentile(rs[okr], [100 / 3, 200 / 3])
        out["exposure low tercile"], out["exposure high tercile"] = okr & (rs <= t1), okr & (rs > t2)
    t1, t2 = np.percentile(D["tau"], [100 / 3, 200 / 3])
    out.update({"effort low tercile": D["tau"] <= t1, "effort mid tercile": (D["tau"] > t1) & (D["tau"] <= t2),
                "effort high tercile": D["tau"] > t2, "any assisted": D["any_help"].astype(bool),
                "no assisted": ~D["any_help"].astype(bool) & (D["n"] > 0)})
    return out


def fm(D, arm, sel):
    y = D["crit30"]
    ok = sel & ~np.isnan(y)
    p, yv = D[f"{arm}_P"][ok], y[ok]
    hi = p >= 0.95
    return {"n": int(ok.sum()), "n_hi": int(hi.sum()),
            "false_mastery": float((yv[hi] == 0).mean()) if hi.any() else None,
            "too_few": bool(ok.sum() < 200 or hi.sum() < 30), "ece": R.ece(p, yv),
            "oracle_ece": R.ece(D["oracle30"][ok], yv), "brier": float(((p - yv) ** 2).mean()) if len(yv) else None}


def boot(D, sel, fn_num, fn_den, seed):
    """Learner-bootstrap 95% interval of sum(num)/sum(den) over sel (resampling seedkey groups)."""
    g = D["seedkey"][sel]
    u, inv = np.unique(g, return_inverse=True)
    num = np.bincount(inv, fn_num, len(u))
    den = np.bincount(inv, fn_den, len(u))
    rng = np.random.default_rng([seed, 9600])
    w = rng.multinomial(len(u), np.full(len(u), 1 / len(u)), size=B)
    v = (w @ num) / np.maximum(w @ den, 1e-12)
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


def cells(D, cut, Db=None):
    """Per bin (1+ answers): coverage, bias, slope, ECE, A.4 pass and failures; at 16-31 and 32+ a learner-bootstrap
    CI of cov80 and bias, and (with Db, the base arm on the same claims) of the paired flown - base differences."""
    b = R.bin_of(D["n"])
    ac = R.arm_cells(D, b, "E3", cut)
    out = {}
    for j in range(1, len(R.BINS)):
        c = ac[j]
        if c.get("n", 0) < 2:
            out[R.BIN_NAMES[j]] = {"n": c.get("n", 0)}
            continue
        r = {k: c[k] for k in ("n", "cov50", "cov80", "cov95", "bias", "slope", "ece")}
        r["coverage_ok"] = all(R.COVER[lv][0] <= c[f"cov{lv}"] <= R.COVER[lv][1] for lv in (50, 80, 95))
        r["coverage_below"] = [lv for lv in (50, 80, 95) if c[f"cov{lv}"] < R.COVER[lv][0]]
        r["coverage_above"] = [lv for lv in (50, 80, 95) if c[f"cov{lv}"] > R.COVER[lv][1]]
        r["A4_pass"], r["A4_fails"] = c["pass"], c["fails"]
        if j in HI_BINS:
            sel = b == j
            s = D["s_star"]
            cov = ((D["E3_lo80"] <= s) & (s <= D["E3_hi80"])).astype(float)
            err = D["E3_mean"] - s
            one = np.ones(len(s))
            r["cov80_ci"] = boot(D, sel, cov[sel], one[sel], j)
            r["bias_ci"] = boot(D, sel, err[sel], one[sel], j)
            if Db is not None:
                sb = Db["s_star"]
                covb = ((Db["E3_lo80"] <= sb) & (sb <= Db["E3_hi80"])).astype(float)
                errb = Db["E3_mean"] - sb
                r["d_cov80"] = float(cov[sel].mean() - covb[sel].mean())
                r["d_cov80_ci"] = boot(D, sel, (cov - covb)[sel], one[sel], j)
                r["d_absbias"] = float(abs(err[sel].mean()) - abs(errb[sel].mean()))
                r["d_bias"] = float(err[sel].mean() - errb[sel].mean())
                r["d_bias_ci"] = boot(D, sel, (err - errb)[sel], one[sel], j)
        out[R.BIN_NAMES[j]] = r
    out["_verdict_A4"] = R.verdict([ac[j] for j in range(len(R.BINS))])
    return out


def validity(arm, seeds, obs):
    """Part L.3 (a): every job ran, every gap-term pass converged, sites clipped <= 10% of answers in every world,
    finite claims."""
    bad = []
    for s in seeds:
        try:
            j = job(arm, s, obs)
        except FileNotFoundError:
            bad.append(f"seed {s} obs {obs}: job missing")
            continue
        gf = j["model"].get("gap_fit")
        if TAGS[arm] and "gap" in TAGS[arm]:
            if gf is None:
                bad.append(f"seed {s} obs {obs}: no gap fit recorded")
            elif not all(p_["converged"] for p_ in gf["passes"]):
                bad.append(f"seed {s} obs {obs}: gap pass not converged")
        for wn in WORLDS:
            dg = j[wn]["diag"]
            if dg["sites_clipped"]["E3"] > 0.10 * dg["answers"]:
                bad.append(f"seed {s} obs {obs} {wn}: clipped {dg['sites_clipped']['E3']} of {dg['answers']}")
    return bad


def main():
    global JOBS
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=Path, default=R.OUT)
    JOBS = ap.parse_args().jobs
    cuts = json.loads((R.OUT / "cutoff.json").read_text())
    res = {"rules": "out/audit/flown-e3-recovery-registration-2026-11-10.md (Part L); prior out/ledger/prior-flown-e3-recovery.json",
           "seeds": {k: list(v) for k, v in SEEDS.items()}, "tags": TAGS, "arms": {}, "validity": {}}
    present = {arm: all((SCR / f"rows-partj{TAGS[arm]}-seed{s}-obs{o}.npz").exists() for s in SEEDS[arm] for o in (0, 1))
               for arm in TAGS}
    res["present"] = present
    for arm in TAGS:
        res["validity"][arm] = [] if not present[arm] else sum((validity(arm, SEEDS[arm], o) for o in (0, 1)), [])
    for arm in ("base", "flown", "pool", "gap"):
        if not present[arm]:
            continue
        A = {}
        for obs in (0, 1):
            cut = cuts[str(obs)]["c"]
            for wn in WORLDS:
                D = pool(arm, SEEDS[arm], obs, wn)
                if not np.all(np.isfinite(D["E3_mean"])) or not np.all(np.isfinite(D["E3_P"])):
                    res["validity"][arm].append(f"obs {obs} {wn}: non-finite E3 claims")
                Db = None
                if arm != "base" and present["base"] and wn != "W0":   # W0's truth is each arm's own model
                    Db = pool("base", SEEDS[arm], obs, wn)
                    assert all(np.array_equal(D[k], Db[k]) for k in ("l", "k", "day", "s_star")), "claims differ"
                r = {"bins": cells(D, cut, Db)}
                if wn != "W0":
                    st = {name: fm(D, "E3", sel) for name, sel in strata(D).items()}
                    badst = {n: [s["false_mastery"], s["n_hi"]] for n, s in st.items()
                             if not s["too_few"] and s["false_mastery"] is not None and s["false_mastery"] > 0.07}
                    r["false_mastery_all"] = st["all"]
                    r["false_mastery_fail_strata"] = badst
                    r["A62_ok"] = not badst
                    r["A61_ece_minus_oracle"] = st["all"]["ece"] - st["all"]["oracle_ece"]
                    if Db is not None:
                        r["base_false_mastery_all"] = fm(Db, "E3", np.ones(len(Db["n"]), bool))["false_mastery"]
                A[f"{wn} / OBS {obs}"] = r
                del D, Db
        for obs in (0, 1):
            j0 = [job(arm, s, obs)["model"] for s in SEEDS[arm]]
            A[f"model / OBS {obs}"] = {"beta": [m["beta"] for m in j0],
                                       "gap_theta": [m.get("gap_fit", {}).get("theta") if m.get("gap_fit") else None
                                                     for m in j0],
                                       "item_pool": [{k: v for k, v in (m.get("item_pool") or {}).items() if k != "trace"}
                                                     for m in j0]}
        res["arms"][arm] = A
    res["verdict"], res["verdict_reasons"] = verdict(res)
    OUTF.write_text(json.dumps(res, indent=1, default=float))
    print(res["verdict"])
    for r_ in res["verdict_reasons"]:
        print(" -", r_)


def verdict(res):
    """Part L.3, in order: NOT READ (validity) > BIASED > RECOVERS > STILL OVER-CONFIDENT > NOT READ (under-confident
    only)."""
    why = []
    if not (res["present"]["base"] and res["present"]["flown"]):
        return "NOT READ (recovery harness cannot run the flown config)", ["base or flown rows missing"]
    bad = list(res["validity"]["flown"])
    F, Bs = res["arms"]["flown"], res["arms"]["base"]
    for obs in (0, 1):
        v0 = F[f"W0 / OBS {obs}"]["bins"]["_verdict_A4"]
        if v0 != "RECOVERED":
            bad.append(f"W0 OBS {obs}: flown E3 {v0} (A.2: UNCALIBRATED)")
    if bad:
        return "NOT READ (recovery harness cannot run the flown config)", bad
    biased = []
    for obs in (0, 1):
        for wn in ("W1off", "W2"):
            for name, c in F[f"{wn} / OBS {obs}"]["bins"].items():
                if name.startswith("_") or "bias" not in c:
                    continue
                cb = Bs[f"{wn} / OBS {obs}"]["bins"][name]
                j = R.BIN_NAMES.index(name)
                dab = abs(c["bias"]) - abs(cb["bias"])
                if j in HI_BINS and abs(c["bias"]) > 0.10 and dab > 0.05:
                    biased.append(f"{wn} OBS {obs} {name}: bias {c['bias']:+.3f} (base {cb['bias']:+.3f}), (a)")
                if j >= 3 and dab > 0.10:
                    biased.append(f"{wn} OBS {obs} {name}: |bias| {abs(c['bias']):.3f} vs base {abs(cb['bias']):.3f}, (b)")
    if biased:
        return "FLOWN E3 BIASED (registration must change)", biased
    below, above, fmfail = [], [], []
    for obs in (0, 1):
        for wn in ("W1off", "W2"):
            r = F[f"{wn} / OBS {obs}"]
            for name, c in r["bins"].items():
                if name.startswith("_") or "coverage_ok" not in c:
                    continue
                below += [f"{wn} OBS {obs} {name}: cov{lv} {c[f'cov{lv}']:.3f}" for lv in c["coverage_below"]]
                above += [f"{wn} OBS {obs} {name}: cov{lv} {c[f'cov{lv}']:.3f}" for lv in c["coverage_above"]]
            fmfail += [f"{wn} OBS {obs} {n}: FM {v[0]:.3f} (n_hi {v[1]})" for n, v in r["false_mastery_fail_strata"].items()]
    if not below and not above and not fmfail:
        return "FLOWN E3 RECOVERS (flag can lift)", ["coverage in band in every bin, false mastery <= .07 in every stratum"]
    if below or fmfail:
        return "FLOWN E3 STILL OVER-CONFIDENT (flag holds)", below + fmfail + [f"(above band) {a}" for a in above]
    return "NOT READ (recovery harness cannot run the flown config)", ["under-confident only: no registered string fits"] + above


if __name__ == "__main__":
    main()
