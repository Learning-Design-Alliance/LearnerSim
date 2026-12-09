"""README §22 run: arm contrasts (patterns.ld_practice, tf_tg, le_transfer) on one world at a school day, with each
setting's constants applied only for the harness call. The harness's draws are held: its rng state is restored after
each school day it runs, and reset to a fixed state before each test, so a difference between settings comes from the
learners' state, not from a shifted draw sequence. Usage: arm_check.py SEED N DAY. Development seeds only."""
import json, sys
from pathlib import Path
seed, n, day = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
M = str(Path(__file__).resolve().parents[3] / "model"); sys.path.insert(0, M)
import numpy as np
import world as W
import patterns as P
import consolidate as C
W.N_LEARNERS = n
w = W.build(seed)
while w.day < day:
    W.school_day(w)
SD, TS = W.school_day, W.test_score


def held_day(bw, extra=None):
    st = bw.rng.bit_generator.state
    SD(bw, extra)
    bw.rng.bit_generator.state = st


def fixed_test(bw, *a, **k):
    bw.rng = np.random.default_rng([seed, 2212])
    return TS(bw, *a, **k)


def run(ov, fn):
    old = {}
    for pair in filter(None, ov.split(",")):
        name, v = pair.split("=")
        old[name] = getattr(W, name)
        setattr(W, name, v if isinstance(old[name], str) else type(old[name])(v))
    W.school_day, W.test_score = held_day, fixed_test
    try:
        return fn(w)
    finally:
        W.school_day, W.test_score = SD, TS
        for name, v in old.items():
            setattr(W, name, v)


SETTINGS = {tag: ov for tag, (_, ov) in C.ABLATIONS.items()}
SETTINGS.update({"RE_C=0": "RE_C=0.0", "FAIL_LEARN=0": "FAIL_LEARN=0.0", "no_item_memory": "MEM_FAST=0.0,MEM_DUR=0.0",
                 "SPAN_INV=SPAN_CASE": f"SPAN_INV={W.SPAN_CASE}", "G_LESSON=0": "G_LESSON=0.0",
                 "no_fam+no_elim": "FAM_REC=0.0,USE_ELIM=0"})
KEYS = {"ld": (P.ld_practice, ("LD_high", "LD_low")), "tg": (P.tf_tg, ("TG_routine",)), "le": (P.le_transfer, ("LE_d",))}
out = {}
for h, (fn, keys) in KEYS.items():
    for tag, ov in SETTINGS.items():
        r = run(ov, fn)
        for k in keys:
            out.setdefault(k, {})[tag] = round(float(r[k]), 4)
print(json.dumps({"seed": seed, "n": n, "day": day, **out}))
