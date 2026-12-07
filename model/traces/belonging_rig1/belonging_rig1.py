"""
Rig 1, the wind tunnel (PLAYBOOK 5d, 5e), for one mechanism: belonging-identity (mechanisms.yaml; flight 2
"retention-weeks" lists "validate belonging-identity alone (rig 1): build an isolation harness"). Written 6 Nov 2026
(claude/unspecified, the flight-2 blocker owner for belonging-identity). Rules, verdict strings and priors: README.md
beside this file, committed before any run. Spent simulator seeds only. Reads no corpus and nothing unpublished.

The mechanism's code (code_anchors.yaml, mechanisms.yaml `current_form`) is world.py's `belonging()` (belonging =
the class's affordance x sigmoid(appraisal)), its logit `bel_logit()`, and `weekly_belonging()` (the weekly appraisal
update, identity, teacher support and agentic engagement). The phase ledger (out/ledger/subsystems-phase.json) gives it
three units in three blocks, all with `targets_judgeable_alone: []`:
  B33  belonging-identity @ P2 domain set-up   (build(): w.ident = bel_logit(w))
  B46  belonging-identity @ P4 attempt: learning (attempt(): belonging()/bel_logit() read for protest and skipping)
  B56  belonging-identity @ P6 weekly           (weekly_belonging(), called from weekly_beliefs())
belonging() is stateless: every evaluation, in whatever phase, is a function of the stores weekly_belonging() writes
(app_state) and of build-time constants (afford, cls, app_trait). So one tunnel holding weekly_belonging()'s stores
holds all three units, and its identity check covers every belonging() evaluation on the live world, tallied by the
calling function (phase).

The tunnel never copies a formula: it compiles weekly_belonging()'s own source from world.py into a namespace with
the tunnel's constants and runs it on a Shim world whose STORES are the tunnel's own copies; every other attribute is
read from the live world (boundary inputs: z, w.friends, w.help_given/help_recv, w.goal_trait/goal_state, w.warmth,
w.cls, w.afford, w.app_trait, w.stereo, the random stream).

Two kinds of live run (patterns.py's own main, one spent seed, probes only read and copy; the live stream is never
advanced by a tunnel):

  base    world.py's constants. Tunnels: identity (world.py's constants; must reproduce every store at every weekly
          call and every belonging() evaluation), perturbed (RHO_APP x 1.01; must NOT reproduce, or the check is blind).
  source  the boundary-input world for the isolation test: the block frozen in the live run (RHO_APP = RHO_ID = RHO_TS
          = 0: belonging, identity and teacher support stay at their set-up values) and belonging's achievement-facing
          consumers cut (IDC = BEL_SKIP = PROT_K = 0), so the live run's knowledge, standing (z), friends, help and
          goals carry no trace of belonging having moved. Tunnels riding it, each on its own stores and stream:
          alone (world.py's constants: the block alone), null (RHO_APP = 0: the appraisal never moves), standing-only
          rival (BS_TEACH = BS_PEER = BS_STEREO = 0; report only), planted-up (BS_REC x 2) and planted-zero (BS_REC =
          BS_STEREO = 0) for the detection floor, and identity-under-source (the source's constants; must reproduce the
          frozen live block, a second byte-identity check).

The statistic is the target's own: B1_test = r(latent maths belonging, end-of-run maths test) as patterns.v5d_end
computes it, with the tunnel's belonging in place of the live one and the live run's own post test.

    python3 traces/belonging_rig1/belonging_rig1.py --check
    python3 traces/belonging_rig1/belonging_rig1.py --run base|source --seed S [--n N] --out <json>
    python3 traces/belonging_rig1/belonging_rig1.py --floor <source json>
    python3 traces/belonging_rig1/belonging_rig1.py --report <json>...
"""
from __future__ import annotations

import argparse
import ast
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
STUDY = HERE.parent.parent  # model
WORLD_PY = STUDY / "world.py"
sys.path.insert(0, str(STUDY))

FN = "weekly_belonging"
STORES = ["app_state", "ident", "tsup", "ae", "help_recv_year", "help_given_year"]  # arrays the block keeps
LIST_STORES = ["weekly_ae"]  # appended by the block, read by patterns.v5d_end (A1)
RESET_INPUTS = ["help_recv", "help_given"]  # written by attempt() all week, read and zeroed by the block
BLOCK_CONSTS = ["RHO_APP", "BS_TEACH", "BS_PEER", "BS_REC", "BS_STEREO", "RHO_ID", "ID_REC", "RHO_TS", "TS_AE",
                "RELATIONAL"]
SOURCE = {"RHO_APP": 0.0, "RHO_ID": 0.0, "RHO_TS": 0.0, "IDC": 0.0, "BEL_SKIP": 0.0, "PROT_K": 0.0}
BAND = (_SB.lit("model/traces/belonging_rig1/belonging_rig1.py@70-1"), _SB.lit("model/traces/belonging_rig1/belonging_rig1.py@70-2"))  # B1_test (targets.yaml): dir clause acceptance, size clause fit-band
PHASE_OF_CALLER = {"build": "P2 domain set-up", "attempt": "P4 attempt: learning", "school_day": "P4 attempt: learning",
                   "weekly_belonging": "P6 weekly", "weekly_beliefs": "P6 weekly"}


def tunnels_for(kind, W):
    """(name, constants, compare) per tunnel; constants are complete for BLOCK_CONSTS, from world.py's values."""
    base = {k: W.__dict__[k] for k in BLOCK_CONSTS}
    if kind == "base":
        return [("identity", dict(base), "match"),
                ("perturbed", {**base, "RHO_APP": base["RHO_APP"] * 1.01}, "differ")]
    src = {**base, **{k: v for k, v in SOURCE.items() if k in base}}
    return [("identity_source", src, "match"),
            ("perturbed_source", {**src, "RHO_ID": 0.01}, "differ"),  # RHO_APP is 0 here; RHO_ID moves a store
            ("alone", dict(base), None),
            ("null", {**base, "RHO_APP": 0.0}, None),
            ("standing_only", {**base, "BS_TEACH": 0.0, "BS_PEER": 0.0, "BS_STEREO": 0.0}, None),
            ("planted_up", {**base, "BS_REC": 2 * base["BS_REC"]}, None),
            ("planted_zero", {**base, "BS_REC": 0.0, "BS_STEREO": 0.0}, None)]


def compile_block(W, consts):
    """weekly_belonging()'s own source from world.py, compiled into a copy of world's namespace with consts."""
    src = WORLD_PY.read_text()
    tree = ast.parse(src)
    fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == FN]
    if len(fn) != 1:
        raise SystemExit(f"{FN}: expected one top-level def in world.py, found {len(fn)}")
    ns = dict(W.__dict__)
    ns.update(consts)
    exec(compile(ast.Module(body=fn, type_ignores=[]), str(WORLD_PY), "exec"), ns)
    live_src = ast.get_source_segment(src, fn[0])
    return ns[FN], live_src


class Shim:
    """A world whose STORES (and this call's reset inputs and stream) are the tunnel's; the rest is the live world."""

    def __init__(self, live, own):
        object.__setattr__(self, "_live", live)
        object.__setattr__(self, "_own", own)

    def __getattr__(self, k):
        own = object.__getattribute__(self, "_own")
        if k in own:
            return own[k]
        return getattr(object.__getattribute__(self, "_live"), k)

    def __setattr__(self, k, v):
        own = object.__getattribute__(self, "_own")
        if k not in own:
            raise AttributeError(f"the block wrote {k}, which is not a declared store")
        own[k] = v


def _copy_rng(g):
    c = np.random.Generator(type(g.bit_generator)())
    c.bit_generator.state = g.bit_generator.state
    return c


def _snap(w):
    return {s: np.array(getattr(w, s), copy=True) for s in STORES}


class Tunnel:
    def __init__(self, name, consts, compare, W, live, seed):
        self.name, self.consts, self.compare = name, consts, compare
        self.fn, _ = compile_block(W, consts)
        self.own = _snap(live)
        self.own["weekly_ae"] = list(live.weekly_ae)
        self.after = _snap(live)  # the live stores as the block last left them
        # every schedule tunnel gets the same stream (common random numbers, so paired differences are the constants')
        self.rng = None if compare else np.random.default_rng([int(seed), 7311])
        self.stats = {"calls": 0, "store_mismatch_calls": 0, "max_rel_diff": 0.0, "outside_write_cells": 0,
                      "first_mismatch": None}

    def pre(self, w, z):
        now = _snap(w)
        for s in STORES:  # writes to a store by anything other than the block since its last call: replayed, counted
            diff = now[s] != self.after[s]
            if diff.any():
                self.stats["outside_write_cells"] += int(diff.sum())
                self.own[s][diff] = now[s][diff]
        for s in RESET_INPUTS:
            self.own[s] = np.array(getattr(w, s), copy=True)
        self.own["rng"] = _copy_rng(w.rng) if self.compare else self.rng
        self.fn(Shim(w, self.own), np.array(z, copy=True))
        self.stats["calls"] += 1

    def post(self, w):
        if self.compare:
            bad, worst = [], 0.0
            for s in STORES:
                a, b = self.own[s], np.asarray(getattr(w, s))
                if a.shape != b.shape or not np.array_equal(a, b):
                    bad.append(s)
                    if a.shape == b.shape:
                        worst = max(worst, float(np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-12))))
            la, lb = self.own["weekly_ae"][-1], w.weekly_ae[-1]
            if not all(np.array_equal(x, y) for x, y in zip(la, lb)) or len(self.own["weekly_ae"]) != len(w.weekly_ae):
                bad.append("weekly_ae")
            if bad:
                self.stats["store_mismatch_calls"] += 1
                self.stats["max_rel_diff"] = max(self.stats["max_rel_diff"], worst)
                if self.stats["first_mismatch"] is None:
                    self.stats["first_mismatch"] = {"call": self.stats["calls"], "day": int(w.day), "stores": bad}
        self.after = _snap(w)

    def summary(self):
        s = dict(self.stats)
        if self.compare == "match":
            s["identical"] = s["store_mismatch_calls"] == 0
        elif self.compare == "differ":
            s["detected"] = s["store_mismatch_calls"] > 0
        return s


REG = {}  # id(live world) -> {"world": w, "tunnels": [...], "bel": {phase: [calls, mismatches]}}


def install(W, P, kind, seed, res):
    orig_week, orig_bel, build0, v5d0 = W.weekly_belonging, W.belonging, W.build, P.v5d_end
    specs = tunnels_for(kind, W)  # read world.py's constants now, before a source run sets its own

    def build(s=0):
        w = build0(s)
        ts = [Tunnel(nm, c, cmp, W, w, seed) for nm, c, cmp in specs]
        entry = {"world": w, "tunnels": ts, "bel": {}}
        REG[id(w)] = entry
        ident_t = ts[0]  # P2 set-up: the stored identity is the block's bel_logit of the set-up stores
        res["p2_setup_identity"] = bool(np.array_equal(w.ident, W.bel_logit(Shim(w, dict(ident_t.own)))))
        return w

    def weekly(w, z):
        e = REG.get(id(w))
        if e is None or e["world"] is not w:
            return orig_week(w, z)
        for t in e["tunnels"]:
            t.pre(w, z)
        out = orig_week(w, z)
        for t in e["tunnels"]:
            t.post(w)
        return out

    def bel(w):
        out = orig_bel(w)
        e = REG.get(id(w))
        if e is not None and e["world"] is w:
            f = sys._getframe(1)
            if f.f_code.co_name == "bel_logit":
                f = f.f_back
            ph = PHASE_OF_CALLER.get(f.f_code.co_name, f"other:{f.f_code.co_name}")
            ref = orig_bel(Shim(w, {"app_state": e["tunnels"][0].own["app_state"]}))
            c = e["bel"].setdefault(ph, [0, 0])
            c[0] += 1
            c[1] += int(not np.array_equal(out, ref))
        return out

    def v5d(w, post, lg):
        r = v5d0(w, post, lg)
        e = REG.get(id(w))
        if e is not None:
            res["integrated"] = {"B1_test": r.get("B1_test")}
            res["tunnels_B1"] = {}
            for t in e["tunnels"]:
                b = orig_bel(Shim(w, {"app_state": t.own["app_state"]}))[:, W.MATHS]
                res["tunnels_B1"][t.name] = float(np.corrcoef(b, post)[0, 1])
            res["_bel_post"] = {t.name: orig_bel(Shim(w, {"app_state": t.own["app_state"]}))[:, W.MATHS].tolist()
                                for t in e["tunnels"]}
            res["_post"], res["_cls"] = np.asarray(post).tolist(), w.cls.tolist()
        return r

    W.weekly_belonging, W.belonging, W.build, P.v5d_end = weekly, bel, build, v5d
    return lambda: setattr_many(W, P, orig_week, orig_bel, build0, v5d0)


def setattr_many(W, P, a, b, c, d):
    W.weekly_belonging, W.belonging, W.build, P.v5d_end = a, b, c, d


def run(kind, seed, n=None, out=None):
    env = [p for p in os.environ.get("OVERRIDE", "").split(",") if p]
    clash = [p for p in env if p.split("=")[0] in set(BLOCK_CONSTS) | set(SOURCE)]
    if clash:
        raise SystemExit(f"OVERRIDE sets the harness's own constants: {clash}")
    if n:
        os.environ["OVERRIDE"] = ",".join(env + [f"N_LEARNERS={n}"])
    os.environ["TAG"] = f"belrig-{kind}-s{seed}-{os.getpid()}"
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)  # a fresh clone has no out/ (pool run 1 lost 7 runs to it)
    import world as W
    import patterns as P
    res = {"kind": kind, "seed": seed, "n": W.N_LEARNERS, "source_constants": SOURCE if kind == "source" else {}}
    undo = install(W, P, kind, seed, res)
    if kind == "source":
        res["base_constants"] = {k: W.__dict__[k] for k in SOURCE}
        for k, v in SOURCE.items():
            W.__dict__[k] = type(W.__dict__[k])(v)
    t0 = time.time()
    sys.argv = ["patterns.py", "--seed", str(seed)]
    P.main()
    res["seconds"] = round(time.time() - t0)
    f = STUDY / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    if f.exists():
        full = json.loads(f.read_text())
        if out:
            Path(out).with_suffix(".patterns.json").write_text(f.read_text())
        res["integrated_stats"] = {k: full["stats"].get(k) for k in ("B1_test", "B1_map", "B2r_teacher", "B2r_peer")}
        f.unlink()
    for e in REG.values():
        res["tunnels"] = {t.name: t.summary() for t in e["tunnels"]}
        res["belonging_reads"] = {ph: {"calls": c, "mismatches": m} for ph, (c, m) in e["bel"].items()}
    undo()
    if out:
        Path(out).write_text(json.dumps(res, default=float))
    return res


# ------------------------------------------------------------------------------------------------- reading

def boot_diff(r, a, b, reps=500, seed=11):
    """Paired difference r(a) - r(b) on one world, and its SE by resampling classes (the unit the world assigns)."""
    post, cls = np.asarray(r["_post"]), np.asarray(r["_cls"])
    A, B = np.asarray(r["_bel_post"][a]), np.asarray(r["_bel_post"][b])
    groups = [np.flatnonzero(cls == c) for c in np.unique(cls)]
    rng = np.random.default_rng(seed)
    d0 = np.corrcoef(A, post)[0, 1] - np.corrcoef(B, post)[0, 1]
    ds = []
    for _ in range(reps):
        idx = np.concatenate([groups[j] for j in rng.integers(0, len(groups), len(groups))])
        ds.append(np.corrcoef(A[idx], post[idx])[0, 1] - np.corrcoef(B[idx], post[idx])[0, 1])
    return float(d0), float(np.std(ds, ddof=1))


def floor(path):
    """Detection floor (README, rule F): planted_up > alone > planted_zero, each paired step > 2.8 SE."""
    r = json.loads(Path(path).read_text())
    up = boot_diff(r, "planted_up", "alone")
    dn = boot_diff(r, "alone", "planted_zero")
    ok_id = r["tunnels"]["identity_source"]["identical"] and r["tunnels"]["perturbed_source"]["detected"]
    ok = up[0] > 2.8 * up[1] and dn[0] > 2.8 * dn[1] and ok_id
    out = {"seed": r["seed"], "n": r["n"], "up_minus_alone": up, "alone_minus_zero": dn,
           "identity_source": r["tunnels"]["identity_source"], "perturbed_source": r["tunnels"]["perturbed_source"],
           "verdict": "FLOOR PASS" if ok else "FLOOR FAIL (blind)"}
    print(json.dumps(out, indent=1))
    return out


def report(paths):
    rs = [json.loads(Path(p).read_text()) for p in paths]
    base = [r for r in rs if r["kind"] == "base"]
    src = [r for r in rs if r["kind"] == "source"]
    ident = all(r["tunnels"]["identity"]["identical"] for r in base) and \
        all(r["tunnels"]["identity_source"]["identical"] for r in src)
    reads_ok = all(v["mismatches"] == 0 for r in base for v in r["belonging_reads"].values())
    phases = sorted({ph for r in base for ph in r["belonging_reads"]})
    perturbed = all(r["tunnels"]["perturbed"]["detected"] for r in base) and \
        all(r["tunnels"]["perturbed_source"]["detected"] for r in src)
    p2 = all(r.get("p2_setup_identity") for r in rs)
    mean = lambda name: float(np.mean([r["tunnels_B1"][name] for r in src]))
    alone, null = mean("alone"), mean("null")
    inb = lambda x: BAND[0] <= x <= BAND[1]
    if not (ident and reads_ok and p2):
        verdict = "HARNESS FAIL (identity)"
    elif not perturbed:
        verdict = "HARNESS FAIL (blind identity check)"
    elif inb(null):
        verdict = "FAIL (null passes)"
    elif inb(alone):
        verdict = "PASS"
    else:
        verdict = "FAIL"
    out = {"seeds_base": [r["seed"] for r in base], "seeds_source": [r["seed"] for r in src],
           "n": sorted({r["n"] for r in rs}), "identity": ident, "belonging_reads_identical": reads_ok,
           "belonging_read_phases": phases, "p2_setup_identity": p2, "perturbation_detected": perturbed,
           "B1_alone_by_seed": [r["tunnels_B1"]["alone"] for r in src], "B1_alone_mean": alone,
           "B1_null_by_seed": [r["tunnels_B1"]["null"] for r in src], "B1_null_mean": null,
           "report_only": {"standing_only_mean": mean("standing_only"), "planted_up_mean": mean("planted_up"),
                           "planted_zero_mean": mean("planted_zero"),
                           "integrated_B1_base_by_seed": [r["integrated"]["B1_test"] for r in base],
                           "integrated_B1_source_by_seed": [r["integrated"]["B1_test"] for r in src]},
           "outside_write_cells": {r["kind"] + str(r["seed"]): {k: v["outside_write_cells"] for k, v in r["tunnels"].items()}
                                   for r in rs},
           "calls": {r["kind"] + str(r["seed"]): r["tunnels"][next(iter(r["tunnels"]))]["calls"] for r in rs},
           "band": BAND, "verdict": verdict}
    print(json.dumps(out, indent=1))
    return out


def check():
    import world as W
    fn, live_src = compile_block(W, {k: W.__dict__[k] for k in BLOCK_CONSTS})
    import inspect
    same = inspect.getsource(W.weekly_belonging).strip() == live_src.strip()
    print(json.dumps({"compiled": callable(fn), "source_matches_live_function": same,
                      "stores": STORES + LIST_STORES, "reset_inputs": RESET_INPUTS,
                      "block_constants": {k: W.__dict__[k] for k in BLOCK_CONSTS}, "source_constants": SOURCE}, indent=1))
    return same


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", choices=["base", "source"])
    ap.add_argument("--seed", type=int)
    ap.add_argument("--n", type=int)
    ap.add_argument("--out")
    ap.add_argument("--floor")
    ap.add_argument("--report", nargs="+")
    ap.add_argument("--report-out")
    a = ap.parse_args(argv)
    if a.check:
        sys.exit(0 if check() else 1)
    if a.run:
        if a.seed is None:
            raise SystemExit("--seed is required")
        run(a.run, a.seed, a.n, a.out)
    if a.floor:
        floor(a.floor)
    if a.report:
        r = report(a.report)
        if a.report_out:
            Path(a.report_out).write_text(json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
