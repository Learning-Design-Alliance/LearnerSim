"""GAP_DROP_OBS, the session-start drop on the OBSERVED answer probability, sized and checked on answers (follow-up). Prior, design, targets, tolerances and verdict rule: out/ledger/prior-gapdrop-followup.json, committed alone
before any edit or run. Reads no corpus: the simulator's worlds only. No estimator or E3 run.

Why: sized GAP_DROP's eta offset on answers (step .15, dose 1.45). An eta offset reaches the answer only through
logistic_resp, so it plants the sourced drop up to 3 days and not beyond (4-7 d about .33 of .515, 8+ d about .02 of
.72): long-gap returns are answered from the known state or at a floor. GAP_DROP_OBS lowers the probability the success
draw uses, after everything attempt computes, so every class of answer carries it.

    python3 estimator_recovery_gapobs.py --ident3
        # seed 0 OBS 0 answer-check worlds by this code (GAP_DROP=1 at world.py's defaults, and off): their log
        # hashes against the committed out/estimator/gapresize/answer-drop-seed0-obs0-0.15_1.45.json
    python3 estimator_recovery_gapobs.py --answer-drop SEED OBS [STEP:DOSE ...]
        # paired worlds, GAP_DROP_OBS off then on at each STEP:DOSE (default world.py's GAP_OBS_STEP / GAP_OBS_DOSE):
        # the realised logit drop per gap bin beside the sourced target -> out/estimator/gapobs/
    python3 estimator_recovery_gapobs.py --check
        # the registered answer-level check on seeds 0, 1 x OBS 0, 1 at world.py's sizes -> out/estimator/gapobs-check.json

The measure is estimator_recovery_gapresize.py's, imported unchanged (run_world's wrapper on world.attempt, contrast,
the sourced target g_src): per gap bin, [logit(rate off) - logit(rate on)] on day returns minus the same on the other
short answers. run_world is called with its own switch off (GAP_DROP 0) and GAP_DROP_OBS set on the module, so its
eta_drop column reads 0 here and is not used.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTD = HERE / "out" / "estimator" / "gapobs"
OUTF = HERE / "out" / "estimator" / "gapobs-check.json"
PRIOR = HERE / "out" / "ledger" / "prior-gapdrop-followup.json"
GAPRESIZE_JSON = HERE / "out" / "estimator" / "gapresize" / "answer-drop-seed0-obs0-0.15_1.45.json"
CHECK_SEEDS = (0, 1)

sys.path.insert(0, str(HERE))
import estimator_recovery_gapresize as G  # noqa: E402


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def world_pair(W, seed, obs, on, step, dose, last):
    W.GAP_DROP_OBS, W.GAP_OBS_STEP, W.GAP_OBS_DOSE = int(on), float(step), float(dose)
    try:
        return G.run_world(W, seed, obs, False, 0.0, 0.0, last)
    finally:
        W.GAP_DROP_OBS = 0


def ident3():
    """seed 0 OBS 0 worlds rebuilt by this code: GAP_DROP=1 at world.py's default sizes, and the off world."""
    import world as W
    import estimator_recovery as R
    ref = json.loads(GAPRESIZE_JSON.read_text())
    orig = G.run_world
    st, do = W.GAP_STEP, W.GAP_DOSE
    t0 = time.time()
    _, h_off = orig(W, 0, 0, False, 0.0, 0.0, R.LAST_DAY)
    _, h_on = orig(W, 0, 0, True, st, do, R.LAST_DAY)
    W.GAP_DROP = 0
    out = {"defaults": {"GAP_STEP": st, "GAP_DOSE": do}, "off": h_off, "off_committed": ref["off_log_sha1"],
           "on": h_on, "on_committed": ref["arms"][0]["on_log_sha1"]}
    out["off_identical"] = h_off == ref["off_log_sha1"]
    out["on_identical"] = h_on == ref["arms"][0]["on_log_sha1"]
    log(f"I3 ({time.time() - t0:.0f}s): off {out['off_identical']}, on {out['on_identical']}")
    OUTD.mkdir(parents=True, exist_ok=True)
    (OUTD / "ident3-seed0-obs0.json").write_text(json.dumps(out, indent=1))


def answer_drop(seed, obs, pairs):
    import world as W
    import estimator_recovery as R
    last = R.LAST_DAY
    if not pairs:
        pairs = [(W.GAP_OBS_STEP, W.GAP_OBS_DOSE)]
    t0 = time.time()
    Toff, hoff = world_pair(W, seed, obs, False, 0.0, 0.0, last)
    log(f"seed {seed} obs {obs}: off world in {time.time() - t0:.0f}s")
    res = {"switch": "GAP_DROP_OBS", "seed": seed, "obs2pl": obs, "last_day": last, "off_log_sha1": hoff, "arms": []}
    for st, do in pairs:
        t0 = time.time()
        Ton, hon = world_pair(W, seed, obs, True, st, do, last)
        c = G.contrast(Toff, Ton)
        for b in c["bins"].values():
            b.pop("eta_drop", None)
        c["all_returns"].pop("eta_drop", None)
        # the mean planted offset per bin is the sourced formula scaled: offset = st + do x dose term, target = .17 + .2 x it
        for j, nm in enumerate(G.BIN_NAMES):
            b = c["bins"][nm]
            term = (b["target"] - G.SRC_STEP) / G.SRC_DOSE
            b["offset"] = st + do * term
            b["realised_net"] = b["drop"] - c["not_returns"]["contrast"]
        res["arms"].append({"GAP_OBS_STEP": st, "GAP_OBS_DOSE": do, "on_log_sha1": hon, **c})
        log(f"seed {seed} obs {obs} step {st} dose {do} ({time.time() - t0:.0f}s): "
            + "; ".join(f"{nm} d {c['bins'][nm]['n_on']:.0f}: {c['bins'][nm]['realised_net']:+.3f} (target "
                        f"{c['bins'][nm]['target']:.3f}, offset {c['bins'][nm]['offset']:.3f})" for nm in G.BIN_NAMES)
            + f"; not returns {c['not_returns']['contrast']:+.3f}")
    OUTD.mkdir(parents=True, exist_ok=True)
    tag = "-".join(f"{st:g}_{do:g}" for st, do in pairs)
    (OUTD / f"answer-drop-obs-seed{seed}-obs{obs}-{tag}.json").write_text(json.dumps(res, indent=1, default=float))


def check():
    """The registered answer-level check at world.py's GAP_OBS_STEP / GAP_OBS_DOSE, pooled over seeds 0, 1 x OBS 0, 1."""
    import world as W
    P = json.loads(PRIOR.read_text())["answer_check"]
    st, do = W.GAP_OBS_STEP, W.GAP_OBS_DOSE
    per, pooled, missing = [], {nm: [0.0, 0.0, 0.0] for nm in G.BIN_NAMES}, []
    for s in CHECK_SEEDS:
        for o in (0, 1):
            f = OUTD / f"answer-drop-obs-seed{s}-obs{o}-{st:g}_{do:g}.json"
            if not f.exists():
                missing.append(f.name)
                continue
            arm = [a for a in json.loads(f.read_text())["arms"] if (a["GAP_OBS_STEP"], a["GAP_OBS_DOSE"]) == (st, do)][0]
            nr = arm["not_returns"]["contrast"]
            per.append({"seed": s, "obs": o, "not_returns": nr, "all": arm["all_returns"]["drop"] - nr,
                        **{nm: arm["bins"][nm]["drop"] - nr for nm in G.BIN_NAMES},
                        **{f"{nm} raw": arm["bins"][nm]["drop"] for nm in G.BIN_NAMES}})
            for nm in G.BIN_NAMES:
                b = arm["bins"][nm]
                pooled[nm][0] += (b["drop"] - nr) * b["n_on"]
                pooled[nm][1] += b["target"] * b["n_on"]
                pooled[nm][2] += b["n_on"]
    res = {"rules": "out/ledger/prior-gapdrop-followup.json (committed before any edit or run)",
           "switch": "GAP_DROP_OBS", "GAP_OBS_STEP": st, "GAP_OBS_DOSE": do}
    if missing:
        res.update(passed=False, missing=missing)
        OUTF.write_text(json.dumps(res, indent=1, default=float))
        print(f"STOPPED (answer-check worlds missing: {', '.join(missing)})")
        return
    rows = {nm: {"drop": v[0] / v[2], "target": v[1] / v[2], "n_on_mean": v[2] / len(per)} for nm, v in pooled.items()}
    fails = []
    for nm in P["bins"]:
        r = rows[nm]
        lim = max(P["abs"], P["rel"] * r["target"])
        r["tolerance"] = lim
        r["within"] = bool(abs(r["drop"] - r["target"]) <= lim)
        if not r["within"]:
            fails.append(f"{nm} d {r['drop']:.3f} vs {r['target']:.3f} (tolerance {lim:.3f})")
    worst = max(abs(p["not_returns"]) for p in per)
    if worst > P["divergence_max"]:
        fails.append(f"not-return contrast {worst:.3f} > {P['divergence_max']}")
    # the three worlds outside the derivation (seed 0 OBS 0), pooled alone (reported, not judged)
    outside = {}
    for nm in G.BIN_NAMES:
        num = den = 0.0
        for p in per:
            if (p["seed"], p["obs"]) != (0, 0):
                f = OUTD / f"answer-drop-obs-seed{p['seed']}-obs{p['obs']}-{st:g}_{do:g}.json"
                b = [a for a in json.loads(f.read_text())["arms"] if (a["GAP_OBS_STEP"], a["GAP_OBS_DOSE"]) == (st, do)][0]["bins"][nm]
                num += p[nm] * b["n_on"]
                den += b["n_on"]
        outside[nm] = num / den
    nums = "; ".join(f"{nm} d {r['drop']:.3f} vs {r['target']:.3f} +/- {r['tolerance']:.3f}" for nm, r in rows.items())
    if fails:
        verdict = f"BUILT EXCEPT (answer-level check misses: {'; '.join(fails)})"
    else:
        verdict = f"LONG-GAP DROP BUILT (GAP_DROP_OBS step {st:g} dose {do:g}; answer-level check {nums}; " \
                  f"not-return contrast at most {worst:.3f})"
    res.update(passed=not fails, pooled_by_bin=rows, per_world=per, outside_derivation_pooled=outside,
               max_abs_not_return_contrast=worst, fails=fails, verdict=verdict)
    OUTF.write_text(json.dumps(res, indent=1, default=float))
    print(verdict)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--answer-drop", nargs=2, type=int, metavar=("SEED", "OBS2PL"))
    ap.add_argument("pairs", nargs="*", help="STEP:DOSE pairs for --answer-drop (default world.py's sizes)")
    ap.add_argument("--ident3", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.ident3:
        ident3()
    elif a.answer_drop:
        answer_drop(*a.answer_drop, [tuple(float(x) for x in p.split(":")) for p in a.pairs])
    elif a.check:
        check()
    else:
        ap.error("--ident3, --answer-drop or --check")


if __name__ == "__main__":
    main()
