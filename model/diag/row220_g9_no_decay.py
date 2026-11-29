"""
Fix-queue row 220: does NO_DECAY (the no_forgetting arm) stop every forgetting path when G9 is on?
DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the pass rule; it was committed before any run.

THE QUESTION. NO_DECAY returns from decay_to before `_g9_decay`, but G9's per-event rule (`_G9_FORMS[G9]['event']`)
might set retrievability from elapsed time at the next study or attempt, so forgetting could come back at the next
event, which H4's SIG readout (forget_drop, forget_test: a gap with no events) cannot see. Reading the code first:
F1 (`_g9_f1_event`, the only G9 form defined) returns ret = 1 for every event and adds storage from R (expected
correctness, or G9_F1_RBAR x ret under RTRACE), with no elapsed-time term; time enters only through `_g9_f1_ret`, which
only `_g9_decay` calls. The prediction is therefore that NO_DECAY stops G9's forgetting entirely.

CONFIGS: Vbc (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True) and Vbc + G9_R102 1 (the release base); each with NO_DECAY
0 and 1. Seeds 0 and 1 (spent). The world is run to school day 100 (cal = calendar(100)).

READOUTS (each on branches of the same world, so no draw differs):
  DROP   forget_drop as H4: decay_to(cal + 60), mean change of theta / limit over practised components.
  TEST   forget_test as H4: maths test_score (form 9301) after decay_to(cal + 61) minus after decay_to(cal + 1).
  EVENT  (new: the path the SIG readout cannot see) branch A decay_to(cal + 61), branch B decay_to(cal + 1); then on
         both the same restudy of maths component 0 for every learner, then the same 4 attempts' worth of restudy of
         components 1-3; EVENT = mean over learners and maths components of theta_A - theta_B after the events.

PASS RULE (fixed here, before any run):
  FLOOR. With NO_DECAY 0, on every config and seed, DROP < 0 and EVENT != 0 (the readouts see forgetting). Else the
     check is blind: stop, NOT READ.
  P. With NO_DECAY 1, on every config and seed, DROP, TEST and EVENT are each exactly 0.0. PASS: no_forgetting is
     clean with G9 on, and restriction (read only on a G9-off base) lifts. FAIL: report the nonzero readout and
     gate G9's event time term under NO_DECAY (a separate change with its own rule).

    python3 diag/row220_g9_no_decay.py      # writes out/row220-g9-no-decay/result.json
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

WM = Path(__file__).resolve().parents[1]
OUT = WM / "out" / "row220-g9-no-decay"
CONFIGS = {"Vbc": "G9=1,G9_F1_SESS=4,G9_F1_RTRACE=True", "Vbc_R102": "G9=1,G9_F1_SESS=4,G9_F1_RTRACE=True,G9_R102=1"}
SEEDS = (0, 1)


def one(seed: int) -> dict:
    import numpy as np
    sys.path.insert(0, str(WM))
    import world as W
    w = W.build(seed)
    while w.day < 100:
        W.school_day(w)
    cal = W.calendar(w.day)
    used = w.last_prac >= 0
    b = W.branch(w); f0 = b.theta / b.limit()
    W.decay_to(b, cal + 60)
    drop = float((b.theta / b.limit() - f0)[used].mean())
    b1, b2 = W.branch(w), W.branch(w)
    W.decay_to(b1, cal + 1); W.decay_to(b2, cal + 61)
    test = float(W.test_score(b2, W.MATHS, form=9301).mean() - W.test_score(b1, W.MATHS, form=9301).mean())
    A, B = W.branch(w), W.branch(w)
    W.decay_to(A, cal + 61); W.decay_to(B, cal + 1)
    idx = np.arange(W.N_LEARNERS)
    ks = [W.comp(W.MATHS, q) for q in range(4)]
    for x in (A, B):
        W.restudy(x, idx, ks[0])
        for k in ks[1:]:
            for _ in range(4):
                W.restudy(x, idx, k)
    mc = [W.comp(W.MATHS, q) for q in range(8)]
    event = float((A.theta[:, mc] - B.theta[:, mc]).mean())
    return {"DROP": drop, "TEST": test, "EVENT": event, "G9": W.G9, "NO_DECAY": W.NO_DECAY, "G9_R102": W.G9_R102}


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--one":
        print(json.dumps(one(int(sys.argv[2])))); return
    res = {}
    for cname, ov in CONFIGS.items():
        for nd in (0, 1):
            for s in SEEDS:
                env = dict(os.environ, OVERRIDE=f"{ov},NO_DECAY={nd}")
                r = subprocess.run([sys.executable, __file__, "--one", str(s)], env=env, cwd=WM, capture_output=True,
                                   text=True, check=True)
                res[f"{cname}|NO_DECAY={nd}|s{s}"] = json.loads(r.stdout.strip().splitlines()[-1])
                print(cname, nd, s, res[f"{cname}|NO_DECAY={nd}|s{s}"], flush=True)
    floor = all(v["DROP"] < 0 and v["EVENT"] != 0 for k, v in res.items() if "NO_DECAY=0" in k)
    p = all(v["DROP"] == 0.0 and v["TEST"] == 0.0 and v["EVENT"] == 0.0 for k, v in res.items() if "NO_DECAY=1" in k)
    verdict = "NOT READ (floor)" if not floor else ("PASS" if p else "FAIL")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps({"runs": res, "floor": floor, "P": p, "verdict": verdict}, indent=1))
    print(verdict)


if __name__ == "__main__":
    main()
