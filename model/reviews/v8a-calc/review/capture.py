"""Reviewer capture for the v8a review (N = 500, seed 0, current model, no v8a code). Runs the harness
in-process with read-only hooks and saves what the review's offline checks need to cap.npz next to this
script. Its TAG=tmp-v8areview output JSON is deleted."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import contextlib, io, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[3]
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
os.environ["TAG"] = "tmp-v8areview"
sys.path.insert(0, str(HERE)); os.chdir(HERE)
import numpy as np
import patterns as P
import world as W

MAIN, G, ID, DAYS = {}, [], [], []
cap = {}
_build, _wb, _v5b = W.build, W.weekly_beliefs, P.v5b_patterns

def build(seed=0):
    w = _build(seed); MAIN.setdefault("w", w); return w

def weekly_beliefs(w):
    out = _wb(w)
    if w is MAIN.get("w"):
        G.append(W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy()); ID.append(w.ident[:, W.MATHS].copy()); DAYS.append(w.day)
    return out

def v5b(lg, w, pre, post):
    cap.update(pre=pre.copy(), post=post.copy(), cls=w.cls.copy(), climate=w.climate.copy())
    return _v5b(lg, w, pre, post)

W.build, W.weekly_beliefs, P.v5b_patterns = build, weekly_beliefs, v5b
sys.argv = ["patterns.py", "--seed", "0"]
with contextlib.redirect_stdout(io.StringIO()):
    P.main()
outp = Path("out", f"patterns-{P.VERSION}-seed0.json")
import json
stats = json.loads(outp.read_text())["stats"]; outp.unlink(missing_ok=True)
ref = json.loads(Path("out/patterns-v7k-ee-wt500-base-seed0.json").read_text())["stats"]
diff = [k for k in ref if k in stats and ref[k] != stats[k]]
print("reproduces wt500 base seed 0:", not diff, diff[:5])
print("P8", stats["P8_pre_post"], stats["P8_pre_gain"])
np.savez(Path(__file__).with_name("cap.npz"), G=np.array(G), ID=np.array(ID), days=np.array(DAYS), **cap)
