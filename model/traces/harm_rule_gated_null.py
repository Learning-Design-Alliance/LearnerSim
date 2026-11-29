# Gated harm rule as implemented in score.py (harm_mode "gated"): the harm-rule review's paired null and power
# (traces/harm_rule_review3.py, (b) and (b')) re-run with the implemented rule, and the gated verdicts of the past
# candidates r5, r6, r7, c1, c2 (information only; their verdicts stand, and no RESULT file is written).
# Existing outputs only (counted seeds 32-56), no model run.
#
# The rule as implemented differs from the review's simulation in what the review asked to be fixed: carried list,
# edge-sitting status and base SDs come from the pooled reference (out/harm-reference.json, all 25 base seeds) rather than
# the five drawn base seeds; G2_heavy, IL3's ordering and the other statistics a pass rule reads are gated. Column
# "batch ref" re-runs the same rule with the reference built from the five drawn base seeds (carried >= 3 of 5, their SD),
# the review's arrangement, so the two effects can be told apart.
#
# Caveat: the pooled reference is built from the same 25 seeds the null resamples (in-sample); a registration's own
# seeds will be fresh.
#
#     python3 traces/harm_rule_gated_null.py [N]
import dataclasses
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harm_rule_review2 import P, SEEDS, RULE, PLANT, pids  # noqa: E402  (data and helpers only; the 25 pooled base seeds)
import numpy as np  # noqa: E402
import score as S  # noqa: E402

rng = np.random.default_rng(20261104)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
REF = S.load_harm_reference(S.HARM_REFERENCE)
assert REF["seeds"] == SEEDS, "reference not built from the 25 counted base seeds"
# the stored reference equals one rebuilt from the same runs
_re = S.reference_from(P, S.HARM_REFERENCE_TAGS)
assert {p: (r["carried"], {k: round(v["sd"], 12) for k, v in r["stats"].items()}) for p, r in _re["patterns"].items()} == \
       {p: (r["carried"], {k: round(v["sd"], 12) for k, v in r["stats"].items()}) for p, r in REF["patterns"].items()}
ALLKEYS = [k for k in P[52][0] if isinstance(P[52][0][k], (int, float)) and all(isinstance(P[s][0].get(k), (int, float)) for s in SEEDS)]
MU = {k: float(np.mean([P[s][0][k] for s in SEEDS])) for k in ALLKEYS}
SDB = {k: float(np.std([P[s][0][k] for s in SEEDS], ddof=1)) for k, _ in PLANT.values()}


def mix(bs, us, rho, plant_pid=None, d=0.0):
    """As harm_rule_review3.mix: candidate seed = rho x its base seed's deviation + sqrt(1 - rho^2) x an independent
    seed's (every statistic, one mix), a planted shift of d pooled base SDs toward the edge; passes recomputed for the
    review's fragile patterns, the independent seed's verdicts elsewhere."""
    out = []
    for b, u in zip(bs, us):
        st = dict(P[u][0])
        for k in ALLKEYS:
            st[k] = MU[k] + rho * (P[b][0][k] - MU[k]) + np.sqrt(1 - rho ** 2) * (P[u][0][k] - MU[k])
        if plant_pid:
            key, sg = PLANT[plant_pid]
            st[key] += sg * d * SDB[key]
        ps = dict(P[u][1])
        for p in RULE:
            ps[p] = bool(RULE[p](st))
        out.append((st, ps))
    return out


def trial(rho, plant_pid=None, d=0.0, pid_list=None, ref=REF):
    idx = list(rng.permutation(SEEDS))
    bs, us = idx[:5], idx[5:10]
    bd = {i: P[s] for i, s in enumerate(bs)}
    cd = dict(enumerate(mix(bs, us, rho, plant_pid, d)))
    seeds = list(range(5))
    pl = pid_list or pids
    rec = S.judge_gated(bd, cd, pl, seeds, ref)
    rec_b = S.judge_gated(bd, cd, pl, seeds, S.reference_from(bd, {"drawn": bs}))  # the review's arrangement
    return rec, rec_b, bd


def credited_harmed(rec):
    return [p for p, r in rec.items() if r["carried"] and r.get("harmed") and p not in S.NOT_CREDITED]


if __name__ == "__main__":
    print(f"Gated harm rule (score.judge_gated, k {S.GATE_K:g}, proximity {S.GATE_NEAR_SD:g} SD), pooled reference "
          f"{S.HARM_REFERENCE} ({len(REF['seeds'])} seeds)")
    print(f"  carried (credited): {', '.join(REF['carried_credited'])}")
    print(f"  not carried on the pooled base (< {S.CARRIED_SHARE:.0%}): "
          + ", ".join(f"{p} {REF['patterns'][p]['passes']}/25" for p in ("AT5", "LC", "N2") if p in REF["patterns"]))
    print(f"  count fallback (carried, no gate statistic): {', '.join(REF['ungateable_carried'])}")

    print(f"\n(b) Paired null ({N} draws of 5 base + 5 independent seeds): P(any credited carried pattern harmed)")
    print("    rho    pooled ref (implemented)   batch ref (review's arrangement)   alarms by pattern (pooled ref)")
    for rho in (0.0, 0.5, 0.66, 0.8):
        a = b = 0
        by = {}
        for _ in range(N):
            rec, rec_b, _ = trial(rho)
            h = credited_harmed(rec)
            a += bool(h)
            b += bool(credited_harmed(rec_b))
            for p in h:
                by[p] = by.get(p, 0) + 1
        top = ", ".join(f"{p} {v / N:.3f}" for p, v in sorted(by.items(), key=lambda t: -t[1])[:6])
        print(f"    {rho:.2f}   {a / N:.3f}                      {b / N:.3f}                              {top or '-'}")

    print("\n(b') Paired power at rho .66: P(harmed), the planted pattern only, shift d pooled base SDs toward its edge")
    print("     'as built': the reference's carried list (a pattern it does not carry is never judged);")
    print("     'if carried': the same rule with the pattern forced carried; 'batch ref | batch carries': the review's")
    print("     arrangement, conditioned like the review on the drawn base carrying it (>= 3 of 5).")
    M = max(N // 5, 200)
    for pid in ("AT5", "LC", "G2", "NW-i"):
        forced = dict(REF, patterns={**REF["patterns"], pid: {**REF["patterns"][pid], "carried": True}})
        row = []
        for d in (1, 2, 3):
            built = forc = nb = hb = 0
            for _ in range(M):
                rec, rec_b, bd = trial(0.66, pid, d, [pid])
                built += bool(rec[pid].get("harmed"))
                if rec_b[pid]["carried"]:
                    nb += 1
                    hb += bool(rec_b[pid]["harmed"])
            for _ in range(M):
                rec, _, _ = trial(0.66, pid, d, [pid], ref=forced)
                forc += bool(rec[pid]["harmed"])
            row.append(f"{d} SD: as built {built / M:.2f}, if carried {forc / M:.2f}, batch ref {hb / max(nb, 1):.2f}")
        print(f"  {pid:5s} (pooled {REF['patterns'][pid]['passes']}/25, carried {REF['patterns'][pid]['carried']}) " + " | ".join(row))

    print("\n(a) Past candidates under the gated rule (information only; their verdicts stand; nothing written)")
    for mod, tag in (("score_v8f_r5", "r5"), ("score_v8f_r6", "r6"), ("score_v8f_r7", "r7"), ("score_v8g_c1", "c1"), ("score_v8g_c2", "c2")):
        spec = importlib.import_module(mod).SPEC
        _, old = S.run(spec, standard=False, write=False)
        _, new = S.run(dataclasses.replace(spec, harm_mode="gated", harm_reference=S.HARM_REFERENCE), standard=False, write=False)
        gates = {p: max((g for g in r.get("gates", [])), key=lambda g: g["shift"], default=None)
                 for p, r in new["harm"][spec.candidate].items() if r["carried"]}
        big = ", ".join(f"{p} {g['key']} {g['shift']:+.1f} SD (ends {g['distance_sd']:+.1f} SD from edge)"
                        for p, g in sorted(gates.items(), key=lambda t: -(t[1]["shift"] if t[1] else -9)) if g and g["shift"] > 1.5)
        print(f"  {tag}: {spec.harm_mode} harmed {old['harmed'] or 'none'} -> gated harmed {new['harmed'] or 'none'}; "
              f"arms harmed (gated): {({a: S.harmed_of(r) for a, r in new['harm'].items() if a != spec.candidate}) or '-'}")
        print(f"      gated standing verdict: {new['verdict'][:70]}{'...' if len(new['verdict']) > 70 else ''} "
              f"(was {old['verdict'][:40]}{'...' if len(old['verdict']) > 40 else ''})")
        print(f"      shifts > 1.5 SD toward an edge: {big or 'none'}")
