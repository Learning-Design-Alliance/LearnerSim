"""README §21 run: P9_testing (patterns.p9_testing) on one world at school day 330, with each ablation's constants set
only for the call (the world's history is the release base's, so only the harness's own path can differ).
Usage: p9_check.py SEED N [hold]. With hold, the rng state the harness draws from is restored after each of its five
school days, so its final draws are the same under every setting and only a real path can differ. Development seeds
only."""
import json, sys
from pathlib import Path
seed, n = int(sys.argv[1]), int(sys.argv[2])
HOLD = len(sys.argv) > 3 and sys.argv[3] == "hold"  # hold: the harness's rng state is kept across the school days
M = str(Path(__file__).resolve().parents[3] / "model"); sys.path.insert(0, M)
import numpy as np
import world as W
import patterns as P
import consolidate as C
W.N_LEARNERS = n
w = W.build(seed)
while w.day < 330:
    W.school_day(w)
P.W = W
def run(ov):
    old = {}
    for pair in filter(None, ov.split(",")):
        k, v = pair.split("=")
        old[k] = getattr(W, k)
        setattr(W, k, type(old[k])(v) if not isinstance(old[k], bool) else v in ("1", "True"))
    try:
        b = W.branch(w)
        orig = W.school_day

        def held(bw, extra=None):  # the five school days run, but leave the harness's own draws where they were
            st = bw.rng.bit_generator.state
            orig(bw, extra)
            bw.rng.bit_generator.state = st
        W.school_day = held if HOLD else orig
        try:
            return P.p9_testing(b)
        finally:
            W.school_day = orig
    finally:
        for k, v in old.items():
            setattr(W, k, v)
out = {}
for tag, (_, ov) in C.ABLATIONS.items():
    out[tag] = run(ov)["P9_testing"]
for tag, ov in {"item_memory:FACT_G_STAB_half": f"FACT_G_STAB={W.FACT_G_STAB / 2}", "item_memory:R_EFF_0": "R_EFF=0.0",
                "item_memory:no_item_memory": "MEM_FAST=0.0,MEM_DUR=0.0"}.items():
    out[tag] = run(ov)["P9_testing"]
print(json.dumps({"seed": seed, "n": n, "P9_testing": out}, indent=0))
