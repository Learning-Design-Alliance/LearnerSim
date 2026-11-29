# Independent review of the gated harm rule: mutants of my own, run against score._gated_cases() (score.py untouched;
# the mutant replaces score.judge_gated / score.gate_rule in this process only). Also: how stable the pooled carried
# list is when one batch is left out.
#     python3 traces/gated_review_mutants.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S

orig_judge, orig_gate = S.judge_gated, S.gate_rule


def batch_sd_judge(base, arm, pids, seeds, ref, **kw):
    """mutant: SDs from this batch's base (ddof 1), not the pooled reference."""
    ref2 = {**ref, "patterns": {}}
    for p, r in ref["patterns"].items():
        st = {}
        for nm, get, band in S._gate_stats(p, full=True):
            if nm in r["stats"]:
                try:
                    st[nm] = {**r["stats"][nm], "sd": float(np.std([get(base[s][0]) for s in seeds], ddof=1))}
                except KeyError:
                    pass
        ref2["patterns"][p] = {**r, "stats": st}
    return orig_judge(base, arm, pids, seeds, ref2, **kw)


def batch_carried_judge(base, arm, pids, seeds, ref, **kw):
    """mutant: carried from this batch's base (>= 3 of 5), not the pooled reference."""
    ref2 = {**ref, "patterns": {p: {**r, "carried": sum(base[s][1][p] for s in seeds) >= 3} for p, r in ref["patterns"].items()}}
    return orig_judge(base, arm, pids, seeds, ref2, **kw)


def prox_from_base(b, c, band, ref_sd, k=S.GATE_K, near_sd=S.GATE_NEAR_SD, **kw):
    """mutant: proximity measured from the batch base's mean, not the arm's."""
    out = orig_gate(b, c, band, ref_sd, k, near_sd, **kw)
    mb = float(np.mean(b))
    return [(e, sh, sg * (e - mb) / ref_sd, bool(sh > k and sg * (e - mb) / ref_sd <= near_sd))
            for (e, sh, _, _), sg in zip(out, [(-1 if e == band[0] else 1) for e, *_ in out])]


def first_stat_only(base, arm, pids, seeds, ref, **kw):
    """mutant: only each pattern's first gate statistic."""
    ref2 = {**ref, "patterns": {p: {**r, "stats": dict(list(r["stats"].items())[:1])} for p, r in ref["patterns"].items()}}
    return orig_judge(base, arm, pids, seeds, ref2, **kw)


for name, attr, fn in (("SD from the batch base", "judge_gated", batch_sd_judge),
                       ("carried from the batch base", "judge_gated", batch_carried_judge),
                       ("proximity from the base mean", "gate_rule", prox_from_base),
                       ("first gate statistic only", "judge_gated", first_stat_only)):
    setattr(S, attr, fn)
    try:
        f = S._gated_cases()
    finally:
        S.judge_gated, S.gate_rule = orig_judge, orig_gate
    print(f"mutant {name}: {'caught: ' + f[0] if f else 'NOT CAUGHT'}")

# carried-list stability: leave one batch out (20 seeds) and leave two out (15 seeds)
import itertools
import harm_rule_gated_null as G
B = [list(range(32 + 5 * i, 37 + 5 * i)) for i in range(5)]
for drop in (1, 2):
    cnt = {}
    combos = list(itertools.combinations(range(5), drop))
    for c in combos:
        seeds = [s for i in range(5) if i not in c for s in B[i]]
        r = S.reference_from({s: G.P[s] for s in seeds}, {"x": seeds})
        for p in ("AT5", "N2", "LC", "G3", "G2", "IL3", "NW-i", "PH"):
            cnt[p] = cnt.get(p, 0) + r["patterns"][p]["carried"]
    print(f"leave {drop} batch(es) out ({len(combos)} references): carried in " + ", ".join(f"{p} {v}/{len(combos)}" for p, v in cnt.items()))
# per-batch rule (>= 3 of 5) on each real batch, and the binomial chance at the pooled rate
from math import comb
for p in ("AT5", "N2", "LC"):
    per = [sum(G.P[s][1][p] for s in b) for b in B]
    q = sum(G.P[s][1][p] for s in G.SEEDS) / 25
    pc = sum(comb(5, k) * q ** k * (1 - q) ** (5 - k) for k in range(3, 6))
    print(f"{p}: passes per batch {per}; P(batch carries | pooled rate {q:.2f}) = {pc:.2f}")
