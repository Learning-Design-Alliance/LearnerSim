# IL3's staged rig check (item il3-null; rule, priors and verdict strings in README.md, section "IL3: the
# staged within-position split", committed before any run). Spent seeds 0-4 only; nothing is counted and nothing is
# credited. Truncated runs reuse traces/il3_harness_fix.py's driver unchanged (its install() and run(); the IL keys it
# stores are extended by the three IL3q_* keys); full runs are plain patterns.py.
#   IL3_NULL=off|inert OVERRIDE=<flags incl. patterns.HARNESS_IL3Q=1> TAG=<tag> python3 traces/il3_rig3.py --seed S
#   python3 il3_credit.py --rig      # the report (reads traces/il3_rig3/ and traces/il3_harness_fix/)
import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "traces"))
import il3_harness_fix as H  # noqa: E402

STORE = HERE / "traces" / "il3_rig3"
OLD = HERE / "traces" / "il3_harness_fix"
KEYS = ["IL3q_high", "IL3q_low", "IL3q_D"]
SEEDS = range(5)
FRAGILE = {"ES1_by_third", "ES1_gap_thirds"}  # rent.py's self-check list: printed if they differ, never decisive


def same(x, y):
    return x == y or (isinstance(x, float) and isinstance(y, float) and x != x and y != y)


def rec(name):
    return json.loads((STORE / name).read_text())


def report():
    sys.path.insert(0, str(HERE))
    import il3_credit as IC
    ok = {}
    # R1: code check on the full runs (same machine, same seed, flag off vs on)
    off = rec("full-off-seed0.json")
    on = rec("full-on-seed0.json")
    so, sn = off["stats"], on["stats"]
    extra = sorted(set(sn) - set(so))
    missing = sorted(set(so) - set(sn))
    diff = [k for k in so if k in sn and not same(so[k], sn[k])]
    top = [k for k in off if k not in ("stats", "seconds", "version") and off[k] != on.get(k)]
    r1 = extra == sorted(KEYS) and not missing and not [k for k in diff if k not in FRAGILE] and not top \
        and all(math.isfinite(sn[k]) for k in KEYS)
    print(f"R1 code check (full runs, seed 0): {len(so)} keys off; on adds {extra}; missing {missing}; "
          f"{len(diff)} differ {diff[:8]}; top-level fields differing {top}: {'PASS' if r1 else 'FAIL'}")
    tr0 = rec("off-b-seed0.json")["stats"]
    r1b = all(same(sn[k], tr0[k]) for k in KEYS)
    print(f"R1b full-run IL3q keys equal the truncated run's on seed 0: {r1b}")
    ok["R1"] = r1 and r1b
    # R2: the coded statistic reproduces the screen
    r2 = True
    for mode, oldmode in (("off-b", "off"), ("inert-b", "inert")):
        for s in SEEDS:
            r = rec(f"{mode}-seed{s}.json")
            st = r["stats"]
            o = json.loads((OLD / f"il3fix-{oldmode}-seed{s}.json").read_text())
            il_same = all(same(st[k], o["stats"][k]) for k in H.IL_KEYS if k not in KEYS)
            dump_same = r["per_comp_d1"] == o["per_comp_d1"] and r["sim_true"] == o["sim_true"] and r["a"] == o["a"]
            vals = []
            for src in (r, o):
                import numpy as np
                a = np.array(src["a"], bool)
                pc = src["per_comp_d1"]
                keys = sorted(int(k) for k in pc)
                Y = np.column_stack([np.array(pc[str(k)], float) for k in keys])
                cs = H.comp_sims(np.array(src["sim_true"], float), keys)
                h, lo = H.split_within_q(cs)
                vals.append((H.grp(Y, a, h), H.grp(Y, a, lo)))
            coded = (st["IL3q_high"], st["IL3q_low"])
            rep = all(same(c, v) for c, v in zip(coded, vals[0])) and vals[0] == vals[1]
            this = il_same and dump_same and rep and same(st["IL3q_D"], st["IL3q_high"] - st["IL3q_low"])
            r2 &= this
            print(f"R2 {mode} seed {s}: IL keys = screen {il_same}; dump = screen {dump_same}; coded = recomputed "
                  f"{rep}; IL3q_D {st['IL3q_D']:+.4f} (screen {vals[1][0] - vals[1][1]:+.4f})")
    print(f"R2 reproduction: {'PASS' if r2 else 'FAIL'}")
    ok["R2"] = r2
    # R3: on the base and on the inert null (spent seeds: counterfactual only)
    base = [rec(f"off-b-seed{s}.json")["stats"]["IL3q_D"] for s in SEEDS]
    null = [rec(f"inert-b-seed{s}.json")["stats"]["IL3q_D"] for s in SEEDS]
    lb, nb = IC.verdict(base, list(SEEDS)), IC.verdict(null, list(SEEDS))
    print(f"R3 base (ov1b-base + HARNESS_IL3Q): {lb[0]}")
    print(f"R3 inert null:                      {nb[0]}")
    ok["R3b"] = bool(lb[1]) and lb[1]["mean"] > IC.THRESHOLD
    ok["R3n"] = bool(nb[1]) and nb[1]["mean"] <= IC.THRESHOLD
    # R4: the bundle candidate's arm, reported only
    try:
        pf = [rec(f"off-pf2-seed{s}.json")["stats"]["IL3q_D"] for s in SEEDS]
        print(f"R4 pf2 arm (reported, decides nothing): {IC.verdict(pf, list(SEEDS))[0]}; per seed "
              + ", ".join(f"{x:+.3f}" for x in pf))
    except FileNotFoundError as e:
        print(f"R4 pf2 arm: not run ({e.filename})")
    print(json.dumps(ok))
    if not ok["R1"]:
        v = "HARNESS_IL3Q CODE CHECK FAILED: not staged; the code is fixed and the check re-run."
    elif not ok["R2"]:
        v = "HARNESS_IL3Q DOES NOT REPRODUCE THE SCREEN: not staged; the code or the driver is wrong."
    elif not ok["R3n"]:
        v = ("RULE PASSES THE INERT NULL ON SPENT SEEDS: the rule does not separate here; not staged; "
             "back to David (rule structure).")
    elif not ok["R3b"]:
        v = ("BASE BELOW ON SPENT SEEDS: HARNESS_IL3Q staged as a harness; IL3 is expected to fail its "
             "counted test; reported.")
    else:
        v = ("IL3 STAGED (rig 3, spent seeds 0-4): HARNESS_IL3Q reproduces the screened within-position split "
             "exactly, moves no other statistic, the base clears +.04 and the inert null does not. Not "
             "credited: credit only from a reviewed registration on unspent seeds.")
    print(f"VERDICT: {v}")


if __name__ == "__main__":
    if "--seed" not in sys.argv:
        raise SystemExit("usage: ... python3 traces/il3_rig3.py --seed S  (report: python3 il3_credit.py --rig)")
    seed = int(sys.argv[sys.argv.index("--seed") + 1])
    H.IL_KEYS = H.IL_KEYS + KEYS  # run() stores these keys from the dumped stats
    H.run(os.environ["IL3_NULL"], seed)
