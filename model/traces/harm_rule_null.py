# Harm-rule false alarms with no treatment (follow-up; uses only existing outputs, no new run). The base was
# re-run unchanged in five counted batches (r5 32-36, r6 37-41, r7 42-46, c1 47-51, c2 52-56; same harness). Treating
# each batch's base as "candidate" and another's as "base", the standing judge (score.judge, section10) shows how often a
# credited carried pattern is "harmed" by seed noise alone. Caveat: the batches differ in seeds, not in configuration,
# so this is the rule's false-alarm rate between replications, not a paired comparison.
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import score as S
B = {"r5": ("base-r5h", [32, 33, 34, 35, 36]), "r6": ("base-r6h", [37, 38, 39, 40, 41]), "r7": ("base-r7h", [42, 43, 44, 45, 46]),
     "c1": ("base-c1h", [47, 48, 49, 50, 51]), "c2": ("base-c2h", [52, 53, 54, 55, 56])}
loaded = {k: S.load(t, s) for k, (t, s) in B.items()}
pids = [p for p in sorted(loaded["c2"][52][1]) if S.live(p)]
alarms, pairs = [], 0
for a, b in itertools.permutations(B, 2):
    ba, bb = loaded[a], loaded[b]
    # re-key b's seeds onto a's positions so judge pairs seed i with seed i (unpaired in truth)
    sa, sb = B[a][1], B[b][1]
    bb2 = {sa[i]: bb[sb[i]] for i in range(5)}
    rec = S.judge(ba, bb2, pids, sa)
    h = S.harmed_of(rec)
    pairs += 1
    alarms.append((a, b, h))
    print(f"base {a} as reference, base {b} as 'candidate': harmed {h or 'none'}")
n_any = sum(1 for *_, h in alarms if h)
print(f"\n{n_any} of {pairs} ordered pairs of identical-model batches show at least one credited pattern 'harmed'")
from collections import Counter
print("patterns:", Counter(p for *_, h in alarms for p in h).most_common())
