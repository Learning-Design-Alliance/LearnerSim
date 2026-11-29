"""GAP_DROP re-sized at the answer level, and the flown E3's recovery on it (Part M's report-only arm made a
registered run). Prior, derivation, targets, tolerance and verdict rule: out/ledger/prior-gapdrop-resize.json, committed
alone before any recovery run. Reads no corpus: the simulator's worlds only. Sourced sizes come from the committed
e3-gap-term aggregates (a separate study README, Addenda 2 and 4): assist17's all-rows step .17 and Bridge
2006-07's dose .2 per unit of log(1 + gap days) - log(1 + 1/24), both read as logit offsets on the answer.

Why: Part M built GAP_DROP with GAP_STEP .17 and GAP_DOSE .2 in the world's eta. The eta drop reaches the answers
attenuated (the known-state mixture, the guessing floor, noticing), and its build check counted eta, so it passed while
the answers carried about a quarter of the sourced drop. Here the check is on answers.

    python3 estimator_recovery_gapresize.py --answer-drop SEED OBS [STEP:DOSE ...]
        # paired worlds (switch off, then on at each STEP:DOSE, default world.py's after OVERRIDE): the realised logit
        # drop on day-return first answers per gap bin, beside the sourced target -> out/estimator/gapresize/
    EST_SCRATCH=<rows> python3 estimator_recovery_gapresize.py --score [--partl-rows DIR]
        # -> out/estimator/recovery-gapresize-2026-11-11.json and the one verdict string

The answer-level measure. Two worlds on the same seed and setting, the drop off and on (no draws either way, so they are
paired draw for draw until an outcome differs). In each, every logged short answer is classed as world.attempt classes
it: a day return when the learner's last practice on the component was on an earlier calendar day (last_prac >= 0 and
< today), with gap = today - last_prac. Per gap bin (1, 2-3, 4-7, 8+ calendar days), the realised drop is
logit(rate off) - logit(rate on) on day returns MINUS the same contrast on the other short answers (not returns): the
not-return contrast is learning moved by the drop (fewer successes, earlier quits), which a state estimator reads as
state, so it is taken out (a difference in differences; the raw return contrast is reported beside). The target
per bin is the sourced formula .17 + .2 (log(1 + gap) - log(1 + 1/24)) averaged over the on world's returns in the bin.
The class is read from world state at the call (last_prac), by wrapping world.attempt; the wrapper draws nothing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUTD = HERE / "out" / "estimator" / "gapresize"
OUTF = HERE / "out" / "estimator" / "recovery-gapresize-2026-11-11.json"
SRC_STEP, SRC_DOSE = 0.17, 0.2           # e3-gap-term: assist17 all-rows step; Bridge 2006-07 dose
GAP_BINS = ((1, 1), (2, 3), (4, 7), (8, 10 ** 6))
BIN_NAMES = ("1", "2-3", "4-7", "8+")
SEEDS = (0, 1, 39, 40)
BASE_SEEDS = (0, 1)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def g_src(gap):
    return SRC_STEP + SRC_DOSE * np.maximum(0.0, np.log1p(np.maximum(gap, 1)) - np.log1p(1 / 24))


def logit(p):
    return float(np.log(p / (1 - p)))


def run_world(W, seed, obs, on, step, dose, last_day):
    """One world, days 0..last_day-1 (estimator_recovery.build_cache's school days), the answer classes tallied."""
    W.N_LEARNERS, W.OBS_2PL = 4000, int(obs)
    W.GAP_DROP, W.GAP_STEP, W.GAP_DOSE = int(on), float(step), float(dose)
    nb = len(GAP_BINS)
    T = {"ret_n": np.zeros(nb), "ret_y": np.zeros(nb), "ret_tgt": np.zeros(nb), "ret_eta": np.zeros(nb),
         "ret_un_n": np.zeros(nb), "ret_un_y": np.zeros(nb),
         "oth_n": 0.0, "oth_y": 0.0, "oth_un_n": 0.0, "oth_un_y": 0.0, "short_n": 0.0}
    orig = W.attempt

    def wrapped(w, *a, **k):
        lg = a[5] if len(a) > 5 else k.get("log", True)
        if not lg:
            return orig(w, *a, **k)
        idx, k_short = np.asarray(a[0]), np.asarray(a[2])
        short = k_short >= 0
        cal = W.calendar(w.day)
        lp = w.last_prac[idx, np.maximum(k_short, 0)]
        back = short & (lp >= 0) & (lp < cal)
        gap = np.where(back, cal - lp, 0)
        y = orig(w, *a, **k)
        un = w.log["help"][-1] == 0
        T["short_n"] += short.sum()
        oth = short & ~back
        T["oth_n"] += oth.sum()
        T["oth_y"] += y[oth].sum()
        T["oth_un_n"] += (oth & un).sum()
        T["oth_un_y"] += y[oth & un].sum()
        for j, (lo, hi) in enumerate(GAP_BINS):
            m = back & (gap >= lo) & (gap <= hi)
            T["ret_n"][j] += m.sum()
            T["ret_y"][j] += y[m].sum()
            T["ret_tgt"][j] += g_src(gap[m]).sum()
            T["ret_eta"][j] += (step + dose * np.maximum(0.0, np.log1p(np.maximum(gap[m], 1)) - np.log1p(1 / 24))).sum()
            T["ret_un_n"][j] += (m & un).sum()
            T["ret_un_y"][j] += y[m & un].sum()
        return y

    W.attempt = wrapped
    try:
        w = W.build(seed)
        for _ in range(last_day):
            W.school_day(w)
    finally:
        W.attempt = orig
    lg = W.logs(w)
    h = hashlib.sha1()
    for key in ("learner", "day", "item", "correct"):
        h.update(np.ascontiguousarray(lg[key]).tobytes())
    return T, h.hexdigest()


def contrast(Toff, Ton):
    out = {"bins": {}}
    for j, nm in enumerate(BIN_NAMES):
        n0, n1 = Toff["ret_n"][j], Ton["ret_n"][j]
        r0, r1 = Toff["ret_y"][j] / max(n0, 1), Ton["ret_y"][j] / max(n1, 1)
        u0 = Toff["ret_un_y"][j] / max(Toff["ret_un_n"][j], 1)
        u1 = Ton["ret_un_y"][j] / max(Ton["ret_un_n"][j], 1)
        out["bins"][nm] = {"n_off": int(n0), "n_on": int(n1), "rate_off": r0, "rate_on": r1,
                           "drop": logit(r0) - logit(r1), "drop_unassisted": logit(u0) - logit(u1),
                           "target": Ton["ret_tgt"][j] / max(n1, 1), "eta_drop": Ton["ret_eta"][j] / max(n1, 1)}
    o0, o1 = Toff["oth_y"] / Toff["oth_n"], Ton["oth_y"] / Ton["oth_n"]
    out["not_returns"] = {"rate_off": o0, "rate_on": o1, "contrast": logit(o0) - logit(o1)}
    out["return_share_on"] = float(Ton["ret_n"].sum() / Ton["short_n"])
    # all returns pooled: realised drop, and the target and eta averaged over the on world's returns
    R0, R1 = Toff["ret_y"].sum() / Toff["ret_n"].sum(), Ton["ret_y"].sum() / Ton["ret_n"].sum()
    out["all_returns"] = {"drop": logit(R0) - logit(R1), "target": float(Ton["ret_tgt"].sum() / Ton["ret_n"].sum()),
                          "eta_drop": float(Ton["ret_eta"].sum() / Ton["ret_n"].sum())}
    return out


def answer_drop(seed, obs, pairs):
    sys.path.insert(0, str(HERE))
    import world as W
    import estimator_recovery as R
    last = R.LAST_DAY
    if not pairs:
        pairs = [(W.GAP_STEP, W.GAP_DOSE)]
    t0 = time.time()
    Toff, hoff = run_world(W, seed, obs, False, 0.0, 0.0, last)
    log(f"seed {seed} obs {obs}: off world in {time.time() - t0:.0f}s")
    res = {"seed": seed, "obs2pl": obs, "last_day": last, "off_log_sha1": hoff, "arms": []}
    for st, do in pairs:
        t0 = time.time()
        Ton, hon = run_world(W, seed, obs, True, st, do, last)
        c = contrast(Toff, Ton)
        res["arms"].append({"GAP_STEP": st, "GAP_DOSE": do, "on_log_sha1": hon, **c})
        log(f"seed {seed} obs {obs} step {st} dose {do} ({time.time() - t0:.0f}s): "
            + "; ".join(f"{nm} d {c['bins'][nm]['n_on']:.0f}: {c['bins'][nm]['drop']:+.3f} (target {c['bins'][nm]['target']:.3f},"
                        f" eta {c['bins'][nm]['eta_drop']:.3f})" for nm in BIN_NAMES)
            + f"; not returns {c['not_returns']['contrast']:+.3f}")
    OUTD.mkdir(parents=True, exist_ok=True)
    tag = "-".join(f"{st:g}_{do:g}" for st, do in pairs)
    (OUTD / f"answer-drop-seed{seed}-obs{obs}-{tag}.json").write_text(json.dumps(res, indent=1, default=float))


# ---------------------------------------------------------------- the registered reading

def prior():
    return json.loads((HERE / "out" / "ledger" / "prior-gapdrop-resize.json").read_text())


def answer_check(P):
    """The registered answer-level build check, on the eight verdict worlds at the derived sizes."""
    st, do = P["derived"]["GAP_STEP"], P["derived"]["GAP_DOSE"]
    tol = P["answer_check"]
    per, pooled = [], {nm: [0.0, 0.0, 0.0] for nm in BIN_NAMES}
    missing = []
    for s in SEEDS:
        for o in (0, 1):
            f = OUTD / f"answer-drop-seed{s}-obs{o}-{st:g}_{do:g}.json"
            if not f.exists():
                missing.append(f.name)
                continue
            a = json.loads(f.read_text())["arms"][0]
            nr = a["not_returns"]["contrast"]
            per.append({"seed": s, "obs": o, **{nm: a["bins"][nm]["drop"] - nr for nm in BIN_NAMES},
                        **{f"{nm} raw": a["bins"][nm]["drop"] for nm in BIN_NAMES},
                        "all": a["all_returns"]["drop"] - nr, "not_returns": nr})
            for nm in BIN_NAMES:
                b = a["bins"][nm]
                pooled[nm][0] += (b["drop"] - nr) * b["n_on"]
                pooled[nm][1] += b["target"] * b["n_on"]
                pooled[nm][2] += b["n_on"]
    if missing:
        return False, {"missing": missing}
    rows = {nm: {"drop": v[0] / v[2], "target": v[1] / v[2], "n_on_mean": v[2] / len(per)} for nm, v in pooled.items()}
    fails = []
    for nm in tol["bins"]:
        r = rows[nm]
        lim = max(tol["abs"], tol["rel"] * r["target"])
        r["tolerance"] = lim
        r["within"] = abs(r["drop"] - r["target"]) <= lim
        if not r["within"]:
            fails.append(f"{nm} d: {r['drop']:.3f} vs target {r['target']:.3f} (tolerance {lim:.3f})")
    worst_div = max(abs(p["not_returns"]) for p in per)
    if worst_div > tol["divergence_max"]:
        fails.append(f"not-return contrast {worst_div:.3f} > {tol['divergence_max']}")
    return not fails, {"pooled_by_bin": rows, "per_world": per, "fails": fails, "max_abs_not_return_contrast": worst_div}


def partl_reproduced():
    """Part L's reference rows were regenerated: each regenerated job json must equal the committed one byte for byte
    (git HEAD), else the reference is not Part L's."""
    import subprocess
    bad = []
    names = [f"partl/job-pooleb1-gapstepdose-all-seed{s}-obs{o}.json" for s in SEEDS for o in (0, 1)]
    names += [f"partj/job-seed{s}-obs{o}.json" for s in BASE_SEEDS for o in (0, 1)]
    for nm in names:
        rel = f"out/estimator/{nm}"
        try:
            head = subprocess.run(["git", "show", f"HEAD:./{rel}"], cwd=HERE, capture_output=True, check=True).stdout
        except subprocess.CalledProcessError:
            bad.append(f"{nm}: not committed")
            continue
        if (HERE / rel).read_bytes() != head:
            bad.append(f"{nm}: differs from the committed job json")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--answer-drop", nargs=2, type=int, metavar=("SEED", "OBS2PL"))
    ap.add_argument("pairs", nargs="*", help="STEP:DOSE pairs for --answer-drop (default world.py's after OVERRIDE)")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--partl-rows", type=Path, default=Path("/dev/shm/gapresize/partl"))
    a = ap.parse_args()
    if a.answer_drop:
        answer_drop(*a.answer_drop, [tuple(float(x) for x in p.split(":")) for p in a.pairs])
        return
    if not a.score:
        ap.error("--answer-drop or --score")
    import estimator_recovery as R
    import estimator_recovery_partm as M
    P = prior()
    tag = P["world_tag"]
    cuts = json.loads((R.OUT / "cutoff.json").read_text())
    res = {"rules": "out/ledger/prior-gapdrop-resize.json (committed before any recovery run)", "tag": tag,
           "derived": P["derived"]}
    ok, ac = answer_check(P)
    res["answer_check"] = {"pass": ok, **ac}
    rep = partl_reproduced()
    res["partl_reference_reproduced"] = {"pass": not rep, "mismatches": rep}
    v, d = M.feature("GAP_DROP", tag, a.partl_rows, cuts, seeds=SEEDS)
    res["feature"] = {"partm_string": v, **d}
    # the base arm (both options off) on the re-sized world against Part L's base rows, seeds 0-1 (report only)
    if all((M.SCR / f"rows-partj{tag}-seed{s}-obs{o}.npz").exists() for s in BASE_SEEDS for o in (0, 1)):
        base = {}
        for o in (0, 1):
            for wn in ("W1off", "W2"):
                Df = M.rows(M.SCR, tag, BASE_SEEDS, o, wn)
                Dl = M.rows(a.partl_rows, "", BASE_SEEDS, o, wn)
                _, _, hi = M.compare(Df, Dl, cuts[str(o)]["c"])
                base[f"{wn} / OBS {o}"] = hi
        res["base_arm_report_only"] = base
    if not ok:
        verdict = f"STOPPED (answer-level build check fails: {'; '.join(ac.get('fails') or ac.get('missing'))})"
    elif rep:
        verdict = f"STOPPED (Part L reference not reproduced: {'; '.join(rep[:3])})"
    elif v.startswith("NOT BUILT"):
        verdict = f"STOPPED ({v})"
    elif v.startswith("BUILT, E3 MISSES"):
        kinds = sorted({m.split(':')[0] for m in d["miss_clauses"]})
        verdict = f"RESIZED, E3 MISSES ({', '.join(kinds)}: {'; '.join(d['miss_clauses'][:4])}" \
                  f"{'; +' + str(len(d['miss_clauses']) - 4) + ' more' if len(d['miss_clauses']) > 4 else ''})"
    else:
        hi = {k: w_["hi"] for k, w_ in d["worlds"].items() if not k.startswith("W0")}
        nums = "; ".join(f"{k} cov80 {h['16-31']['cov80']:.3f}/{h['32+']['cov80']:.3f} bias {h['16-31']['bias']:+.3f}/"
                         f"{h['32+']['bias']:+.3f}" for k, h in hi.items())
        verdict = f"RESIZED, E3 RECOVERS ({nums})"
    res["verdict"] = verdict
    OUTF.write_text(json.dumps(res, indent=1, default=float))
    print(verdict)


if __name__ == "__main__":
    main()
