"""
Belonging-identity rig-1 miss, triage levels 5 (parameter) and 6 (form): item belonging-identity-rig1.
Rules, grid, verdict strings and priors: out/ledger/prior-belonging-triage-1107.json, committed before any
run. Write-up: out/audit/belonging-triage-2026-11-07.md.

The miss: the block alone reads B1_test [sealed] (seeds 0-2; [sealed] over spent seeds 0-9) against the blind band [[sealed], [sealed]].

Uses the committed rig-1 harness's machinery unchanged (belonging_rig1.compile_block compiles world.py's own
weekly_belonging() source into a namespace holding the tunnel's constants; belonging_rig1.Shim gives the block the
tunnel's stores and the live world's boundary inputs; belonging_rig1.Tunnel runs the identity_source check). One SOURCE
live run per spent seed, exactly as rig 1 registered it (block frozen: RHO_APP = RHO_ID = RHO_TS = 0; consumers cut:
IDC = BEL_SKIP = PROT_K = 0), carries one lean tunnel per grid point. Every tunnel gets the same stream
default_rng([seed, 7311]) as rig 1's schedule tunnels (common random numbers).

Build-time constants (APP_SD, APP_MEAN, AFF_SD, AFF_MEAN) are applied per tunnel by rescaling the live world's own
draws into the tunnel's own app_trait and afford (read through the Shim, never written to the live world):
    app_trait' = APP_MEAN' + (APP_SD' / APP_SD) (app_trait - APP_MEAN)
    afford'    = sigmoid(AFF_MEAN' + (AFF_SD' / AFF_SD) (logit(afford) - AFF_MEAN))
and the tunnel's set-up identity is the block's bel_logit of those (identity feeds nothing B1_test reads in isolation).

Level-6 form probes (only if the rules call for them) are in-memory substitutions in the tunnel's compiled
weekly_belonging source (FORMS below), with an identity default; they decide nothing.

world.py, targets.yaml and mechanisms.yaml are never edited. Run from a scratch copy of the model directory so
patterns.main's temporary out/patterns-*-seed*.json never lands in the shared out/:
    nice -n 19 python3 <copy>/traces/belonging_rig1/triage/belonging_triage.py --run --seed S --out <abs json>
    python3 traces/belonging_rig1/triage/belonging_triage.py --report <json>... --report-out <json>
Reads no corpus and no real data; spent simulator seeds 0-9 only.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import itertools
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

HERE = Path(__file__).resolve().parent
RIG = HERE.parent
STUDY = RIG.parent.parent
sys.path.insert(0, str(STUDY))
sys.path.insert(0, str(RIG))

SPENT = set(range(10))
BAND = (0.05, 0.25)  # blind, harness scale
BASE = {"RHO_APP": 0.15, "BS_TEACH": 0.5, "BS_PEER": 0.3, "BS_REC": 0.3, "BS_STEREO": 0.5, "RHO_TS": 0.3,
        "TS_AE": 0.5, "APP_SD": 0.8, "APP_MEAN": 1.0, "AFF_SD": 1.0, "AFF_MEAN": 1.5}
MAIN = {"BS_REC": (0.05, 0.10, 0.15, 0.20, 0.30, 0.45), "BS_PEER": (0.0, 0.15, 0.30, 0.60),
        "BS_STEREO": (0.0, 0.25, 0.50, 1.0), "APP_SD": (0.6, 0.8, 1.2, 1.6)}
SIDE = {"RHO_APP": (0.05, 0.10, 0.30, 0.60), "BS_TEACH": (0.0, 0.25, 1.0), "RHO_TS": (0.0, 0.10, 0.60),
        "TS_AE": (0.0, 0.25, 1.0), "AFF_SD": (0.5, 1.5), "AFF_MEAN": (0.5, 2.5), "APP_MEAN": (0.0, 2.0)}
SIDE_INTERIOR = {"RHO_APP": (0.10, 0.30), "BS_TEACH": (0.25,), "RHO_TS": (0.10,), "TS_AE": (0.25,)}
BUILD = ("APP_SD", "APP_MEAN", "AFF_SD", "AFF_MEAN")
# Fed statistics other than B1_test: (name, combination, band). Orderings and sign thresholds (score.py).
FED = [("B1_map-B1_test", {"B1_map": 1, "B1_test": -1}, (_SB.lit("model/traces/belonging_rig1/triage/belonging_triage.py@62-1"), np.inf)),
       ("B2r_teacher", {"B2r_teacher": 1}, (0.0, np.inf)), ("B2r_peer", {"B2r_peer": 1}, (0.0, np.inf)),
       ("B2r_teacher-B2r_peer", {"B2r_teacher": 1, "B2r_peer": -1}, (0.0, np.inf)),
       ("B2_teacher", {"B2_teacher": 1}, (0.0, np.inf)), ("B2_peer", {"B2_peer": 1}, (0.0, np.inf)),
       ("B2_teacher-B2_peer", {"B2_teacher": 1, "B2_peer": -1}, (0.0, np.inf))]

# Level-6 probes: (old line, new line) substitutions in weekly_belonging's source, each with a FORM_* constant whose
# default makes the substituted source equal to world.py's. Empty until the rules call for level 6.
FORMS: dict = {}
WORLD_CONSTS: dict = {}  # world.py's block constants, filled in run()


def pid(p):
    return ",".join(f"{k}={p[k]:g}" for k in sorted(p)) if p else "base"


def grid_points():
    pts = []
    for vals in itertools.product(*MAIN.values()):
        p = dict(zip(MAIN, vals))
        pts.append({k: v for k, v in p.items() if v != BASE[k]})
    for k, vs in SIDE.items():
        for v in vs:
            pts.append({k: v})
    nulls = [{"RHO_APP": 0.0}] + [{"RHO_APP": 0.0, "APP_SD": v} for v in MAIN["APP_SD"] if v != BASE["APP_SD"]] + \
            [{"RHO_APP": 0.0, k: v} for k in ("AFF_SD", "AFF_MEAN", "APP_MEAN") for v in SIDE[k]]
    seen, out = set(), []
    for p in pts + nulls:
        if pid(p) not in seen:
            seen.add(pid(p))
            out.append(p)
    return out


def null_of(p):
    q = {k: v for k, v in p.items() if k in BUILD}
    q["RHO_APP"] = 0.0
    return pid(q)


def at_grid_end(p):
    for k, v in p.items():
        if k in MAIN and v in (MAIN[k][0], MAIN[k][-1]):
            return True
        if k in SIDE and v not in SIDE_INTERIOR.get(k, ()):
            return True
    return False


class Sink(list):
    def append(self, x):  # grid tunnels do not keep weekly_ae (A1 is report only, kept on the base tunnel)
        pass


def _compile(W, R, consts, forms=None):
    if not forms:
        return R.compile_block(W, consts)[0]
    src = R.WORLD_PY.read_text()
    tree = ast.parse(src)
    fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == R.FN][0]
    seg = ast.get_source_segment(src, fn)
    for old, new in forms:
        assert seg.count(old) == 1, f"form line not found once: {old}"
        seg = seg.replace(old, new)
    ns = dict(W.__dict__)
    ns.update(consts)
    exec(compile(seg, str(R.WORLD_PY), "exec"), ns)
    return ns[R.FN]


class Lean:
    def __init__(self, name, p, W, R, live, seed, keep_ae=False):
        self.name = name
        # the live world runs with the source constants; a tunnel's own constants are world.py's values (captured in
        # run() before the source constants are set) overridden by the point
        consts = {k: p.get(k, WORLD_CONSTS[k]) for k in R.BLOCK_CONSTS}
        forms = [FORMS[f][0] for f in p if f in FORMS]
        consts.update({k: v for k, v in p.items() if k.startswith("FORM_")})
        self.fn = _compile(W, R, consts, forms)
        self.own = R._snap(live)
        b = {k: p.get(k, BASE[k]) for k in BUILD}
        if b != {k: BASE[k] for k in BUILD}:
            self.own["app_trait"] = b["APP_MEAN"] + (b["APP_SD"] / BASE["APP_SD"]) * (live.app_trait - BASE["APP_MEAN"])
            lg = np.log(live.afford / (1 - live.afford))
            self.own["afford"] = 1 / (1 + np.exp(-(b["AFF_MEAN"] + (b["AFF_SD"] / BASE["AFF_SD"]) * (lg - BASE["AFF_MEAN"]))))
            self.own["ident"] = W.bel_logit(R.Shim(live, self.own))
        self.own["weekly_ae"] = list(live.weekly_ae) if keep_ae else Sink()
        self.rng = np.random.default_rng([int(seed), 7311])
        self.R = R

    def week(self, w, z):
        for s in self.R.RESET_INPUTS:
            self.own[s] = np.array(getattr(w, s), copy=True)
        self.own["rng"] = self.rng
        self.fn(self.R.Shim(w, self.own), np.array(z, copy=True))

    def stats(self, W, P, w, post):
        sh = self.R.Shim(w, self.own)
        bel = W.belonging(sh)[:, W.MATHS]
        g = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS)
        rel = (w.friends >= 0).sum(1) + self.own["help_given_year"][:, W.MATHS]
        out = {"B1_test": P.corr(bel, post), "B1_map": P.corr(bel, g[:, W.MAP]),
               "B2r_teacher": P.corr(self.own["tsup"], bel), "B2r_peer": P.corr(rel, bel),
               "B2_teacher": P.corr(self.own["tsup"], bel), "B2_peer": P.corr(self.own["help_recv_year"][:, W.MATHS], bel),
               "bel_mean": float(bel.mean())}
        wa = self.own["weekly_ae"]
        if not isinstance(wa, Sink) and len(wa) > 3:
            ae = np.array([a for a, _ in wa[1:-1]]).ravel()
            ts = np.array([t for _, t in wa[1:-1]]).ravel()
            ts_next = np.array([t for _, t in wa[2:]]).ravel()
            X = np.column_stack([np.ones(len(ts)), ts])
            res = lambda v: v - X @ np.linalg.lstsq(X, v, rcond=None)[0]
            out["A1_partial"] = P.corr(res(ae), res(ts_next - ts))
        return out


def run(seed, out, points=None):
    if seed not in SPENT:
        raise SystemExit(f"seed {seed} is not a spent seed (0-9)")
    os.environ["TAG"] = f"beltriage-s{seed}-{os.getpid()}"
    import world as W
    import patterns as P
    import belonging_rig1 as R
    for k, v in BASE.items():
        assert W.__dict__[k] == v, f"world.py {k} = {W.__dict__[k]}, BASE says {v}"
    WORLD_CONSTS.update({k: W.__dict__[k] for k in R.BLOCK_CONSTS})
    pts = points if points is not None else grid_points()
    res = {"seed": seed, "n": W.N_LEARNERS, "world_sha1": hashlib.sha1(R.WORLD_PY.read_bytes()).hexdigest(),
           "source_constants": R.SOURCE, "points": {}, "outside_write_cells": 0}
    orig_week, build0, v5d0 = W.weekly_belonging, W.build, P.v5d_end
    src_consts = {**{k: W.__dict__[k] for k in R.BLOCK_CONSTS}, **{k: v for k, v in R.SOURCE.items() if k in R.BLOCK_CONSTS}}
    reg = {}

    def build(s=0):
        w = build0(s)
        ident = R.Tunnel("identity_source", src_consts, "match", W, w, seed)
        lean = [Lean(pid(p), p, W, R, w, seed, keep_ae=(p == {})) for p in pts]
        reg[id(w)] = {"world": w, "ident": ident, "lean": lean, "after": R._snap(w)}
        return w

    def weekly(w, z):
        e = reg.get(id(w))
        if e is None or e["world"] is not w:
            return orig_week(w, z)
        now = R._snap(w)
        for s in R.STORES:  # outside writes since the block's last call: replayed into every tunnel, counted
            diff = now[s] != e["after"][s]
            if diff.any():
                res["outside_write_cells"] += int(diff.sum())
                for t in e["lean"]:
                    t.own[s][diff] = now[s][diff]
        e["ident"].pre(w, z)
        for t in e["lean"]:
            t.week(w, z)
        out_ = orig_week(w, z)
        e["ident"].post(w)
        e["after"] = R._snap(w)
        return out_

    def v5d(w, post, lg):
        r = v5d0(w, post, lg)
        e = reg.get(id(w))
        if e is not None:
            res["integrated_B1_test"] = r.get("B1_test")
            res["post_sha1"] = hashlib.sha1(np.asarray(post, float).tobytes()).hexdigest()
            for t in e["lean"]:
                res["points"][t.name] = t.stats(W, P, w, post)
            res["identity_source"] = e["ident"].summary()
        return r

    W.weekly_belonging, W.build, P.v5d_end = weekly, build, v5d
    for k, v in R.SOURCE.items():
        W.__dict__[k] = type(W.__dict__[k])(v)
    t0 = time.time()
    sys.argv = ["patterns.py", "--seed", str(seed)]
    P.main()
    res["seconds"] = round(time.time() - t0)
    f = STUDY / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    if f.exists():
        f.unlink()
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps(res, default=float))
    return res


# ------------------------------------------------------------------------------------------------- reading

def identity(rs):
    """Base tunnel and null reproduce rig 1 (seeds 0-3 exactly) and the audit's seeds 4-9 (to .001)."""
    rec = {}
    for s in range(4):
        f = RIG / "out" / f"source-seed{s}.json"
        if f.exists():
            t = json.loads(f.read_text())["tunnels_B1"]
            rec[s] = (t["alone"], t["null"])
    audit = {4: .353, 5: .298, 6: .308, 7: .260, 8: .279, 9: .275}
    rows, ok = [], True
    for r in rs:
        s = r["seed"]
        a, nl = r["points"]["base"]["B1_test"], r["points"]["RHO_APP=0"]["B1_test"]
        idt = r["identity_source"]["identical"] and r["outside_write_cells"] == 0
        if s in rec:
            good = abs(a - rec[s][0]) < 1e-12 and abs(nl - rec[s][1]) < 1e-12
            ref = rec[s]
        else:
            good = abs(round(a, 3) - audit[s]) < 1e-9
            ref = (audit[s], None)
        ok &= good and idt
        rows.append({"seed": s, "alone": a, "null": nl, "recorded": ref, "match": good, "identity_source": idt})
    return ok, rows


def report(paths):
    rs = sorted((json.loads(Path(p).read_text()) for p in paths), key=lambda r: r["seed"])
    seeds = [r["seed"] for r in rs]
    ok, idrows = identity(rs)
    out = {"seeds": seeds, "band": BAND, "identity_ok": ok, "identity": idrows,
           "world_sha1": sorted({r["world_sha1"] for r in rs}),
           "integrated_B1_test_source": [r["integrated_B1_test"] for r in rs]}
    if not ok:
        out["verdict"] = "UNDECIDED: identity check failed; no grid value read"
        return out
    names = list(rs[0]["points"])
    keys = list(rs[0]["points"]["base"])
    agg = {}
    for nm in names:
        a = {}
        for k in keys:
            v = np.array([r["points"][nm].get(k, np.nan) for r in rs], float)
            a[k] = {"mean": float(np.nanmean(v)), "sd": float(np.nanstd(v, ddof=1)), "by_seed": v.tolist()}
        for fn, comb, _ in FED:
            if len(comb) > 1:
                v = np.array([sum(c * r["points"][nm][k] for k, c in comb.items()) for r in rs])
                a[fn] = {"mean": float(v.mean()), "sd": float(v.std(ddof=1))}
        agg[nm] = a
    inside = lambda x, b: b[0] <= x <= b[1]
    base_fed = {fn: inside(agg["base"][fn]["mean"], b) for fn, _, b in FED}
    pts = {pid(p): p for p in grid_points()}
    table = []
    for nm, p in pts.items():
        if p.get("RHO_APP") == 0.0:
            continue
        a = agg[nm]
        m, sd = a["B1_test"]["mean"], a["B1_test"]["sd"]
        nul = agg[null_of(p)]["B1_test"]["mean"]
        left = [fn for fn, _, b in FED if base_fed[fn] and not inside(a[fn]["mean"], b)]
        q = inside(m, BAND) and not inside(nul, BAND) and not left
        margin = min(m - BAND[0], BAND[1] - m) / sd if sd > 0 else 0.0
        end = at_grid_end(p)
        clean = q and margin >= 1.0 and not end
        nzero = sum(1 for k, v in p.items() if v == 0.0)
        change = sum((99.0 if v == 0 else abs(np.log(v / BASE[k]))) for k, v in p.items())
        table.append({"point": nm, "changed": len(p), "change": change, "B1_test": m, "sd": sd, "margin_sd": margin,
                      "null": nul, "fed_left": left, "grid_end": end, "qualifies": q, "clean": clean,
                      "seeds_outside": int(sum(not inside(x, BAND) for x in a["B1_test"]["by_seed"])),
                      "fed": {fn: a[fn]["mean"] for fn, _, _ in FED}})
    clean = sorted([t for t in table if t["clean"]], key=lambda t: (t["changed"], t["change"], abs(t["B1_test"] - _SB.lit("model/traces/belonging_rig1/triage/belonging_triage.py@317-1"))))
    qual = [t for t in table if t["qualifies"]]
    out.update({"base": {k: agg["base"][k] for k in agg["base"]}, "base_fed_inside": base_fed,
                "null_base": agg["RHO_APP=0"]["B1_test"], "n_points": len(table), "n_qualify": len(qual),
                "n_clean": len(clean), "table": table, "aggregate": agg})
    if clean:
        out["selected"] = clean[0]
        out["verdict"] = f"PARAMETER FIX: {clean[0]['point']} (screen only)"
    else:
        out["verdict"] = "FORM MISS" if not qual else "FORM MISS (edge or grid-end fits only)"
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--out")
    ap.add_argument("--report", nargs="+")
    ap.add_argument("--report-out")
    ap.add_argument("--points", help="JSON list of points (default: the registered grid)")
    a = ap.parse_args(argv)
    if a.run:
        run(a.seed, a.out, json.loads(a.points) if a.points else None)
    if a.report:
        r = report(a.report)
        if a.report_out:
            Path(a.report_out).write_text(json.dumps(r, indent=1, default=float))
        print(json.dumps({k: r[k] for k in r if k not in ("table", "aggregate")}, indent=1, default=float)[:6000])


if __name__ == "__main__":
    main()
