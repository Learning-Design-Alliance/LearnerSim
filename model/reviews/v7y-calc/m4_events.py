"""M4 harness review: run the base model in-process (TAG tmp-, out file deleted) and save each year-2 peer help
event (helper, asker, day) plus the friendship union, for scoring candidate nomination rules (m4_rules.py)."""
import os, sys
os.environ["TAG"] = "tmp-m4h"
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WM = str(layout.MODEL)
sys.path.insert(0, WM); os.chdir(WM)
import numpy as np
import world as W
import patterns as P

seed, dest = int(sys.argv[1]), sys.argv[2]
MAIN, DAYLEN = {}, []
_build, _day = W.build, W.school_day
def build(s, *a, **k):
    w = _build(s, *a, **k); MAIN.setdefault("w", w); return w
def school_day(w, *a, **k):
    if w is MAIN.get("w"):
        DAYLEN.append(len(w.help_edges))  # events chunks present before this main-world day
    return _day(w, *a, **k)
W.build, W.school_day = build, school_day

_nom = P.m4_nominations
def nom(w, q=None):
    r = _nom(w, q)
    chunks = [e for e in w.help_edges]
    # day of each chunk: the last main-world day whose start count is <= chunk index (after the final reset)
    starts = np.array(DAYLEN); k = len(starts) - 1
    while k > 0 and starts[k - 1] <= starts[k]: k -= 1  # last monotone run = year 2 log
    st = starts[k:]
    day = np.searchsorted(st, np.arange(len(chunks)), side="right") - 1
    ev = np.concatenate([np.column_stack([c, np.full(len(c), day[i])]) for i, c in enumerate(chunks) if len(c)])
    ev = ev[ev[:, 0] != ev[:, 1]]
    fr = w.friends.copy()
    np.savez(dest, ev=ev, cls=w.cls, friends=fr, q_fit=r["M4N_q_fit"], recip=r["M4N_reciprocity"],
             sd=r["M4N_named_sd"], none=r["M4N_named_none"], null=r["M4N_null_reciprocity"])
    return r
P.m4_nominations = nom
sys.argv = ["patterns.py", "--seed", str(seed)]
try:
    P.main()
finally:
    f = os.path.join(WM, "out", f"patterns-{P.VERSION}-seed{seed}.json")
    if os.path.exists(f): os.remove(f)
