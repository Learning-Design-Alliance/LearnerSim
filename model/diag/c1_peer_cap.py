"""C1 peer-help-networks: how often the F_MAX cap leaves a friend-list entry one-sided (make_friends makes ties mutual,
then truncates each list to F_MAX). Reads the built world only (no run, no target statistic). Usage (from
model): python3 diag/c1_peer_cap.py <seed>. 20 Nov: seed 0 .0049 of 5,740 entries (16 learners
at the cap), seed 1 .0048 of 5,609 (11)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import world as W
w = W.build(int(sys.argv[1])); S = [set(x[x >= 0].tolist()) for x in w.friends]
ent = sum(len(a) for a in S); miss = sum(1 for i, a in enumerate(S) for j in a if i not in S[j])
print(sys.argv[1], "entries", ent, "one-sided share %.4f" % (miss / ent), "learners at cap", sum(len(a) >= W.F_MAX for a in S))
