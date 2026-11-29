# V8E_r_value_pre single-knob screen on the c2 + GAME_HARD 2 + GAME_BASE -6.25 arm (spent seeds 0-4; exploration, not
# counted; traces/value_pre_trace.md). Arms from a working note not in this repository vpre. Harm: the gated rule
# (score.judge_gated, pooled reference out/harm-reference.json), each arm against the reference c2 run
# (r7psi0-ca0.30-bi0.40) as the gbase-refit read did, and against the gb-6.25 arm the knobs were applied to.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
REF = S.load_harm_reference(S.HARM_REFERENCE)
ref = S.load("r7psi0-ca0.30-bi0.40", seeds)
gb = S.load("c2-gh2-gb-6.25", seeds)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
arms = [("reference c2", "r7psi0-ca0.30-bi0.40"), ("c2 gb-6.25", "c2-gh2-gb-6.25"), ("gb-6.25 + c_A .27", "c2-gb625-ca0.27"),
        ("gb-6.25 + c_A .25", "c2-gb625-ca0.25"), ("gb-6.25 + w_T .50", "c2-gb625-wt0.50")]
KEYS = ["V8E_r_value_pre", "V8E_ach_to_value", "G2_partial", "G2_share", "V8E_r_effort_pre", "V8E_r_value_beta"]
for name, tag in arms:
    try:
        a = S.load(tag, seeds)
    except Exception as e:
        print(name, "missing", e); continue
    m = {k: np.mean([a[s][0][k] for s in seeds]) for k in KEYS}
    sd = np.std([a[s][0]["V8E_r_value_pre"] for s in seeds], ddof=1)
    cal_out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= np.mean([a[s][0][k] for s in seeds]) <= b[1]]
    h_ref = S.harmed_of(S.judge(ref, a, pids, seeds, mode="gated", ref=REF)) if tag != arms[0][1] else []
    h_gb = S.harmed_of(S.judge(gb, a, pids, seeds, mode="gated", ref=REF)) if tag not in (arms[0][1], arms[1][1]) else []
    print(f"{name}: " + "; ".join(f"{k} {v:+.3f}" for k, v in m.items()) + f" (r_value_pre seed SD {sd:.3f});"
          f" G2 pass {sum(a[s][1]['G2'] for s in seeds)}/5; calibration out {cal_out or 'none'};"
          f" harmed vs ref {h_ref or 'none'}; harmed vs gb-6.25 {h_gb or 'none'}")
