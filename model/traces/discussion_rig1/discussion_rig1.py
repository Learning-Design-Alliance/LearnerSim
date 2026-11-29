"""
Rig 1, the wind tunnel (PLAYBOOK 5d, 5e), for one mechanism: discussion-persuasion (mechanisms.yaml; flight 2
"retention-weeks" lists "validate discussion-persuasion alone (rig 1): build an isolation harness"). Written 6 Nov 2026
(claude/unspecified, the flight-2 blocker owner for discussion-persuasion). Rules, verdict strings and priors: README.md
beside this file, committed before any run. Spent simulator seeds only. Reads no corpus and nothing unpublished.
Edits no pinned file: it wraps world.py and patterns.py functions at run time and copies no formula.

The mechanism's code (mechanisms.yaml `current_form`, code_anchors.yaml) is world.py's `discuss_pairs()`, `revise()`,
`reason()` and `_discussion_learning()`. The phase ledger (out/ledger/subsystems-phase.json) gives it two units, both
with `targets_judgeable_alone: []`:
  B07  discussion-persuasion @ H discuss_pairs
  B20  discussion-persuasion @ H revise
"H" is a harness phase: the only callers anywhere (outside versions/ and traces/) are patterns.m1_m2_discussion (M1,
M2) and patterns.m3_central (M3), both run once, at day 330, each on deep copies (W.branch) of the live world. So the
block is already a treatment applied to copies: its boundary inputs are the live world's knowledge and misconception
state at day 330 (`bus: knowledge state`, `reason:frac`), and the first answers and judged confidences the response
block gives on the copy (`y`, `c`).

One kind of run: patterns.py's own main on a spent seed, with probes that only read and copy, stopped right after the
day-330 discussion calls (nothing after them is read). At the live call the world is deep-copied; every tunnel runs
patterns' own m1_m2_discussion() then m3_central() on its own copy with the block's four constants set, so the
tunnels share every boundary input and every random draw (common random numbers):
  identity         world.py's constants: must reproduce the live harness's outputs exactly
  perturbed        SWITCH_K x 1.01: must NOT reproduce them (else the identity check is blind)
  null             SWITCH_K = ARG = CO_CONSTRUCT = 0: no persuasion (disagreeing partners settle by a coin)
  confidence_only  ARG = 0 (rival K6 "confidence alone persuades"; also the floor's planted-zero world)
  reasons_only     SWITCH_K = 0 (reasons alone; report only)
  planted_up       ARG x 2 (the floor's planted-up world)

Two further checks, over the whole run up to the stop:
  live calls   every call of discuss_pairs/revise/reason/_discussion_learning whose world is the LIVE world (expected 0)
  invariance   the live world after the live day-330 discussion calls equals its copy from before them, every
               attribute, except `sitting` (new_sitting() once in each harness; expected +2)
Together with the static call-site list (--check) these test whether the block can reach any live statistic at all.

Per-class counts of every switch are recorded from the block's own calls (pairs are formed within classes), so the
floor's SE comes from resampling classes, the unit the harness pairs within.

    python3 traces/discussion_rig1/discussion_rig1.py --check
    python3 traces/discussion_rig1/discussion_rig1.py --run --seed S [--n N] --out <json>
    python3 traces/discussion_rig1/discussion_rig1.py --floor <json>
    python3 traces/discussion_rig1/discussion_rig1.py --report <json>... [--report-out <json>]
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent.parent  # model
sys.path.insert(0, str(STUDY))

FUNCS = ["discuss_pairs", "revise", "reason", "_discussion_learning"]
BLOCK_CONSTS = ["SWITCH_K", "CO_CONSTRUCT", "ARG", "MIS_ARG"]
M_KEYS = ["M1_gain_low", "M1_gain_mid", "M1_gain_high", "M1_switch_rw", "M1_switch_wr", "M1_asymmetry",
          "M1_neither_gain", "M2_ratio", "M3_pairs", "M3_wrong_hub", "M3_right_hub"]
M1_LABELS, M3_LABELS = ["M1", "M2"], ["M3_pairs", "M3_wrong_hub", "M3_right_hub"]


class StopRun(Exception):
    pass


def tunnels_for(W):
    base = {k: W.__dict__[k] for k in BLOCK_CONSTS}
    return [("identity", dict(base)),
            ("perturbed", {**base, "SWITCH_K": base["SWITCH_K"] * 1.01}),
            ("null", {**base, "SWITCH_K": 0.0, "ARG": 0.0, "CO_CONSTRUCT": 0.0}),
            ("confidence_only", {**base, "ARG": 0.0}),
            ("reasons_only", {**base, "SWITCH_K": 0.0}),
            ("planted_up", {**base, "ARG": base["ARG"] * 2})]


class Recorder:
    """Per-class counts of the block's switches, by harness label (the order in which branch copies first appear)."""

    def __init__(self, labels, n_classes):
        self.labels, self.seen, self.nc = labels, [], n_classes
        self.c = {lab: {k: np.zeros(n_classes, np.int64) for k in ("rw", "wr", "n", "w0", "w1")} for lab in labels}

    def label(self, w):
        for j, o in enumerate(self.seen):
            if o is w:
                return self.labels[j]
        self.seen.append(w)
        return self.labels[len(self.seen) - 1] if len(self.seen) <= len(self.labels) else "extra"

    def pairs(self, w, a, b, y, na, nb):
        lab = self.label(w)
        if lab == "extra":
            raise RuntimeError("more branch copies than harness labels: the label rule no longer fits patterns.py")
        c, cls = self.c[lab], w.cls
        ya, yb = y[a], y[b]
        rw = (ya & ~na).astype(int) + (yb & ~nb).astype(int)
        wr = (~ya & na).astype(int) + (~yb & nb).astype(int)
        ca = cls[a]
        c["rw"] += np.bincount(ca, rw, self.nc).astype(np.int64)
        c["wr"] += np.bincount(ca, wr, self.nc).astype(np.int64)
        c["n"] += np.bincount(ca, minlength=self.nc) * 2
        c["w0"] += np.bincount(cls, (~y).astype(int), self.nc).astype(np.int64)
        after = y.copy()
        after[a], after[b] = na, nb
        c["w1"] += np.bincount(cls, (~after).astype(int), self.nc).astype(np.int64)

    def revised(self, w, idx, y, new):
        lab = self.label(w)
        c, cls = self.c[lab], w.cls[idx]
        c["w0"] += np.bincount(cls, (~y).astype(int), self.nc).astype(np.int64)
        c["w1"] += np.bincount(cls, (~new).astype(int), self.nc).astype(np.int64)
        c["rw"] += np.bincount(cls, (y & ~new).astype(int), self.nc).astype(np.int64)
        c["wr"] += np.bincount(cls, (~y & new).astype(int), self.nc).astype(np.int64)
        c["n"] += np.bincount(cls, minlength=self.nc)

    def dump(self):
        return {lab: {k: v.tolist() for k, v in d.items()} for lab, d in self.c.items()}


def same(a, b):
    """Exact equality of two world attributes (arrays, containers, generators, scalars)."""
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        a, b = np.asarray(a), np.asarray(b)
        if a.shape != b.shape or a.dtype != b.dtype:
            return False
        return bool(np.array_equal(a, b, equal_nan=a.dtype.kind in "fc"))
    if isinstance(a, np.random.Generator):
        return isinstance(b, np.random.Generator) and a.bit_generator.state == b.bit_generator.state
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return isinstance(b, (list, tuple)) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    try:
        r = a == b
        return bool(r) if not isinstance(r, np.ndarray) else bool(r.all())
    except Exception:
        return repr(a) == repr(b)


def stats_equal(x, y):
    keys = set(x) | set(y)
    return all(k in x and k in y and (x[k] == y[k] or (x[k] != x[k] and y[k] != y[k])) for k in keys)


def run(seed, n=None, out=None):
    env = [p for p in os.environ.get("OVERRIDE", "").split(",") if p]
    clash = [p for p in env if p.split("=")[0] in BLOCK_CONSTS]
    if clash:
        raise SystemExit(f"OVERRIDE sets the harness's own constants: {clash}")
    if n:
        os.environ["OVERRIDE"] = ",".join(env + [f"N_LEARNERS={n}"])
    os.environ["TAG"] = f"discrig-s{seed}-{os.getpid()}"
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)  # a fresh clone has no out/
    import world as W
    import patterns as P

    res = {"seed": seed, "n": W.N_LEARNERS, "block_constants": {k: W.__dict__[k] for k in BLOCK_CONSTS}}
    live = {"w": None}
    calls = {f: {"live": 0, "copy": 0} for f in FUNCS}
    state = {"rec": None, "snap": None, "live_m1": None, "live_rec": None}
    orig = {f: W.__dict__[f] for f in FUNCS}
    orig_build, orig_m1, orig_m3 = W.build, P.m1_m2_discussion, P.m3_central

    def counted(name):
        f = orig[name]

        def g(w, *args, **kw):
            calls[name]["live" if w is live["w"] else "copy"] += 1
            out_ = f(w, *args, **kw)
            rec = state["rec"]
            if rec is not None and name == "discuss_pairs":
                a, b, item, y, c = args[:5]
                rec.pairs(w, np.asarray(a), np.asarray(b), np.asarray(y), out_[0], out_[1])
            if rec is not None and name == "revise":
                idx, item, y = args[:3]
                rec.revised(w, np.asarray(idx), np.asarray(y), out_)
            return out_
        return g

    def build(*a, **k):
        w = orig_build(*a, **k)
        if live["w"] is None:
            live["w"] = w
        return w

    def nclasses(w):
        return int(np.max(w.cls)) + 1

    def m1(w):
        if w is not live["w"]:
            return orig_m1(w)
        state["snap"] = copy.deepcopy(w)  # before the live call: the tunnels' common starting point
        state["rec"] = Recorder(M1_LABELS, nclasses(w))
        r = orig_m1(w)
        state["live_m1"], state["live_rec"] = r, state["rec"]
        state["rec"] = None
        return r

    def m3(w):
        if w is not live["w"]:
            return orig_m3(w)
        rec = Recorder(M3_LABELS, nclasses(w))
        state["rec"] = rec
        r3 = orig_m3(w)
        state["rec"] = None
        live_out = {**state["live_m1"], **r3}
        live_counts = {**state["live_rec"].dump(), **rec.dump()}
        # invariance of the live world across the two live harness calls (sitting excepted)
        snap = state["snap"]
        diffs = sorted(k for k in set(vars(w)) | set(vars(snap)) if k != "sitting"
                       and not (k in vars(w) and k in vars(snap) and same(vars(w)[k], vars(snap)[k])))
        res["invariance"] = {"differing_attributes": diffs, "sitting_before": int(snap.sitting),
                             "sitting_after": int(w.sitting), "n_attributes": len(vars(w))}
        res["live"] = {k: float(v) if isinstance(v, (float, np.floating)) else v for k, v in live_out.items()}
        res["live_counts"] = live_counts
        res["tunnels"] = {}
        for name, consts in tunnels_for(W):
            saved = {k: W.__dict__[k] for k in BLOCK_CONSTS}
            t = copy.deepcopy(snap)
            for k, v in consts.items():
                W.__dict__[k] = type(saved[k])(v)
            try:
                state["rec"] = Recorder(M1_LABELS, nclasses(t))
                a1 = orig_m1(t)
                c1 = state["rec"].dump()
                state["rec"] = Recorder(M3_LABELS, nclasses(t))
                a3 = orig_m3(t)
                c3 = state["rec"].dump()
            finally:
                state["rec"] = None
                for k, v in saved.items():
                    W.__dict__[k] = v
            st = {k: float(v) if isinstance(v, (float, np.floating)) else v for k, v in {**a1, **a3}.items()}
            cnt = {**c1, **c3}
            res["tunnels"][name] = {"constants": consts, "stats": st, "counts": cnt,
                                    "matches_live": stats_equal(st, res["live"]) and cnt == live_counts}
        raise StopRun

    for f in FUNCS:
        W.__dict__[f] = counted(f)
    W.build, P.m1_m2_discussion, P.m3_central = build, m1, m3
    t0 = time.time()
    sys.argv = ["patterns.py", "--seed", str(seed)]
    try:
        P.main()
        res["stopped"] = False
    except StopRun:
        res["stopped"] = True
    finally:
        for f in FUNCS:
            W.__dict__[f] = orig[f]
        W.build, P.m1_m2_discussion, P.m3_central = orig_build, orig_m1, orig_m3
    res["seconds"] = round(time.time() - t0)
    res["calls"] = calls
    if out:
        Path(out).write_text(json.dumps(res, default=float))
    return res


# ------------------------------------------------------------------------------------------------- reading

def q_share(c, lab="M1"):
    rw, wr = np.asarray(c[lab]["rw"]), np.asarray(c[lab]["wr"])
    return rw, wr


def boot_q(r, a, b, reps=500, seed=11):
    """Paired difference in q = wr / (wr + rw) on M1 (random pairs) between tunnels a and b, and its SE by
    resampling classes (the unit the harness pairs within); both tunnels share each resample."""
    rwa, wra = q_share(r["tunnels"][a]["counts"])
    rwb, wrb = q_share(r["tunnels"][b]["counts"])
    used = np.flatnonzero((rwa + wra + rwb + wrb) > 0)
    rng = np.random.default_rng(seed)

    def q(rw, wr, idx):
        return wr[idx].sum() / max(wr[idx].sum() + rw[idx].sum(), 1)
    d0 = q(rwa, wra, used) - q(rwb, wrb, used)
    ds = []
    for _ in range(reps):
        idx = used[rng.integers(0, len(used), len(used))]
        ds.append(q(rwa, wra, idx) - q(rwb, wrb, idx))
    return float(d0), float(np.std(ds, ddof=1)), int(len(used))


def floor(path):
    r = json.loads(Path(path).read_text())
    id_ok = r["tunnels"]["identity"]["matches_live"]
    pert_ok = not r["tunnels"]["perturbed"]["matches_live"]
    up = boot_q(r, "planted_up", "identity")
    down = boot_q(r, "identity", "confidence_only")
    ok = id_ok and pert_ok and up[0] > 2.8 * up[1] and down[0] > 2.8 * down[1]
    out = {"seed": r["seed"], "identity_matches_live": id_ok, "perturbed_detected": pert_ok,
           "q_up_minus_alone": {"diff": up[0], "se": up[1], "classes": up[2], "z": up[0] / up[1] if up[1] else None},
           "q_alone_minus_zero": {"diff": down[0], "se": down[1], "classes": down[2],
                                  "z": down[0] / down[1] if down[1] else None},
           "verdict": "FLOOR PASS" if ok else "FLOOR FAIL (blind)"}
    print(json.dumps(out, indent=1))
    return out


def patterns_pass(P, s):
    """patterns.py's own M1, M2, M3 pattern rules (patterns.py, the v5c block), applied to one set of statistics."""
    ins = P.inside
    return {"M1": bool(s["M1_gain_mid"] > max(s["M1_gain_low"], s["M1_gain_high"])
                       and all(ins(k, s[k]) for k in ("M1_switch_rw", "M1_asymmetry", "M1_neither_gain"))),
            "M2": ins("M2_ratio", s["M2_ratio"]),
            "M3": all(ins(k, s[k]) for k in ("M3_pairs", "M3_wrong_hub", "M3_right_hub"))}


def report(paths):
    import patterns as P
    runs = [json.loads(Path(p).read_text()) for p in paths]
    names = list(runs[0]["tunnels"])
    means = {t: {k: float(np.nanmean([r["tunnels"][t]["stats"][k] for r in runs])) for k in M_KEYS} for t in names}
    per_seed = {t: {k: [r["tunnels"][t]["stats"][k] for r in runs] for k in M_KEYS} for t in names}
    c1 = all(r["tunnels"]["identity"]["matches_live"] for r in runs)
    c2 = all(not r["tunnels"]["perturbed"]["matches_live"] for r in runs)
    alone = patterns_pass(P, means["identity"])
    null = patterns_pass(P, means["null"])
    c3, c4 = all(alone.values()), not all(null.values())
    if not c1:
        verdict = "HARNESS FAIL (identity)"
    elif not c2:
        verdict = "HARNESS FAIL (blind identity check)"
    elif c3 and c4:
        verdict = "PASS (report-only)"
    elif c3:
        verdict = "FAIL (null passes) (report-only)"
    else:
        verdict = "FAIL (report-only)"
    live_zero = all(sum(v["live"] for v in r["calls"].values()) == 0 for r in runs)
    invariant = all(not r["invariance"]["differing_attributes"]
                    and r["invariance"]["sitting_after"] - r["invariance"]["sitting_before"] == 2 for r in runs)
    out = {"seeds": [r["seed"] for r in runs], "n": runs[0]["n"], "verdict": verdict,
           "identity_every_seed": c1, "perturbed_detected_every_seed": c2,
           "patterns_alone": alone, "patterns_null": null,
           "patterns_by_tunnel": {t: patterns_pass(P, means[t]) for t in names},
           "seed_means": means, "per_seed": per_seed,
           "structural": {"no_live_call": live_zero, "live_world_invariant": invariant,
                          "verdict": "STRUCTURAL ZERO CONFIRMED" if live_zero and invariant else "LIVE PATH FOUND",
                          "calls": [r["calls"] for r in runs],
                          "invariance": [r["invariance"] for r in runs]}}
    print(json.dumps(out, indent=1))
    return out


def check():
    """Static: every caller of the block outside versions/ and traces/, and the anchored source still present."""
    pat = re.compile(r"\b(discuss_pairs|revise|_discussion_learning)\(")
    sites = []
    for f in sorted(STUDY.rglob("*.py")):
        rel = f.relative_to(STUDY).as_posix()
        if rel.startswith(("versions/", "traces/")) or "__pycache__" in rel:
            continue
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if pat.search(line) and not line.lstrip().startswith("def "):
                sites.append(f"{rel}:{i}: {line.strip()}")
    import world as W
    out = {"call_sites": sites, "functions_present": all(callable(W.__dict__.get(f)) for f in FUNCS),
           "block_constants": {k: W.__dict__[k] for k in BLOCK_CONSTS}}
    print(json.dumps(out, indent=1))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--n", type=int)
    ap.add_argument("--out")
    ap.add_argument("--floor")
    ap.add_argument("--report", nargs="+")
    ap.add_argument("--report-out")
    a = ap.parse_args(argv)
    if a.check:
        check()
    elif a.run:
        r = run(a.seed, a.n, a.out)
        print(json.dumps({"seed": r["seed"], "n": r["n"], "seconds": r["seconds"], "stopped": r["stopped"],
                          "identity": r.get("tunnels", {}).get("identity", {}).get("matches_live"),
                          "perturbed_differs": not r.get("tunnels", {}).get("perturbed", {}).get("matches_live", True),
                          "live_calls": {k: v["live"] for k, v in r["calls"].items()},
                          "invariance_diffs": r.get("invariance", {}).get("differing_attributes")}))
    elif a.floor:
        floor(a.floor)
    elif a.report:
        r = report(a.report)
        if a.report_out:
            Path(a.report_out).write_text(json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
