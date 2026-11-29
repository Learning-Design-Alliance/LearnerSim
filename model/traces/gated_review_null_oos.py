# Independent review of the gated harm rule implementation (reviews/2026-11-03-gated-harm-implementation-review.md).
# Existing outputs only (counted base seeds 32-56), no model run, nothing written. Uses score.py's own functions
# (reference_from, judge_gated, judge) and the review's paired mix (traces/harm_rule_gated_null.mix).
#  (1) where the count-fallback patterns' pass conditions sit on the pooled base (could they be gated?)
#  (2) the paired null out of sample: reference built WITHOUT the batches the draw uses
#        L2BO: reference from 15 seeds (3 batches); base = a 4th batch, independent seeds = a 5th
#        LOBO: reference from 20 seeds; base = the held-out batch, independent seeds drawn from the other 20
#      at CARRIED_SHARE .60 (as built), .50 (AT5, N2 carried) and .44 (LC too)
#  (3) H-match false alarm (two matched arms, no effect anywhere): outcome match and shift-gated match, harm by
#      section10 vs gated, both sides by the same rule
#     python3 traces/gated_review_null_oos.py [N]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import harm_rule_gated_null as G
import score as S
P, SEEDS, mix = G.P, G.SEEDS, G.mix
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
rng = np.random.default_rng(1103)
G.rng = rng
BATCHES = [list(range(32 + 5 * i, 37 + 5 * i)) for i in range(5)]
pids = G.pids

# (1) fallback conditions
print("(1) count-fallback pass conditions on the pooled base (mean, SD, distance to edge 0 in SD)")
conds = {"B2r": {"B2r_teacher>0": lambda r: r["B2r_teacher"], "B2r_peer>0": lambda r: r["B2r_peer"],
                 "teacher-peer>=0": lambda r: r["B2r_teacher"] - r["B2r_peer"]},
         "PS4": {"-PS4_helpless>0": lambda r: -r["PS4_helpless"], "other-helpless>0": lambda r: r["PS4_other"] - r["PS4_helpless"]},
         "NW-h": {"wicked_early>0": lambda r: r["NWh_wicked_early"], "-wicked_late>0": lambda r: -r["NWh_wicked_late"],
                  "flat_late-wicked_late/2>0": lambda r: r["NWh_flat_late"] - r["NWh_wicked_late"] / 2},
         "P11": {"-between*within>0": lambda r: -np.sign(r["P11_between"]) * np.sign(r["P11_within"]),
                 "|ratio|-3>=0": lambda r: abs(r["P11_ratio"]) - 3},
         "EE3": {"correct-popular>0": lambda r: r["EE3_correct"] - r["EE3_popular"], "popular-other>0": lambda r: r["EE3_popular"] - r["EE3_other"]}}
for p, cs in conds.items():
    out = []
    for nm, f in cs.items():
        try:
            v = np.array([f(P[s][0]) for s in SEEDS], float)
        except KeyError as e:
            out.append(f"{nm}: missing {e}"); continue
        sd = v.std(ddof=1)
        out.append(f"{nm}: {v.mean():+.3g} sd {sd:.3g} -> {v.mean() / sd if sd else float('inf'):.1f} SD" + (f" (min {v.min():+.3g})"))
    print(f"  {p} ({sum(P[s][1][p] for s in SEEDS)}/25): " + "; ".join(out))


def ref_from(seeds, share):
    old = S.CARRIED_SHARE
    S.CARRIED_SHARE = share
    try:
        return S.reference_from({s: P[s] for s in seeds}, {"r": list(seeds)})
    finally:
        S.CARRIED_SHARE = old


def credited(rec):
    return [p for p, r in rec.items() if r["carried"] and r.get("harmed") and p not in S.NOT_CREDITED]


def null(rho, scheme, share, n):
    hits, by = 0, {}
    cache = {}
    for _ in range(n):
        if scheme == "in-sample":
            idx = list(rng.permutation(SEEDS)); bs, us = idx[:5], idx[5:10]; key = ("all",)
            rs = SEEDS
        elif scheme == "LOBO":
            i = rng.integers(5); bs = BATCHES[i]; rs = [s for s in SEEDS if s not in bs]
            us = list(rng.choice(rs, 5, replace=False)); key = (i,)
        else:  # L2BO
            i, j = rng.choice(5, 2, replace=False); bs = BATCHES[i]; us = list(rng.permutation(BATCHES[j]))
            rs = [s for s in SEEDS if s not in bs and s not in BATCHES[j]]; key = (i, j)
        if key not in cache:
            cache[key] = ref_from(rs, share)
        ref = cache[key]
        bd = {k: P[s] for k, s in enumerate(bs)}
        cd = dict(enumerate(mix(bs, us, rho)))
        h = credited(S.judge_gated(bd, cd, pids, list(range(5)), ref))
        hits += bool(h)
        for p in h:
            by[p] = by.get(p, 0) + 1
    return hits / n, {p: round(v / n, 3) for p, v in sorted(by.items(), key=lambda t: -t[1])[:5]}


print(f"\n(2) paired null, P(any credited harm), {N} draws")
for share in (0.6, 0.5, 0.44):
    r = ref_from(SEEDS, share)
    print(f"  CARRIED_SHARE {share}: pooled carried adds {[p for p in ('AT5', 'N2', 'LC') if r['patterns'][p]['carried']]}")
    for rho in (0.0, 0.66, 0.8):
        row = []
        for sch in ("in-sample", "LOBO", "L2BO"):
            a, by = null(rho, sch, share, N)
            row.append(f"{sch} {a:.3f} {by or ''}")
        print(f"    rho {rho:.2f}: " + " | ".join(row))

# (3) H-match false alarm: base b, candidate c = mix(b), two matched arms each = mix(b) independently at the same rho
# (an arm tracks the base like the candidate; arm-candidate correlation then ~rho^2, below the observed .76-.80, so
# this is an upper bound on the false alarm). Section10 carried from the drawn base; gated from the pooled reference.
print(f"\n(3) H-match false alarm (two matched arms, nothing differs), {N // 2} draws, rho .66 (and .8)")
REF = S.load_harm_reference(S.HARM_REFERENCE)
for rho in (0.66, 0.8):
    res = {}
    for _ in range(N // 2):
        idx = list(rng.permutation(SEEDS)); bs = idx[:5]; rest = idx[5:]
        bd = {k: P[s] for k, s in enumerate(bs)}
        cd = dict(enumerate(mix(bs, list(rng.choice(rest, 5, replace=False)), rho)))
        arms = [dict(enumerate(mix(bs, list(rng.choice(rest, 5, replace=False)), rho))) for _ in range(2)]
        sd5 = list(range(5))
        for mode in ("section10", "gated"):
            car = S.carried(bd, sd5) if mode == "section10" else [p for p in REF["carried"] if p in bd[0][1]]
            hc = S.harmed_of(S.judge(bd, cd, car, sd5, mode=mode, ref=REF))
            ha = [S.harmed_of(S.judge(bd, a, car, sd5, mode=mode, ref=REF)) for a in arms]
            out_fail = any(bool(h) != bool(hc) for h in ha)
            sg_fail = any(not S.match_shift_gated(bd, cd, a, set(hc), set(h), sd5, 2.0)[0] for a, h in zip(arms, ha))
            for nm, f in ((f"{mode}/outcome", out_fail), (f"{mode}/shift-gated", sg_fail), (f"{mode}/cand harmed", bool(hc))):
                res[nm] = res.get(nm, 0) + f
    print(f"  rho {rho}: " + "; ".join(f"{k} {v / (N // 2):.3f}" for k, v in res.items()))
