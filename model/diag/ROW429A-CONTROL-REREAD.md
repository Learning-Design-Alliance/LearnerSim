# Row 429a: the deranged control of rows 417, 425 and 426, re-read so that it can fail (26 Nov 2026)

**Why.** An independent code review found that the control these rows used could not fail: each seed was paired with the
next one in its own set, cyclically, so the mean paired difference over the set was exactly zero (the reports show 0
or about 1e-18). Their "no candidate" floors were empty.

**Design.** `diag/row429a_control_reread.py`, pre-registered alone before the read. Five derangements, each a shift
by k = 5, 10, 15, 20, 25 over the ordered 31 spent seeds, so no search or confirmation set maps onto itself. Each
row's own rule, unchanged, on its kept per-seed records; nothing re-run.

**Result.**
```
ROW 429A 417: CONTROL PASSES (no candidate on any of 5 derangements)
ROW 429A 425: CONTROL PASSES (no candidate on any of 5 derangements)
ROW 429A 426: CONTROL PASSES (no candidate on any of 5 derangements)
ROW 429A: CANDIDATE31 IS NOT TESTABLE BY A REL-AGAINST-REL CONTROL ON THE SAME 31 SEEDS
```
The control is live this time: the search-set differences are non-zero (rows 417 and 425: |D| .001 to .042, largest
|z| 2.46 and 2.10, against the candidate bar of 4; row 426 at N 1600: |D| .004 to .007, largest |z| .68). So the
three rows' search-and-confirm verdicts stand on a control that could have failed and did not.

**Limit.** The 31-seed part of the rule (CANDIDATE31) uses every spent seed, and any derangement of the same 31 seeds
makes its mean difference zero again, so no REL-against-REL control on these seeds can test it. Verdicts that rest on
CANDIDATE31 alone (row 425's v7f E3 and m1f E1 NOT SETTLED readings, which came from the 31-seed candidate) keep that
caveat; testing it needs a REL run on seeds independent of these, and none are spent.
