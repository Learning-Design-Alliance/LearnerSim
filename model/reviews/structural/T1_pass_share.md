# T1_pass_share: target and harness check (PROCESS.md [sealed])

History matching: 0 of 360 runs in band; observed .29 to .63, base .445 (`out/HISTORY.md:40`, `:48`).

## 1. Target
- Band ≥ .70 (`patterns.py:36`). Registered at `[PREREGISTRATION.md](../../PREREGISTRATION.md):82`: "accuracy on attempts 21–50
  after [discovery] minus the last 10 before (share positive = pass share)", source Donner & Hardy 2015
  (">80% within 50 attempts").
- Literature note `a literature note:294-302` (P4 at `:531`).
  It already warns: "these are speeded cognitive games, so the signature appears in *scores that
  include speed*" (`:302`).
- What the source measured (PMC4577530, checked for this note): 25,280 curves of 500 sessions, Lumosity
  users, mean age 51. Score: number of correct answers in a 45-s game (60 s for one task), rank-normal
  transformed. One "exercise" is a whole session of many trials. Transitions were *detected*: a
  piecewise power law was fitted (pieces ≥ 50 sessions, AICc plus a pairwise test). "Exceeded" means
  the fitted post-transition curve rises above the *extrapolated* pre-transition curve within 50
  exercises. Fitted curves, not raw windows. The denominator is not stated.

## 2. Harness
`t1_transitions` (`patterns.py:262-281`), called at `:1380`. For each learner × hyperedge with a logged
discovery and `disc_n` ≥ 10 and ≥ `disc_n` + 50 composite attempts, it takes the raw binary
correctness of single composite attempts. A pass is mean(attempts dn+20..dn+49) > mean(dn-10..dn-1),
strictly. `disc_n` is the `together` count when discovery fires (`world.py:1285-1293`). Discovery
starts the chunked route at pK = 0.10, which rises logistically (`:1295-1296`). The chunked route reads
level × prof (prof from 0.60) but has no overload (`elements`, `world.py:1056-1067`). Its response time
is RT_CHUNK = 3 s, against 4 + 3 × elements for the worked route (`world.py:409`, `:1239-1240`).

## 3. Design differences (seed 0/1 diagnostics, N = 500, base constants, run in memory)
1. **Score: accuracy vs correct-per-time.** The new route's gain in the model is mostly speed. Over
   the registered windows, accuracy rises by only +.017 on average. Throughput (Σcorrect/Σrt over
   the same windows) passes in **.953 / .958** of events; the per-attempt mean of correct/rt passes
   in .994 / .991. This one difference accounts for the whole gap.
2. **Raw single-trial windows vs fitted curves.** With 10 vs 30 binary trials, the difference has an
   SD of about .17. Ties (8.6%) count as fails under the strict ">". On accuracy, random points that
   have no transition pass in .42. The registered value (.43–.48) is therefore at the noise floor.
   The source's fitted curves have no such noise. This pulls the share toward ~.45 whenever the true
   gain is small.
3. **Comparator: extrapolated old curve vs pre-window mean.** The source's comparator is the stricter
   one if the old trajectory was still rising. It cannot explain a shortfall.
4. **Detected vs true transitions.** The source counts only transitions with a visible break. The
   harness counts every discovery. This selection would raise the source's share; its size is unknown
   and probably small next to (1).
5. **Unit and timing.** In the source, an exercise is a session of many trials. In the harness it is
   one item, so its 60 attempts span a median of 80 school days and 36% of windows cross the summer.
   This adds forgetting noise. It is minor next to (1).
6. **Population:** adults in self-chosen games vs school learners. No clear direction.
"Measured from discovery, when the route is rarely chosen" (README.md:951-953) is not the cause. The
route is used in 83% of attempts in the 21–50 window.

## 4. Null check of the corrected statistic
Throughput pass at pseudo-points with no transition: .43 (hyperedges never discovered) and .57
(windows ending before a late discovery), against .95 at true discoveries. So practice speed-up
alone does not pass it, and the statistic does test the route change. Caution (5.2): the size follows
from RT_CHUNK < t_alg, which is set by construction. Report it as a check that the route's speed gain
shows in the source's metric, not as an emergent result.

## 5. Verdict: TARGET/HARNESS MISMATCH
Proposed correction: compute T1 on a speed-inclusive score, per window Σcorrect / Σrt (correct per
second, the analogue of correct answers in 45 s). Keep the windows and the band. This must be
disclosed under the correction rule (PROCESS.md:252-258): it rests on Donner & Hardy's method
(PMC4577530) and on I3 9.1's own speed note; it applies from now on; it was prompted by this failure;
and the earlier T1 verdicts stay as recorded. The dip share on the same score is .40 / .43, still
below .60–.90 (it was .31 / .33 on accuracy). T1 as a pattern therefore still fails on its dip half,
which needs its own check: the source's "immediate drop" reference is unstated, and in the model the
route starts at pK = .10, so it is rarely used right after discovery.
