# Value LHS pilot read (traces/value_lhs_pilot.md, rule and amendment 1 written before any run finished). Rig 2e: the
# emulator screens and decides nothing. Spent seeds 0-1 for the design; the re-fit's v8hrf-*/v8h arms join the
# training set only. AT4_r and P8_pre_post are deleted from every file as it is loaded, before anything reads it.
# No Sobol index, no Morris.
#   python3 traces/value_lhs_pilot.py            # gate + screen; writes out/value-lhs-pilot.json
#   python3 traces/value_lhs_pilot.py --confirm <tag>   # rig 3 read of the pick (spent 0-4): qualification + 2 (b)
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import score_v8h as V
import sobol_gp as SG

NEVER = ("AT4_r", "P8_pre_post")
BOX = np.array([[0, .50], [.15, .60], [0, .50], [.15, .80]])  # V8F_CA, V8F_AV, V8F_CP, GOAL_SCALE
KNOBS = ["V8F_CA", "V8F_AV", "V8F_CP", "GOAL_SCALE"]
UNION_VP = (.098, .271)
REPORT_ONLY = {"V8E5_effort_on_value_given_sc", "P2-SC"}
G_ROWS = ["G1R_map", "G1R_pap", "G1R_pav", "G2_share", "H1_bottom", "H1_top", "S1_harvesters"]
OUT = f"{HERE}/out/value-lhs-pilot.json"


def rows_spec():
    """label -> (source, path, band or None). Calibration rows (report-only dropped) plus the G rows (no band)."""
    spec = {}
    for r in V.SPEC.calibration:
        if r.label in REPORT_ONLY:
            continue
        spec[r.label] = (r.source, r.path, UNION_VP if r.label == "V8E_r_value_pre" else tuple(r.band))
    for k in G_ROWS:
        spec[k] = ("patterns", k, None)
    return spec


def _get(d, path):
    for p in path.split("."):
        d = d[p]
    return d


def load_pat(tag, s):
    f = f"{HERE}/out/patterns-v7k-ee-{tag}-seed{s}.json"
    if not os.path.exists(f):
        return None
    st = json.load(open(f))["stats"]
    for k in NEVER:
        st.pop(k, None)
    return st


def load_sc(tag, s):
    f = f"{HERE}/out/explore-selfconcept-{tag}-seed{s}.json"
    if not os.path.exists(f):
        return None
    d = json.load(open(f))
    for k in NEVER:
        d.pop(k, None)
    return d


def values(tag, seeds, spec):
    """label -> list of per-seed values (only seeds with the file)."""
    out = {k: [] for k in spec}
    for s in seeds:
        p, c = load_pat(tag, s), load_sc(tag, s)
        for k, (src, path, _) in spec.items():
            d = p if src == "patterns" else c
            if d is None:
                continue
            try:
                v = float(_get(d, path))
            except (KeyError, TypeError):
                continue
            if np.isfinite(v):
                out[k].append(v)
    return out


def design():
    pts = {}
    txt = open(f"{HERE}/traces/value_lhs_pilot.md").read()
    for m in re.finditer(r"^\| ((?:fit|held)\d\d) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|$", txt, re.M):
        pts[m.group(1)] = np.array([float(m.group(i)) for i in range(2, 6)])
    assert len(pts) == 50, len(pts)
    return pts


def refit_arms():
    """The re-fit's arms as (tag, knob vector)."""
    arms = [("v8h", np.array([.30, .35, .30, .30]))]
    for f in glob.glob(f"{HERE}/out/patterns-v7k-ee-v8hrf-*-seed0.json"):
        t = re.search(r"(v8hrf-ca([\d.]+)-av([\d.]+)-cp([\d.]+)-gs([\d.]+))-seed0", f)
        arms.append((t.group(1), np.array([float(t.group(i)) for i in range(2, 6)])))
    return arms


unit = lambda x: (np.asarray(x) - BOX[:, 0]) / (BOX[:, 1] - BOX[:, 0])


def build():
    spec = rows_spec()
    pts = design()
    fit = {p: values(f"vlhs-{p}", [0, 1], spec) for p in pts if p.startswith("fit")}
    held = {p: values(f"vlhs-{p}", [0, 1], spec) for p in pts if p.startswith("held")}
    extra = [(t, x, values(t, range(5), spec)) for t, x in refit_arms()]
    res = {}
    for k, (src, path, band) in spec.items():
        X, Y, K = [], [], []
        ss, df = 0.0, 0
        for p, v in fit.items():
            if len(v[k]) == 0:
                continue
            X.append(unit(pts[p])); Y.append(np.mean(v[k])); K.append(len(v[k]))
            if len(v[k]) >= 2:
                ss += np.var(v[k], ddof=1) * (len(v[k]) - 1); df += len(v[k]) - 1
        n_fit = len(X)
        for t, x, v in extra:
            if len(v[k]) == 0:
                continue
            X.append(unit(x)); Y.append(np.mean(v[k])); K.append(len(v[k]))
        Xv, Yv, Kv = [], [], []
        for p, v in held.items():
            if len(v[k]) == 0:
                continue
            Xv.append(unit(pts[p])); Yv.append(np.mean(v[k])); Kv.append(len(v[k]))
        if n_fit < 30 or len(Xv) < 10 or df == 0:
            res[k] = {"status": f"too few runs (fit {n_fit}, held {len(Xv)})", "band": band}
            continue
        n2 = ss / df
        X, Y, K, Xv, Yv, Kv = map(lambda a: np.array(a, float), (X, Y, K, Xv, Yv, Kv))
        em = SG.Emulator(X, Y, K, n2_fixed=n2, restarts=5)
        mu, var = em.predict(Xv)
        res_v = Yv - mu
        vy = float(np.var(Yv))
        r2 = 1 - float(np.mean(res_v ** 2)) / vy if vy > 0 else float("nan")
        z = res_v / np.sqrt(var + n2 / Kv)
        cov = float(np.mean(np.abs(z) <= 2))
        gated = bool(r2 >= .7 and .80 <= cov <= 1.0)
        res[k] = {"status": "gated" if gated else "FAILS gate", "r2": r2, "coverage": cov, "z_sd": float(np.std(z)),
                  "seed_sd": float(np.sqrt(n2)), "n_train": len(X), "range_train": [float(Y.min()), float(Y.max())],
                  "band": band, "ls": [float(v) for v in em.ls], "_em": em}
    return res


def margins(res, keys, U):
    """For each key: (d / required) per point; d = distance inside the band, required = seed SD + predictive SD."""
    out = {}
    for k in keys:
        r = res[k]
        mu, var = r["_em"].predict(U)
        n2 = r["seed_sd"] ** 2
        psd = np.sqrt(var + n2 / 5)
        lo, hi = r["band"]
        d = np.minimum(mu - lo, hi - mu)
        out[k] = (d / (r["seed_sd"] + psd), mu, psd)
    return out


def screen(res, n=200_000, seed=0):
    rng = np.random.default_rng([20261104, 136])
    U = rng.uniform(size=(int(n * 1.2), 4))
    xa = BOX[:, 0] + U * (BOX[:, 1] - BOX[:, 0])
    U = U[xa[:, 0] ** 2 + xa[:, 2] ** 2 <= .46 - 1e-9][:n]  # amendment 2: V8F shares (HS .50 + CS² .04 + c_P² + c_A² <= 1)
    n = len(U)
    gated = [k for k, r in res.items() if r.get("status") == "gated" and r["band"] is not None]
    failed = [k for k, r in res.items() if r.get("status") != "gated" and r["band"] is not None]
    m = margins(res, gated, U)
    ratio = np.vstack([m[k][0] for k in gated])  # rows x points; >= 1 means the row's margin holds
    worst = ratio.min(0)
    joint = worst >= 1
    out = {"gated": gated, "failed_gate": failed, "n_points": n, "n_joint": int(joint.sum())}
    pair = [k for k in ("V8E_r_value_pre", "V8E6_VS6_within_ar") if k in gated]
    out["pair_gated"] = len(pair) == 2
    if len(pair) == 2:
        pr = np.vstack([m[k][0] for k in pair]).min(0)
        out["n_pair"] = int((pr >= 1).sum())
        # in band at all (no margin): emulator means inside both bands
        inb = np.ones(n, bool)
        for k in pair:
            lo, hi = res[k]["band"]
            inb &= (m[k][1] >= lo) & (m[k][1] <= hi)
        out["n_pair_in_band_no_margin"] = int(inb.sum())
        i = int(np.argmax(pr))
        out["pair_best"] = {"x": (BOX[:, 0] + U[i] * (BOX[:, 1] - BOX[:, 0])).round(4).tolist(), "min_ratio": float(pr[i]),
                            **{k: {"mean": float(m[k][1][i]), "psd": float(m[k][2][i]), "ratio": float(m[k][0][i])}
                               for k in pair}}
        if out["n_pair"]:
            # which other gated rows block the pair region
            sel = pr >= 1
            out["blocking_in_pair_region"] = {k: float(np.mean(m[k][0][sel] < 1)) for k in gated if k not in pair}
    if joint.any():
        i = int(np.argmax(worst))
        x = BOX[:, 0] + U[i] * (BOX[:, 1] - BOX[:, 0])
        out["pick"] = {"x": x.round(4).tolist(), "min_ratio": float(worst[i]),
                       "rows": {k: {"mean": float(m[k][1][i]), "psd": float(m[k][2][i]), "ratio": float(m[k][0][i])}
                                for k in gated}}
    else:
        i = int(np.argmax(worst))
        out["best_nonjoint"] = {"x": (BOX[:, 0] + U[i] * (BOX[:, 1] - BOX[:, 0])).round(4).tolist(),
                                "min_ratio": float(worst[i]),
                                "binding": sorted(gated, key=lambda k: m[k][0][i])[:4]}
    return out


def predict_at(res, x):
    u = unit(np.asarray(x, float))[None, :]
    out = {}
    for k, r in res.items():
        if "_em" not in r:
            continue
        mu, var = r["_em"].predict(u)
        out[k] = {"mean": float(mu[0]), "psd5": float(np.sqrt(var[0] + r["seed_sd"] ** 2 / 5)), "gated": r["status"] == "gated"}
    return out


def main():
    res = build()
    print("## Gate (held-out R2 >= .7, coverage .80-1.0)")
    print("| row | band | R2 | coverage | z-SD | seed SD | train range | status |")
    print("|---|---|---|---|---|---|---|---|")
    for k, r in res.items():
        if "r2" not in r:
            print(f"| {k} | {r['band']} | - | - | - | - | - | {r['status']} |")
            continue
        b = "none" if r["band"] is None else f"({r['band'][0]:g}, {r['band'][1]:g})"
        print(f"| {k} | {b} | {r['r2']:.2f} | {r['coverage']:.2f} | {r['z_sd']:.2f} | {r['seed_sd']:.4f} | "
              f"{r['range_train'][0]:.3f} to {r['range_train'][1]:.3f} | {r['status']} |")
    sc = screen(res)
    print("\n## Screen")
    print(json.dumps(sc, indent=1))
    pick = sc.get("pick")
    pred = predict_at(res, pick["x"]) if pick else None
    keep = {k: {kk: vv for kk, vv in r.items() if kk != "_em"} for k, r in res.items()}
    json.dump({"gate": keep, "screen": sc, "pick_prediction": pred}, open(OUT, "w"), indent=1)
    print("wrote", OUT)


def confirm(tag):
    """Rig 3 read of the pick: the re-fit's qualification (score_v8h bands, margin, gated harm without AT4/P8) and
    rule 2 (b)'s confirmation (each gated row within 2 predictive SDs of the stored prediction)."""
    sys.argv = [sys.argv[0]]
    import importlib.util
    spec_ = importlib.util.spec_from_file_location("rf", f"{HERE}/traces/v8h_refit.py")
    rf = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(rf)
    q = rf.qualify(tag, f"pilot pick [{tag}]")
    P = json.load(open(OUT))
    pred = P["pick_prediction"]
    spec = rows_spec()
    v = values(tag, range(5), spec)
    print("\n## Rule 2 (b) confirmation (gated rows within 2 predictive SDs of the prediction)")
    miss = []
    for k, p in pred.items():
        if not p["gated"] or not v.get(k):
            continue
        m = float(np.mean(v[k]))
        z = (m - p["mean"]) / p["psd5"]
        ok = abs(z) <= 2
        miss += [] if ok else [k]
        print(f"  {k}: predicted {p['mean']:.3f} (psd {p['psd5']:.4f}), observed {m:.3f}, z {z:+.2f}{'' if ok else '  <- MISS'}")
    print(f"  confirmation misses: {miss or 'none'}; QUALIFIES (rig 3): {q}")
    P["confirm"] = {"tag": tag, "qualifies": bool(q), "misses": miss}
    json.dump(P, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    if "--confirm" in sys.argv:
        confirm(sys.argv[sys.argv.index("--confirm") + 1])
    else:
        main()
