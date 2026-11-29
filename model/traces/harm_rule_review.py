# Harm-rule review (2026-11-04), part 1: per-pattern base pass rates over the 25 counted base seeds, and how much
# pairing (same seed) ties a changed arm to the base. Existing outputs only; no new run.
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
B = {"r5": ("base-r5h", list(range(32, 37)), "v8f-r5"), "r6": ("base-r6h", list(range(37, 42)), "v8f-r6"),
     "r7": ("base-r7h", list(range(42, 47)), "v8f-r7"), "c1": ("base-c1h", list(range(47, 52)), "v8g-c1"),
     "c2": ("base-c2h", list(range(52, 57)), "v8g-c2")}
base = {k: S.load(t, s) for k, (t, s, _) in B.items()}
pids = [p for p in sorted(base["c2"][52][1]) if S.live(p) and p not in S.NOT_CREDITED]
print("live credited patterns:", len(pids))
rows = []
for p in pids:
    per = [sum(base[k][s][1][p] for s in B[k][1]) for k in B]
    rate = sum(per) / 25
    rows.append((p, rate, per))
for p, rate, per in sorted(rows, key=lambda r: r[1]):
    print(f"{p:8s} base pass rate {rate:.2f}  per batch {per}  carried in {sum(x >= 3 for x in per)}/5")
