"""
rival_spacing_p8.py, AMENDMENT 2 (post-freeze): a PRACTICE-MATCHED pair for Q2 and Q3. DRAFT until registered.

Written 12 Nov 2026 (Denver) by an agent with no part in the frozen test (sha256...), in Amendment
1 (post-freeze) or in the AT4_r/P8 quitting check. The frozen file is not edited: this file imports it and adds arms,
verdict strings and a runner. Prior, committed alone before any run: out/ledger/prior-p8-amend2.json.
STEP 1 diagnosis, committed before this text: out/spacing-p8/amendment2-diagnosis.json.
Numbering: the frozen file carries Amendments 1-7 (before the freeze); Amendment 1 (post-freeze,
out/spacing-p8/AMENDMENT-1-quitting.md) stopped at its own check and is not in force. This is Amendment 2 (post-freeze)
and would sit in the record as Amendment 9 of the file. Where it conflicts with the frozen docstring, it wins; where it
conflicts with Amendment 1 (post-freeze), it replaces it (Amendment 1's held-equal strings are withdrawn).
Not seen by this author: any model value of P8_pre_post, P8_pre_post_dis or P8_pre_gain, on any seed, in any arm.


0. Why an amendment is needed
-----------------------------
stopped P8's registration: quitting differs across its arms (space_off practises 3.1% less year-2 maths than
full and quits 14% less often, relative; pre-stated rule 2% volume or 10% relative quitting). Amendment 1 (post-freeze)
switched quitting off in both arms (Q0 -50) and failed the same rule on volume: -4.6% [-4.9%, -4.4%] (seed range,
seeds 0-9). refused dropping the volume clause after seeing 4.6% and asked for a design that holds practice dose
equal BY DESIGN, matched to the path a diagnosis names, because the spacing effect the test claims is defined at equal
practice and the practice-dose path is a second mechanism.


1. STEP 1: which path carries the gap (out/spacing-p8/amendment2-diagnosis.json; traces/p8_amend2_diag.py)
-----------------------------------------------------------------------------------------------------------
Main-stream worlds as Amendment 1 measured them (build, 360 school days, summer decay at day 180; N 1,500; P8's harness
OVERRIDE), spent seeds 0-9, read-only counters, no test scored. Year-2 maths attempts per learner, space_off_q0 against
full_q0 (quitting off in both): net -4.6% [-4.7%, -4.5%] (mean over seeds, 95% t interval). By path:
  assigned mastery extras (the +2 when yesterday's accuracy < .55)  -4.8% [-4.9%, -4.7%]   share of the net gap 1.03 [1.02, 1.04]
  skipped assigned items                                           +0.14% [+0.10%, +0.17%] share -.03
  optional practice                                                +0.01% [-0.03%, +0.04%] share -.001 [-.008, .006]
By learner-day: full gets the extra on .660 of learner-days, space_off on .574 [.564, .584] (with spacing on, yesterday's
accuracy falls below .55 on more days); optional items .420 vs .420 per learner-day. The gap appears in every taught
domain (whole run: maths -4.2%, science -4.1%, verbal -4.1%, history -4.1%) and grows with the reference's practice
volume (quintile 1 +0.2%, quintile 5 -7.0%). In the frozen pair (quitting on, seeds 0-4) the same assignment term is
-5.3% [-5.6%, -5.1%] and quitting narrows it by +2.1% [+1.7%, +2.4%] (full loses more practice to quitting), net -3.1%.
So one path carries all of the gap: the mastery-policy ASSIGNMENT. Optional practice carries none of it.


2. Change (1): the practice-matched pair
----------------------------------------
Arms (each paired by seed with every other arm; every new arm has Q0 = -50, Amendment 1 (post-freeze) choice (a)):
  full_q0          the frozen full arm with Q0 -50. Its job RECORDS its main stream's assignment schedule: for every
                   school day, taught domain and learner, the assigned count `base` (2, or 4 under the mastery rule).
  space_off_q0y    SPACE_RULE "none", Q0 -50, and the ASSIGNMENT YOKE: on every main-stream school day and in every
                   taught domain (maths, science, verbal, history), each learner is assigned exactly what the same learner
                   (same seed, same population) was assigned in full_q0 on that day.
  A_<point>_q0y    each confirmed rival A GO point (the frozen refit's constants, NOT refitted) with Q0 -50 and the
                   assignment yoke to full_q0.
What the yoke is. A default-off study-side hook in this file (YokeRNG, hook()), no edit to world.py: the main stream's
Generator is wrapped; when world.school_day draws the skipped items (`w.rng.binomial(base, p_skip)`), the hook first sets
school_day's own `base` array in place to the recorded assignment, then makes the arm's own skip draw on it. So
`assigned`, `own = base - skip` and `count = base - skip + optional` start from the reference's assignment. Every draw
is made once on the arm's own Generator (none added or removed). What stays the arm's own: whether it skips (its own
p_skip), its optional practice (its own opt_rate), item choice, parent help, every attempt's outcome and all learning.
Branches (world.branch deep copies, used by patterns.main's other harnesses) never carry the hook.
Why the assignment and not the attempt count: STEP 1 names the assignment as the whole gap; yoking the attempt count
would also take over skipping and optional practice, which differ by 0.14% and 0.01% and are the arm's own behaviour.
Why every taught domain and the whole run: the gap is in every domain (STEP 1), and the year-1 assignment shapes the
pre-test at day 180 as much as year 2 shapes the post-test.
Why quitting stays off (Q0 -50): with quitting on, the quit share differs by 13-14% relative (rule 10%), and a learner's
quit can be replayed only by rewriting school_day's slot loop (the quit decision is drawn only after a failed attempt;
Amendment 1 (post-freeze) change (1)). So the matched pair holds BOTH dose paths equal: assignment by the yoke,
quitting by switching it off.
Built without rewriting world.py: the identity checks (out/spacing-p8/amend2/identity.json; `selftest2`; N 300, spent
seed 0, every school day) pass 11 of 11: two unhooked runs identical; record mode identical in state to unhooked (an
observer); full_q0 replaying its own schedule bit-identical to full_q0 (the yoke changes nothing when the schedules
agree); space_off yoked to full has full's assignment in every (day, taught domain, learner) and year-2 maths attempts
within 0.1% of full's (unyoked: -4.5%); negative controls: unyoked space_off differs in assignment, yoked space_off
differs in state from both full and unyoked space_off; every main-stream school day hooked exactly once; branches carry
no hook and draw as the inner stream; no quit day with Q0 -50.
What it costs in realism, said plainly:
  (a) quitting is off in every matched arm (as Amendment 1): about a fifth of practised maths days end by quitting in the
      model, and full_q0 practises about 13% more than full. full_q0 is not the model P8's band was set for: Q1 is never
      judged on it, and the matched pair reports a paired difference, not a band verdict.
  (b) the yoked arm's teacher no longer responds to its own learners: a space_off learner gets the +2 on the days the same
      learner in the full world fell below .55, which need not be its own bad days, and gets about 4.6% more assigned
      practice than its own policy would give. This is the standard cost of a yoked control: it equalises dose and
      decouples dose from the arm's own state.
  (c) a rival A point yoked to full_q0 is judged at full's assignment, not its own.
What each pair estimates. The original pair (full vs space_off) is the TOTAL effect of switching spacing off: through
component half-lives, and downstream through accuracy into assignment and quitting. The matched pair (full_q0 vs
space_off_q0y) is the effect at full's assignment with quitting off: through half-lives and every path except
assignment and quitting. It is NOT an exactly equal-dose contrast and NOT a half-life-only contrast (review 1): it holds
assigned items equal per (day, taught domain, learner) by construction, holds quitting equal by switching it off, and
leaves completed attempts equal only within the practice rule (skips and optional practice stay the arm's own; measured
+0.03% in year-2 maths, section 4); everything downstream of half-lives other than assignment and quitting (accuracy,
beliefs, effort, item choice) still differs, as it must for a spacing effect to exist. "Matched" below means this.
WHICH PAIR CARRIES Q2's AND Q3's DIRECTION (stated before any counted value): the MATCHED pair (assignment-yoked,
quitting off, attempts within the practice rule). The original pair keeps its frozen strings and is reported beside it.
Q2-matched (d_m = space_off_q0y - full_q0 per seed; 99% paired CI, the frozen paired_ci):
  "MATCHED: SPACING OFF LOWERS P8"        CI upper < 0
  "MATCHED: NO DETECTABLE EFFECT"         CI includes 0
  "MATCHED: SPACING OFF RAISES P8"        CI lower > 0
Size reading (only when the frozen pair's own 99% CI lies below 0; d_o = space_off - full per seed, means m_m, m_o):
  "MATCHED EFFECT AT LEAST HALF THE ORIGINAL (point estimate)"    matched LOWERS and m_m <= m_o / 2
  "MATCHED EFFECT UNDER HALF THE ORIGINAL (point estimate)"       matched LOWERS and m_m > m_o / 2
  "NO MATCHED LOWERING DETECTED (the matched CI does not lie below 0)"   matched NO DETECTABLE or RAISES
  "NOT ASSESSED (the frozen pair does not lower P8)"              otherwise
  The label carries, in the same string, the ratio m_m / m_o and the 99% paired CI of d_m - d_o / 2 on the 10 shared
  seeds, so its uncertainty is read with it; that CI is report-only and does not decide the label (review 2). The half point is a point-estimate rule, not a test (as Amendment 1
  (post-freeze) stated it), and none of these labels is a causal share: "under half" says the matched estimate is
  smaller, not how much of the original runs through dose; "no matched lowering detected" is a failure to detect, which
  an imprecise estimate can produce (F4m (c): a true matched effect of a fifth of the original reads so .68 of the time).
  These labels replace the first draft's "carried by practice dose and quitting" wording (review 1, blocking 1).
Q3-matched (each A_<point>_q0y paired with full_q0; 99% paired CI of the difference):
  "MATCHED RIVAL A DIFFERS FROM FULL (all m GO points)"                every CI excludes 0
  "MATCHED RIVAL A NOT SHOWN TO DIFFER FROM FULL (k of m GO points)"   k >= 1 CIs include 0 (not equivalence: review 1)
  "MATCHED RIVAL A: NOT ASSESSED (no confirmed GO point)"
  The frozen Q3 string (band-based) is decided on the original pair as registered.
What counts AGAINST spacing on the matched pair (it withholds the headline; it does not show the effect absent):
Q2-matched NO DETECTABLE EFFECT or RAISES (RAISES contradicts the mechanism's direction); a size reading other than AT
LEAST HALF; any matched rival A point not shown to differ from full_q0. What counts FOR it: Q2-matched LOWERS with AT
LEAST HALF, and every matched rival A point differing from full_q0.
Combined reading, amended (combined()):
  "P8 SUPPORTS SPACING OVER RIVAL A AT YOKED ASSIGNMENT WITH QUITTING OFF"
                                                           the frozen SUPPORTS conditions (Q1 REPRODUCED, Q2 NECESSARY,
                                                           Q2s SPECIFIC AMONG THE TESTED ARMS, Q3 RIVAL A FAILS) AND
                                                           Q2-matched LOWERS AND AT LEAST HALF AND Q3-matched DIFFERS
  "P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR (<the matched readings that did not meet the rule>)"
                                                           the frozen conditions hold and a matched one does not
  "P8 DOES NOT SUPPORT SPACING OVER RIVAL A (frozen conditions not met)"
Q2s (specificity) is decided on the original pair only, as frozen; it gets no matched arms.
Seeds and failures: the matched arms run AFTER the frozen counted run, on N_MATCHED = 20 seeds: its final counted seeds
(after its own replacements; the 10 shared with the frozen pair) followed by 138-147. 138-147 are frozen pool seeds the
frozen pipeline cannot reach (at most 3 replacements per phase, taken in order from 133; the confirmation phase has no
replacement, Amendment 6), so 136-137 stay unused and every arm stays paired by seed. 20, not 10, because the matched
floor failed at 10 (section 4, F4m attempt 1). The carry reading uses m_m over the 20 matched seeds and m_o over the 10
frozen seeds; the reported CI of d_m - d_o / 2 uses the 10 shared seeds. There is no replacement pool for the matched
arms: a failed matched job is retried once; a second failure leaves the matched phase INCOMPLETE (the frozen verdicts
stand; no amended reading is given). Hard stop for the matched phase: 6 h of wall time from its first job, which needs
parallel workers (run2's `workers`; references first, then the yoked arms).
What a matched job keeps: P8_pre_post (as the frozen counted job), main-stream practice tallies (maths attempts per learner
in years 1 and 2, maths quit days and practised days) and, for full_q0, the assignment schedule (an input to its yoked
arms; it holds no test score). Nothing else.


3. Change (2): rival A and NO_DECAY (unchanged; Amendment 1 (post-freeze) change (2) adopted)
--------------------------------------------------------------------------------------------
Rival A predates NO_DECAY (landed, used). It is SPACE_RULE "none" with KC_HALF and FLOOR_FRAC
refitted: no spacing benefit through component half-lives, forgetting kept and refitted. NO_DECAY 1 switches forgetting
off, the opposite of rival A's claim, so rival A is NOT rebuilt on NO_DECAY and its definition is not changed ((4)). It was never built on `no_forgetting` (KC_HALF 1e6), which does not stop forgetting.


4. Change (3): the practice-equality check, re-stated before the re-measure
---------------------------------------------------------------------------
Rule (prior-at4r-p8-register.json, unchanged): the matched pair FAILS if |relative difference in year-2 maths attempts
per learner, space_off_q0y against full_q0| > .02 OR |relative difference in the share of practised maths days ended by
quitting| > .10 (0 against 0 counts as 0). Whole-run volume reported beside it.
Measured three times, each pre-stated here before it is read:
  (a) Amendment 1's protocol: direct main-stream loop, spent seeds 0-9, N 1,500 (traces/p8_amend2_pcheck.py; aggregate
      out/spacing-p8/amend2/practice-check.json). Judged on the mean over seeds; every seed reported.
  (b) the counted harness: patterns.main, spent seeds 0-4 (the matched floor below; out/spacing-p8/amend2/mfloor.json),
      every seed must pass.
  (c) the counted seeds, inside the counted run: if any matched arm fails it on any counted seed, every matched reading
      is VOID ("practice not matched on the counted seeds") and the combined reading says so.
If (a) or (b) fails: STOP. No review, registration or counted run.
Matched-pair floor (spent seeds 0-4, patterns.main; `mfloor`). Blinding, stated exactly (review 2): each job writes its
seed's P8_pre_post into its raw run file under out/spacing-p8/runs/amend2/ (gitignored, on the machine only, as the
frozen floor's runs are); mfloor() reads those files in code and writes to the committed aggregates only SDs, rates
and practice tallies, never a mean, a level, a difference of means or an I. No person or agent opens the raw files;
the author of this amendment has not. A spent-seed floor value is not a counted value (the frozen section 12 voids on
counted values and on discrimination_v2's runs); the raw files were deleted at the end of the drafting task.
  F3m  SD of d_m over seeds 0-4 (ddof 1) and its one-sided 95% upper bound, sd sqrt(4 / chi2(.05, 4)).
  F4m  The verdict machinery at the counted design (matched pair n 10 as first written, frozen pair n 10, paired,
       4,000 replicates, generator 20261201): full_q0 and
       full seed values with the frozen F4's seed noise (s_b = .010168); d_m with noise F3m's upper bound; d_o with the
       frozen F3 upper bound (.00794); shifts in sd_t (.010204) units. PASS, all of:
       (a) Dm 0 (Do -5): NO DETECTABLE >= .90; LOWERS <= .01 and RAISES <= .01; AT LEAST HALF <= .01
       (b) Dm -5, Do -5: LOWERS with AT LEAST HALF >= .90
       (c) Dm -1, Do -5 (a fifth of the effect survives matching): AT LEAST HALF <= .20
       (d) Dm +3: RAISES >= .90; RAISES <= .01 at every Dm < 0 (sign errors)
       (e) Dm -2, Do -3: LOWERS >= .80
       (f) Q3m, rival yoked with noise F3m's upper bound: Dr 0 DIFFERS <= .02; Dr -5 and +5 DIFFERS >= .90
       Disclosure: (f)'s .02 was set after a synthetic trial of this code (1,000 replicates, an assumed noise of .0079, no
       simulator run) gave .01-and-a-bit at Dr 0, where a 99% CI sits at .01 by construction (the frozen Amendment 4's
       reading). No rule was set after any real run.
  If F4m fails, the design is amended before registration (more counted seeds) and the floor re-run; the counted run
  never starts on a failed floor. F3m's paired SD may differ from the frozen F3's: the yoked arm and full_q0 share
  assignment but not quitting-off's practice pattern of the frozen arms.
RESULTS (written after the runs; mfloor-attempt1.json and mfloor.json; practice-check.json):
  (a) PASSES: year-2 maths attempts per learner +0.03% (seed range -0.11% to +0.11%; unyoked, same protocol, -4.6%);
      quit share 0 against 0; assigned items identical in every taught domain; per-learner r of year-2 attempts .986.
  (b) PASSES on every seed 0-4 (relative volume -0.08% to +0.15%; quit share 0 against 0).
  F3m: paired SD of d_m .0083 (upper 95% .0197, 1.93 sd_t), against the frozen pair's .0033 (upper .0079): seed pairing
      removes much less noise in the matched pair than in the frozen pair. A pairing diagnostic (5 more runs, spent seeds
      0-4, SDs only; mfloor-pairing-diagnostic.json) puts it on quitting off, not on the yoke: the UNYOKED space_off_q0
      against full_q0 has paired SD .0099; yoked against unyoked space_off_q0 .0050.
  F4m attempt 1 (n 10): FAILED rule (e) only: LOWERS at Dm -2 was .53 (rule .80); every other rule passed. By the
      pre-stated route, the matched arms run on 20 seeds (section 2). Attempt 2 (n 20, the same F3m, no new run):
      PASSES every rule (e: .95; c: AT LEAST HALF .001; f: .011 at Dr 0). No rule was changed.


5. Change (4): what a pass means (PROCESS 46)
---------------------------------------------
This amendment changes what a pass means for Q2 and Q3, and for the combined reading. Under it:
  - "P8 SUPPORTS SPACING OVER RIVAL A" in the frozen sense is no longer the headline: the headline is "AT YOKED
    ASSIGNMENT WITH QUITTING OFF", which ALSO needs spacing off to lower P8 in the matched pair (assignment yoked,
    quitting off, attempts within the practice rule), with a point estimate at least half the original pair's mean
    difference, and every confirmed rival A point to differ from full_q0 in the matched setting.
  - A frozen Q2 NECESSARY or LOWERS with a matched reading of UNDER HALF or NO MATCHED LOWERING DETECTED no longer
    yields the headline. That does not say the original effect ran through dose and quitting; it says the matched pair
    did not show it at the size required.
  - A frozen Q3 RIVAL A FAILS no longer suffices: a matched rival A point not shown to differ from full_q0 blocks the
    headline. Q3-matched is a paired-difference test, not the frozen band test, so it can block where the band test
    passes.
  - The spacing claim tested is narrower: an effect at the reference arm's assignment and with no quitting, in a world
    where the comparison arm's teacher follows the reference arm's learners (change (1) (b)); it is not a claim about
    equal completed practice or about half-lives alone.
  - The matched arms use 20 seeds, 10 of them (138-147) from the frozen replacement pool (section 2).
Unchanged: P8_pre_post, the band and its record, the cut (I <= 3), TAU [sealed], the [sealed] CI, the frozen seeds and their
roles (counted 118-127, confirmation 128-132, pool 133-147), the refit, the specificity arms, every frozen string, and
the frozen hard stops (refit 9 h, counted 7 h).


6. Compute, and what this run can and cannot do on one core
-----------------------------------------------------------
Matched arms: full_q0 and space_off_q0y on 20 seeds plus up to 3 rival A points: up to 100 full-size runs (about 7 min
each on this machine under load, measured in the matched floor), about 12 h on one core, 6 h hard stop. The frozen refit is up to 126 runs (at least
114), about 13-15 h on one core at the measured 7 min, above its own 9 h hard stop; the frozen counted run is up to 100
runs (about 12 h, above its 7 h stop). So on one local core the frozen pipeline would stop at its hard stop with no verdict. The counted
run needs a rented machine (frozen section 11: about 1.5 h on 32 cores, standing approval for batches of about 40+
runs) or a recorded extension by David; this amendment does not change the frozen hard stops.

7. Status (12 Nov 2026, Denver): AMENDED, NOT REGISTERED, NOT RUN
------------------------------------------------------------------
Review: a fresh cross-family review (openai/gpt-6-sol through shared/llm.py; reviews/2026-11-12-adversary-p8-amendment2.md)
found 2 blocking items (the size and Q3 labels claimed causal shares and equivalence; the headline called the contrast
equal-dose and half-life-only), both fixed (reviews/2026-11-12-adversary-p8-amendment2-response.md). The one re-review
(reviews/2026-11-12-adversary-p8-amendment2-rereview.md) found both resolved and 2 NEW blocking items: the partial
combined string "ONLY WITHOUT THE ASSIGNMENT YOKE" isolated the yoke where the matched pair also switches quitting off
(now "IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR"), and section 4 said floor P8 values were "never written" while
the raw run files hold them (now stated exactly). Both are fixed in text, NOT re-reviewed: the brief allows one
re-review, and the programme does not register over blocking items fixed without a review. So this
amendment is not registered: a short confirmation review of these two fixes comes first.
Selftest on main at the commit that adds this section (frozen selftest, frozen synthetic pipeline, this file's strings and identity):
PASS. rival_coupling_cc.py hashes to (pinned). world.py, patterns.py (unchanged since the
re-pin).
Nothing ran on seeds 118-147. No counted, refit or confirmation job ran. Even registered, the counted run cannot finish on
one local core inside the frozen hard stops (section 6); it needs a rented machine or David's extension.


    python3 rival_spacing_p8_amend2.py selftest     the frozen selftests, then this file's verdict strings and identity
    python3 rival_spacing_p8_amend2.py selftest2    this file's verdict strings and identity only (writes nothing)
    python3 rival_spacing_p8_amend2.py identity     the identity checks, written to out/spacing-p8/amend2/identity.json
    python3 rival_spacing_p8_amend2.py mfloor       the matched-pair floor on spent seeds 0-4 (patterns.main)
    python3 rival_spacing_p8_amend2.py run [w]      registered only: the frozen refit and counted run at w workers, then
                                                    the matched arms (refuses without registration-amend2.json)
    python3 rival_spacing_p8_amend2.py job '<json>' one matched job
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rival_spacing_p8 as F  # noqa: E402  (the frozen test: imported, never edited; importing it imports no simulator)

FROZEN_SHA = "900a3aa93e92f73fe3922987568d1e421773312dcac19b3610da0edac690362e"  # rival_spacing_p8.py at an earlier commit
Q0_OFF = -50.0  # Amendment 1 (post-freeze) choice (a): quitting off in every arm of a held-equal pair
OUT2 = F.OUT / "amend2"
RUNS2 = F.RUNS / "amend2"
YOKES = RUNS2 / "yoke"
MATCHED_ARMS = {"full_q0": {"Q0": Q0_OFF}, "space_off_q0y": {"SPACE_RULE": "none", "Q0": Q0_OFF, "_YOKE": "full_q0"}}
FLOOR_SEEDS = (0, 1, 2, 3, 4)  # matched-pair floor: spent development seeds only
HASHED2 = F.HASHED + ("rival_spacing_p8_amend2.py", "response.py", "open_tasks.py", "target_uncertainty.py")


# --------------------------------------------------------------------------------------------------------- the yoke
class YokeRNG:
    """Wraps a world's Generator. Every method is the inner Generator's, except two calls made by world.school_day on
    the hooked (main-stream) world only: the skipped-item draw `w.rng.binomial(base, p_skip)` and the optional-practice
    draw `w.rng.poisson(opt_rate)`. Every draw is still made, once, on the inner Generator, so the hook adds no draw and
    removes none.
      mode "record": changes nothing; stores, per (day, taught domain, learner), the day's ASSIGNED count `base`
                     (2, or 4 under the mastery rule; read from school_day's frame), and, for the report only, the
                     skipped and optional counts drawn.
      mode "replay": the ASSIGNMENT YOKE (Amendment 2 (1)). Before the skip draw it sets `base` IN PLACE (school_day's own
                     array, the object the draw was passed) to the reference arm's recorded assigned count, so the skip
                     draw, `assigned`, `own = base - skip` and `count = base - skip + optional` all start from the
                     reference's assignment, learner by learner and day by day. The skip and optional draws stay the
                     arm's own (its own p_skip and opt_rate), because STEP 1 found the gap in assignment, not in them.
    A branch (world.branch, a deepcopy) gets a plain deep copy of the inner Generator: the hook never follows a copy,
    so every branch draws exactly as it would unhooked."""

    def __init__(self, inner, world_id, mode, rec=None, n=None, days=None, taught=None):
        import world as W
        self.inner, self.wid, self.mode = inner, int(world_id), mode
        self.code = W.school_day.__code__
        self.taught = tuple(taught if taught is not None else W.TAUGHT)
        n = int(n if n is not None else W.N_LEARNERS)
        days = int(days if days is not None else W.SCHOOL_DAYS)
        shp = (days, len(self.taught), n)
        if mode == "record":
            self.base, self.skip, self.opt = (np.full(shp, -1, np.int16) for _ in range(3))
            self.seen = np.zeros(shp[:2], np.int8)
        elif mode == "replay":
            self.base, self.skip, self.opt = (np.asarray(rec[k]) for k in ("base", "skip", "opt"))
            assert self.base.shape == shp, f"yoke record shape {self.base.shape}, world {shp}"
            assert (self.base >= 0).all() and (self.skip >= 0).all() and (self.opt >= 0).all(), "incomplete record"
            self.seen = np.zeros(shp[:2], np.int8)
        else:
            raise ValueError(mode)
        self.n_binom = self.n_pois = 0

    def __getattr__(self, name):  # only called for names not found on the proxy itself
        return getattr(self.__dict__["inner"], name)

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.inner, memo)

    def _site(self):
        f = sys._getframe(2)
        if f.f_code is not self.code:
            return None
        w = f.f_locals["w"]
        if id(w) != self.wid:
            return None
        return f, w

    def binomial(self, *a, **k):
        s = self._site()
        if s is None or self.mode == "record":
            real = self.inner.binomial(*a, **k)
        else:
            real = np.empty(0, np.int64)  # replay: the one draw is made below, after the assignment is set
        if s is None:
            return real
        f, w = s
        j = self.taught.index(int(f.f_locals["d"]))
        base = f.f_locals["base"]
        day = int(w.day)
        self.n_binom += 1
        assert self.seen[day, j] == 0, f"school_day called twice for day {day}"
        if self.mode == "record":
            self.base[day, j], self.skip[day, j] = base, real
            return real
        assert base is a[0], "the skip draw was not passed school_day's own base array"
        base[:] = self.base[day, j]  # school_day's own array: the skip draw, assigned, own and count use it from here
        self.skip[day, j] = self.inner.binomial(*a, **k)  # the arm's own skip draw, on the yoked assignment
        return self.skip[day, j].astype(real.dtype)

    def poisson(self, *a, **k):
        real = self.inner.poisson(*a, **k)
        s = self._site()
        if s is None:
            return real
        f, w = s
        j = self.taught.index(int(f.f_locals["d"]))
        day = int(w.day)
        self.n_pois += 1
        self.seen[day, j] += 1
        self.opt[day, j] = real  # recorded (record) or the arm's own, kept for the report (replay); never replaced
        return real

    def record(self):
        assert self.mode == "record"
        return {"base": self.base, "skip": self.skip, "opt": self.opt, "seen": self.seen}

    def complete(self, days=None):
        """Every main-stream school day 0..days-1 seen exactly once in every taught domain."""
        days = self.seen.shape[0] if days is None else days
        return bool((self.seen[:days] == 1).all() and (self.seen[days:] == 0).all())


def hook(W, mode, rec=None, seed=None):
    """Wrap W.build so that the NEXT world it builds (patterns.main's main stream) gets a YokeRNG; returns a holder whose
    "rng" is that proxy once built. Also counts main-stream attempts per learner (maths, years 1 and 2) by a wrapper on
    world.attempt that draws nothing."""
    holder = {"rng": None, "w": None}
    _build, _att = W.build, W.attempt
    cnt = np.zeros((2, W.N_LEARNERS))
    allc = np.zeros((2, W.N_DOMAINS))  # every domain, summed over learners (report only)
    holder["attempts"], holder["attempts_all"] = cnt, allc

    def build(s=0):
        w = _build(s)
        if holder["rng"] is None:
            assert seed is None or int(s) == int(seed), f"hooked world seed {s} != job seed {seed}"
            w.rng = YokeRNG(w.rng, id(w), mode, rec)
            holder["rng"], holder["w"] = w.rng, w
        return w

    def attempt(w, idx, d, *a, **k):
        if w is holder["w"]:
            y = int(w.day >= W.SUMMER_AT)
            allc[y, d] += len(idx)
            if d == W.MATHS:
                np.add.at(cnt[y], idx, 1)
        return _att(w, idx, d, *a, **k)

    W.build, W.attempt = build, attempt
    return holder


def save_yoke(path: Path, rec: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".tmp.npz")
    np.savez_compressed(tmp, **{k: rec[k] for k in ("base", "skip", "opt", "seen")})
    tmp.replace(path)


def load_yoke(path: Path) -> dict:
    z = np.load(path)
    return {k: z[k] for k in ("base", "skip", "opt", "seen")}


# ------------------------------------------------------------------------------------------------------------ jobs
def _allowed(phase, seed):
    if seed in F.FORBIDDEN_SEEDS:
        return False
    if phase == "mfloor":
        return seed in FLOOR_SEEDS
    if phase == "mcounted":
        return F.allowed("counted", seed)
    return False


def job(spec: dict):
    """One matched-arm job: full_q0 (records its main stream's practice schedule) or a yoked arm (replays the paired
    full_q0 schedule of the same seed). Keeps P8_pre_post and practice tallies (main-stream maths attempts per learner
    by year, quit days), never another statistic."""
    seed, phase, name = int(spec["seed"]), spec["phase"], spec["name"]
    assert _allowed(phase, seed), f"seed {seed} not allowed in phase {phase}"
    assert hashlib.sha256((HERE / "rival_spacing_p8.py").read_bytes()).hexdigest() == FROZEN_SHA, "frozen file changed"
    cfg = dict(spec["cfg"])
    yoke = cfg.pop("_YOKE", None)
    assert cfg.get("Q0") == Q0_OFF, "every matched arm has quitting off"
    t0 = time.time()
    os.environ["TAG"] = f"sp8a2-{phase}-{name}"
    W, P = F.install(cfg)
    assert W.Q0 == Q0_OFF
    if yoke:
        yf = YOKES / phase / f"{yoke}-s{seed}.npz"
        assert yf.exists(), f"yoked arm needs its reference schedule first: {yf}"
        holder = hook(W, "replay", load_yoke(yf), seed)
    else:
        holder = hook(W, "record", None, seed)
    sys.argv = ["patterns.py", "--seed", str(seed)]
    import contextlib
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = HERE / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    rng, w = holder["rng"], holder["w"]
    assert rng.complete(W.SCHOOL_DAYS), "the main stream's school days were not each hooked exactly once"
    v = stats.get(F.P8)
    v = float(v) if isinstance(v, (int, float)) else float("nan")
    if not math.isfinite(v):
        raise SystemExit(f"refused: {F.P8} missing or non-finite")
    if not yoke:
        save_yoke(YOKES / phase / f"{name}.npz", rng.record())
    cnt = holder["attempts"]
    out = RUNS2 / phase / f"{name}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps({"spec": spec, "seconds": round(time.time() - t0, 1), "stats": {F.P8: v},
                               "practice": {"maths_y1": cnt[0].tolist(), "maths_y2": cnt[1].tolist(),
                                            "all_domains_y1_y2": holder["attempts_all"].tolist(),
                                            "maths_quit_days": float(w.quit_days[:, W.MATHS].sum()),
                                            "maths_prac_days": float(w.prac_days[:, W.MATHS].sum())}}) + "\n")
    tmp.replace(out)


def spec(phase, arm, cfg, seed):
    return {"phase": phase, "name": f"{arm}-s{seed}", "cfg": cfg, "seed": int(seed)}


MEM_FLOOR_GB = 4.5


def _mem_avail_gb():
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemAvailable"):
                return int(line.split()[1]) / 2 ** 20
    except OSError:
        pass
    return float("inf")


def run_seq(specs, deadline=None):
    """One job at a time (one core), references before their yoked arms; a job's niceness is added to the caller's."""
    order = sorted(specs, key=lambda s: "_YOKE" in s["cfg"])
    for s in order:
        if (RUNS2 / s["phase"] / f"{s['name']}.json").exists():
            continue
        if deadline and time.time() >= deadline:
            raise SystemExit("STOP: hard stop reached (no verdict)")
        while _mem_avail_gb() < MEM_FLOOR_GB:  # three other agents share the machine
            time.sleep(30)
        lg = RUNS2 / s["phase"] / f"{s['name']}.log"
        lg.parent.mkdir(parents=True, exist_ok=True)
        rc = subprocess.call(["nice", "-n", "19", sys.executable, __file__, "job", json.dumps(s)],
                             stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE)
        print(f"{'ok ' if rc == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


def run_par(specs, workers=1, deadline=None):
    """As run_seq with up to `workers` jobs at once: every reference (full_q0) first, then the yoked arms."""
    if workers <= 1:
        return run_seq(specs, deadline)
    for stage in ([s for s in specs if "_YOKE" not in s["cfg"]], [s for s in specs if "_YOKE" in s["cfg"]]):
        todo = [s for s in stage if not (RUNS2 / s["phase"] / f"{s['name']}.json").exists()]
        live = []
        while todo or live:
            if deadline and time.time() >= deadline:
                for p, _ in live:
                    p.kill()
                raise SystemExit("STOP: hard stop reached (no verdict)")
            while todo and len(live) < workers and _mem_avail_gb() >= MEM_FLOOR_GB:
                s = todo.pop(0)
                lg = RUNS2 / s["phase"] / f"{s['name']}.log"
                lg.parent.mkdir(parents=True, exist_ok=True)
                live.append((subprocess.Popen(["nice", "-n", "19", sys.executable, __file__, "job", json.dumps(s)],
                                              stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE), s))
            time.sleep(5)
            for p, s in list(live):
                if p.poll() is not None:
                    live.remove((p, s))
                    print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


def load2(phase, name):
    f = RUNS2 / phase / f"{name}.json"
    return json.loads(f.read_text()) if f.exists() else None


# ------------------------------------------------------------------------------------------------- verdicts (new)
def q2m(full_q0, off_y, full, off):
    """Q2-matched. full_q0, off_y: the practice-matched pair on the matched seeds (the frozen counted seeds first, then
    MATCHED_EXTRA_SEEDS); full, off: the frozen pair on the frozen counted seeds."""
    lo, hi = F.paired_ci(full_q0, off_y)
    if hi < 0:
        v = "MATCHED: SPACING OFF LOWERS P8"
    elif lo > 0:
        v = "MATCHED: SPACING OFF RAISES P8"
    else:
        v = "MATCHED: NO DETECTABLE EFFECT"
    d_m = np.asarray(off_y, float) - np.asarray(full_q0, float)
    d_o = np.asarray(off, float) - np.asarray(full, float)
    m_m, m_o = float(d_m.mean()), float(d_o.mean())
    olo, ohi = F.paired_ci(full, off)
    if ohi < 0:  # the frozen pair lowers P8: is the effect carried by practice dose and quitting?
        if v.endswith("LOWERS P8"):
            carry = ("MATCHED EFFECT AT LEAST HALF THE ORIGINAL (point estimate)" if m_m <= m_o / 2
                     else "MATCHED EFFECT UNDER HALF THE ORIGINAL (point estimate)")
        else:
            carry = "NO MATCHED LOWERING DETECTED (the matched CI does not lie below 0)"
    else:
        carry = "NOT ASSESSED (the frozen pair does not lower P8)"
    h = d_m[:len(d_o)] - d_o / 2  # on the shared seeds: the frozen counted seeds come first in the matched seed list
    hh = F.tcrit(len(h) - 1) * float(h.std(ddof=1)) / math.sqrt(len(h))
    if not carry.startswith("NOT ASSESSED"):  # the uncertainty of the half-effect rule rides with its label (review 1)
        carry += (f"; ratio {m_m / m_o:.2f}; 99% CI of matched minus half the original on the {len(h)} shared seeds "
                  f"[{float(h.mean()) - hh:+.4f}, {float(h.mean()) + hh:+.4f}]")
    return v, carry, {"ci_matched": (lo, hi), "mean_matched": m_m, "mean_original": m_o, "ci_original": (olo, ohi),
                      "ratio_matched_to_original": (m_m / m_o) if m_o != 0 else float("nan"),
                      "ci_matched_minus_half_original": (float(h.mean()) - hh, float(h.mean()) + hh)}


def q3m(full_q0, points: dict):
    """Q3-matched: each confirmed rival A GO point at Q0 -50, yoked to full_q0's schedule, paired with full_q0."""
    if not points:
        return "MATCHED RIVAL A: NOT ASSESSED (no confirmed GO point)", {}
    cis = {k: F.paired_ci(full_q0, v) for k, v in points.items()}
    same = [k for k, (lo, hi) in cis.items() if lo <= 0 <= hi]
    if same:
        return f"MATCHED RIVAL A NOT SHOWN TO DIFFER FROM FULL ({len(same)} of {len(cis)} GO points)", cis
    return f"MATCHED RIVAL A DIFFERS FROM FULL (all {len(cis)} GO points)", cis


def combined(frozen: dict, v2m, carry, v3m):
    """The amended combined reading (Amendment 2 (4)): the frozen SUPPORTS conditions AND the matched pair's."""
    froz = (frozen["Q1"].startswith("REPRODUCED") and frozen["Q2"].startswith("NECESSARY")
            and frozen["Q2s"].startswith("SPECIFIC") and frozen["Q3_A"].startswith("RIVAL A FAILS"))
    mat = (v2m.endswith("LOWERS P8") and carry.startswith("MATCHED EFFECT AT LEAST HALF")
           and v3m.startswith("MATCHED RIVAL A DIFFERS"))
    if froz and mat:
        return "P8 SUPPORTS SPACING OVER RIVAL A AT YOKED ASSIGNMENT WITH QUITTING OFF"
    if froz:
        return "P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR (" + "; ".join(
            x for x, ok in ((v2m, v2m.endswith("LOWERS P8")), (carry, carry.startswith("MATCHED EFFECT AT LEAST HALF")),
                            (v3m, v3m.startswith("MATCHED RIVAL A DIFFERS"))) if not ok) + ")"
    return "P8 DOES NOT SUPPORT SPACING OVER RIVAL A (frozen conditions not met)"



# ---------------------------------------------------------------------------------------------- matched-pair floor
F4M_SEED, F4M_REPS = 20261201, 4000
# F4m failed at n 10 (rule (e): LOWERS .53 at Dm -2, F3m's paired SD upper bound 1.93 sd_t, out/spacing-p8/amend2/
# mfloor-attempt1.json); by section 4's pre-stated route (more counted seeds) the matched arms run on 20 seeds.
N_MATCHED = 20
MATCHED_EXTRA_SEEDS = tuple(range(138, 148))  # pool seeds the frozen pipeline cannot reach (at most 3 replacements: 133-135)


def _f4m(s_p, s_o, s_b, reps=F4M_REPS, n_m=None, n_o=10, seed=F4M_SEED):
    """Synthetic verdict machinery at the counted design (matched pair n_m paired seeds, frozen pair n_o 10), the frozen decision code (paired_ci, 99%) plus
    this amendment's q2m / q3m. Units sd_t. full_s = s_b z, off_s = full_s + Do + s_o e, full_q0_s = s_b u,
    yoked_s = full_q0_s + Dm + s_p v, rival_s = full_q0_s + Dr + s_p r (all noise at the upper bounds)."""
    n_m = N_MATCHED if n_m is None else n_m
    g = np.random.default_rng(seed)
    sd_t = F.P8_REC["sd"]
    cells = {}
    for Do, Dm in ((-5, 0), (-5, -5), (-5, -1), (-3, -2), (-5, 3), (-5, -2), (-5, -3)):
        cnt = {}
        for _ in range(reps):
            full = 0.87 + sd_t * s_b * g.standard_normal(n_o)
            off = full + sd_t * (Do + s_o * g.standard_normal(n_o))
            fq = 0.87 + sd_t * s_b * g.standard_normal(n_m)
            y = fq + sd_t * (Dm + s_p * g.standard_normal(n_m))
            v, c, _ = q2m(fq, y, full, off)
            key = v + " | " + c.split(" (")[0]
            cnt[key] = cnt.get(key, 0) + 1
        cells[f"Do{Do:+d}_Dm{Dm:+d}"] = {k: v / reps for k, v in sorted(cnt.items())}
    q3 = {}
    for Dr in (0, -5, 5):
        k = 0
        for _ in range(reps):
            fq = 0.87 + sd_t * s_b * g.standard_normal(n_m)
            r = fq + sd_t * (Dr + s_p * g.standard_normal(n_m))
            k += q3m(fq, {"A1": r})[0].startswith("MATCHED RIVAL A DIFFERS")
        q3[f"Dr{Dr:+d}"] = {"DIFFERS": k / reps}
    return cells, q3


def _rate(cell, pred):
    return sum(v for k, v in cell.items() if pred(k))


def f4m_pass(cells, q3):
    low = lambda k: k.startswith("MATCHED: SPACING OFF LOWERS P8")  # noqa: E731
    rai = lambda k: k.startswith("MATCHED: SPACING OFF RAISES P8")  # noqa: E731
    nde = lambda k: k.startswith("MATCHED: NO DETECTABLE EFFECT")  # noqa: E731
    notc = lambda k: "| MATCHED EFFECT AT LEAST HALF" in k  # noqa: E731
    c = cells
    rules = {
        "(a) Dm 0: NO DETECTABLE >= .90": _rate(c["Do-5_Dm+0"], nde) >= 0.90,
        "(a) Dm 0: LOWERS <= .01 and RAISES <= .01": _rate(c["Do-5_Dm+0"], low) <= 0.01 and _rate(c["Do-5_Dm+0"], rai) <= 0.01,
        "(a) Dm 0: AT LEAST HALF <= .01": _rate(c["Do-5_Dm+0"], notc) <= 0.01,
        "(b) Dm -5 = Do: LOWERS and AT LEAST HALF >= .90": _rate(c["Do-5_Dm-5"], lambda k: low(k) and notc(k)) >= 0.90,
        "(c) Dm -1, Do -5 (a fifth of the effect survives): AT LEAST HALF <= .20": _rate(c["Do-5_Dm-1"], notc) <= 0.20,
        "(d) Dm +3: RAISES >= .90": _rate(c["Do-5_Dm+3"], rai) >= 0.90,
        "(d) RAISES <= .01 at every Dm < 0": all(_rate(c[x], rai) <= 0.01 for x in ("Do-5_Dm-5", "Do-5_Dm-1", "Do-3_Dm-2",
                                                                                    "Do-5_Dm-2", "Do-5_Dm-3")),
        "(e) Dm -2, Do -3: LOWERS >= .80": _rate(c["Do-3_Dm-2"], low) >= 0.80,
        "(f) Q3m Dr 0: DIFFERS <= .02": q3["Dr+0"]["DIFFERS"] <= 0.02,  # a 99% CI: nominal .01
        "(f) Q3m Dr -5 and +5: DIFFERS >= .90": q3["Dr-5"]["DIFFERS"] >= 0.90 and q3["Dr+5"]["DIFFERS"] >= 0.90,
    }
    return rules, all(rules.values())


def practice_rule(ref_y2: list, cmp_y2: list, ref_quit: float, cmp_quit: float):
    """Change (3): FAILS if |relative year-2 maths attempts per learner| > .02 or |relative quit share| > .10; a zero
    reference quit share with a zero comparison share is 0."""
    rv = float(np.mean(cmp_y2) / np.mean(ref_y2) - 1)
    rq = (cmp_quit / ref_quit - 1) if ref_quit > 0 else (0.0 if cmp_quit == 0 else float("inf"))
    return rv, rq, ("FAILS" if abs(rv) > 0.02 or abs(rq) > 0.10 else "PASSES")


def mfloor():
    """Spent seeds 0-4, patterns.main (the counted harness): full_q0 and space_off_q0y. The jobs' raw run files hold each
    seed's P8 (gitignored; read here in code only). Writes to the committed aggregate ONLY the paired SD of
    the matched difference and its upper bound, the practice-equality check, and F4m's rates; never a mean, a level,
    a difference of means or an I."""
    from scipy.stats import chi2
    specs = [spec("mfloor", a, c, s) for s in FLOOR_SEEDS for a, c in MATCHED_ARMS.items()]
    run_seq(specs)
    miss = [s["name"] for s in specs if load2("mfloor", s["name"]) is None]
    if miss:
        raise SystemExit(f"mfloor INCOMPLETE: {miss}")
    J = {s["name"]: load2("mfloor", s["name"]) for s in specs}
    fq = np.array([J[f"full_q0-s{s}"]["stats"][F.P8] for s in FLOOR_SEEDS])
    yk = np.array([J[f"space_off_q0y-s{s}"]["stats"][F.P8] for s in FLOOR_SEEDS])
    d = yk - fq
    s_p = float(d.std(ddof=1))
    s_up = s_p * math.sqrt((len(d) - 1) / chi2.ppf(0.05, len(d) - 1))
    pc = []
    for s in FLOOR_SEEDS:
        a, b = J[f"full_q0-s{s}"]["practice"], J[f"space_off_q0y-s{s}"]["practice"]
        qa = a["maths_quit_days"] / max(a["maths_prac_days"], 1)
        qb = b["maths_quit_days"] / max(b["maths_prac_days"], 1)
        rv, rq, chk = practice_rule(a["maths_y2"], b["maths_y2"], qa, qb)
        same = a["maths_y2"] == b["maths_y2"] and a["maths_y1"] == b["maths_y1"]
        pc.append({"seed": s, "rel_volume_y2": rv, "rel_quit": rq, "check": chk, "per_learner_identical_y1_y2": same})
    fl = json.loads((F.OUT / "floor.json").read_text())
    sd_t = F.P8_REC["sd"]
    s_o = fl["F3_pairing"]["sd_upper95"] / sd_t
    s_b = fl["F4_verdict_mc"]["s_b_used"] / sd_t  # the frozen F4's seed noise (the larger arm's 95% upper SD)
    cells, q3 = _f4m(s_up / sd_t, s_o, s_b)
    rules, ok = f4m_pass(cells, q3)
    res = {"phase": "mfloor", "seeds": list(FLOOR_SEEDS), "blinding": "raw run files (gitignored) hold per-seed P8, read only in this code; this file holds SDs, rates and practice tallies only",
           "F3m_paired_sd": s_p, "F3m_paired_sd_upper95": s_up, "F3m_in_sd_t": s_up / sd_t,
           "frozen_F3_paired_sd_upper95": fl["F3_pairing"]["sd_upper95"], "s_b_sd_t": s_b,
           "practice_check_patterns_main": pc,
           "practice_check": "PASSES" if all(x["check"] == "PASSES" for x in pc) else "FAILS",
           "F4m_n_matched": N_MATCHED, "F4m_n_frozen": 10, "attempt": 2,
           "attempt_1": "out/spacing-p8/amend2/mfloor-attempt1.json: F4m failed rule (e) at n 10 (LOWERS .53 at Dm -2)",
           "F4m_cells": cells, "F4m_q3m": q3, "F4m_rules": rules, "F4m_pass": ok,
           "seconds": {k: v["seconds"] for k, v in J.items()}}
    OUT2.mkdir(parents=True, exist_ok=True)
    (OUT2 / "mfloor.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("F3m_paired_sd_upper95", "practice_check", "F4m_pass")}))
    return res



def mfloor_diag():
    """Diagnostic for F3m's paired SD (spent seeds 0-4; raw run files hold P8, read only in code; writes SDs only): the UNYOKED
    space_off_q0 against full_q0, and the yoked against the unyoked space_off_q0. Says whether the matched pair's weak
    pairing comes from the yoke or from quitting off."""
    sp = [spec("mfloor", "space_off_q0", {"SPACE_RULE": "none", "Q0": Q0_OFF}, s) for s in FLOOR_SEEDS]
    run_seq(sp)
    g = lambda a: np.array([load2("mfloor", f"{a}-s{s}")["stats"][F.P8] for s in FLOOR_SEEDS])  # noqa: E731
    fq, y, u = g("full_q0"), g("space_off_q0y"), g("space_off_q0")
    sd = lambda x: float(np.std(x, ddof=1))  # noqa: E731
    res = {"seeds": list(FLOOR_SEEDS), "blinding": "SDs only",
           "sd_paired_unyoked_space_off_q0_minus_full_q0": sd(u - fq),
           "sd_paired_yoked_minus_full_q0 (F3m)": sd(y - fq),
           "sd_paired_yoked_minus_unyoked_space_off_q0": sd(y - u),
           "between_seed_sd": {"full_q0": sd(fq), "space_off_q0y": sd(y), "space_off_q0": sd(u)},
           "frozen_F3_sd_paired_space_off_minus_full": json.loads((F.OUT / "floor.json").read_text())["F3_pairing"]["sd_paired_diff_seeds0_4"]}
    (OUT2 / "mfloor-pairing-diagnostic.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


# ------------------------------------------------------------------------------------------- the counted run (new)
MCOUNTED_STOP_H = 6.0


def hashcheck2(label):
    F.MARK.mkdir(parents=True, exist_ok=True)
    ref = F.MARK / "hashes-amend2.json"
    now = {f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in HASHED2}
    if not ref.exists():
        ref.write_text(json.dumps(now, indent=1) + "\n")
    rec = json.loads(ref.read_text())
    OUT2.mkdir(parents=True, exist_ok=True)
    (OUT2 / f"hashcheck-{label}.json").write_text(json.dumps({"check": label, "at_start": rec, "now": now,
                                                              "match": rec == now}, indent=1) + "\n")
    if rec != now:
        raise SystemExit(f"VOID: a hashed file changed ({label})")


def registered():
    f = F.OUT / "registration-amend2.json"
    if not f.exists():
        raise SystemExit("refused: Amendment 2 is not registered (out/spacing-p8/registration-amend2.json missing)")
    r = json.loads(f.read_text())
    for k, v in r["sha256"].items():
        if hashlib.sha256((HERE / k).read_bytes()).hexdigest() != v:
            raise SystemExit(f"VOID: {k} differs from its registered hash")
    return r


def run2(workers=1):
    """The frozen refit and counted run (unchanged, at `workers`), then the matched arms on the frozen counted seeds
    followed by MATCHED_EXTRA_SEEDS (N_MATCHED seeds in all), references before their yoked arms."""
    registered()
    hashcheck2("run-start")
    rf = F.refit(workers=workers)
    frozen = F.counted(rf, workers=workers)
    fseeds = list(frozen["seeds"])
    seeds = fseeds + list(MATCHED_EXTRA_SEEDS)
    assert len(set(seeds)) == N_MATCHED and not set(fseeds) & set(MATCHED_EXTRA_SEEDS), "matched seeds overlap"
    hashcheck2("mcounted-start")
    dl = F.deadline_from(F.MARK / "mcounted_start", MCOUNTED_STOP_H)
    arms = dict(MATCHED_ARMS)
    for x in rf["rivals"]["A"]["confirmation"]:
        if x["go"]:
            arms[f"A_{x['name']}_q0y"] = {**x["cfg"], "Q0": Q0_OFF, "_YOKE": "full_q0"}
    sp = [spec("mcounted", a, c, s) for a, c in arms.items() for s in seeds]
    for _ in range(2):  # one retry of a failed job; no seed replacement
        run_par(sp, workers, dl)
    miss = [s["name"] for s in sp if load2("mcounted", s["name"]) is None]
    if miss:
        (OUT2 / "INCOMPLETE-mcounted.json").write_text(json.dumps(miss, indent=1) + "\n")
        raise SystemExit(f"INCOMPLETE matched arms: {len(miss)} missing (frozen verdicts stand; no amended reading)")
    hashcheck2("mcounted-report")
    J = {s["name"]: load2("mcounted", s["name"]) for s in sp}
    val = {a: np.array([J[f"{a}-s{s}"]["stats"][F.P8] for s in seeds]) for a in arms}
    full = np.array([F.load("counted", "full", s)[F.P8] for s in fseeds])
    off = np.array([F.load("counted", "space_off", s)[F.P8] for s in fseeds])
    pcs = []
    for a in arms:
        if a == "full_q0":
            continue
        for s in seeds:
            ra, rb = J[f"full_q0-s{s}"]["practice"], J[f"{a}-s{s}"]["practice"]
            rv, rq, chk = practice_rule(ra["maths_y2"], rb["maths_y2"],
                                        ra["maths_quit_days"] / max(ra["maths_prac_days"], 1),
                                        rb["maths_quit_days"] / max(rb["maths_prac_days"], 1))
            other = {f"domain{d}_rel_y2": (rb["all_domains_y1_y2"][1][d] / ra["all_domains_y1_y2"][1][d] - 1)
                     for d in range(len(ra["all_domains_y1_y2"][1])) if ra["all_domains_y1_y2"][1][d] > 0}
            pcs.append({"arm": a, "seed": s, "rel_volume_y2": rv, "rel_quit": rq, "check": chk,
                        "per_learner_r_y2": float(np.corrcoef(ra["maths_y2"], rb["maths_y2"])[0, 1]),
                        "report_only_other_domains": other})
    matched_ok = all(x["check"] == "PASSES" for x in pcs)
    v2m, carry, x2 = q2m(val["full_q0"], val["space_off_q0y"], full, off)
    pts = {a: val[a] for a in arms if a.startswith("A_")}
    v3m, cis3 = q3m(val["full_q0"], pts)
    if not matched_ok:
        v2m, carry, v3m = (f"VOID (practice not matched on the counted seeds): {v}" for v in (v2m, carry, v3m))
    res = {"seeds_matched": seeds, "seeds_frozen": fseeds, "frozen": {k: frozen[k] for k in ("Q1", "Q2", "Q2s", "Q3_A", "Q3_B") if k in frozen},
           "Q2m": v2m, "Q2m_carry": carry, "Q2m_detail": x2, "Q3m": v3m, "Q3m_paired_ci_vs_full_q0": cis3,
           "practice_check_counted": pcs, "practice_matched_on_counted_seeds": matched_ok,
           "combined_amended": combined(frozen, v2m, carry, v3m) if matched_ok else
           "P8 AMENDED READING VOID (practice not matched on the counted seeds)",
           "mean_full_q0": float(val["full_q0"].mean()), "mean_space_off_q0y": float(val["space_off_q0y"].mean())}
    (F.OUT / "RESULT-amend2.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res

# -------------------------------------------------------------------------------------------- identity and selftest
def _feed(h, k, v):
    """As traces/ablation_switch_tests.feed (every World field, every Generator's state); a YokeRNG hashes as its inner
    Generator, so a hooked world and an unhooked one compare on state alone."""
    if isinstance(v, YokeRNG):
        v = v.inner
    if isinstance(v, np.ndarray):
        h.update(k.encode()); h.update(str(v.dtype).encode()); h.update(str(v.shape).encode())
        h.update(np.ascontiguousarray(v).tobytes())
    elif isinstance(v, np.random.Generator):
        h.update((k + str(v.bit_generator.state)).encode())
    elif isinstance(v, (np.generic, int, float, bool, str)) or v is None:
        h.update(f"{k}={v!r}".encode())
    elif isinstance(v, dict):
        for kk in sorted(v, key=str):
            _feed(h, f"{k}.{kk}", v[kk])
    elif isinstance(v, (list, tuple)):
        h.update(f"{k}:len{len(v)}".encode())
        for i, a in enumerate(v):
            _feed(h, f"{k}[{i}]", a)
    else:
        h.update(f"{k}:{type(v).__name__}".encode())


IDENT_N, IDENT_SEED = 300, 0


def _ident_case(case: str, tmpdir: str):
    """One identity case in its own process: build + every school day (summer decay at SUMMER_AT), N 300, spent seed 0,
    Q0 -50, P8's harness OVERRIDE. Prints a JSON line: state hash and the hash of practice per (day, domain, learner)."""
    arm = "space_off" if "off" in case else "full"
    os.environ["OVERRIDE"] = F.override({"Q0": Q0_OFF, **({"SPACE_RULE": "none"} if arm == "space_off" else {})})
    import world as W
    W.N_LEARNERS = IDENT_N
    att = np.zeros((W.SCHOOL_DAYS, W.N_DOMAINS, IDENT_N), np.int32)
    _a = W.attempt

    main = {}

    def attempt(w, idx, d, *a, **k):
        if w is main.get("w"):  # the main stream only (the hooked cases also step a branch)
            np.add.at(att[w.day, d], idx, 1)
        return _a(w, idx, d, *a, **k)

    W.attempt = attempt
    rec_path = Path(tmpdir) / "full_record.npz"
    holder = None
    if case in ("record_full",):
        holder = hook(W, "record", None, IDENT_SEED)
    elif case.startswith("replay"):
        holder = hook(W, "replay", load_yoke(rec_path), IDENT_SEED)
    w = W.build(IDENT_SEED)
    main["w"] = w
    extra = {}
    asg = np.zeros((W.SCHOOL_DAYS, W.N_DOMAINS, IDENT_N), np.int32)
    for _ in range(W.SCHOOL_DAYS):
        if w.day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(w.day))
        a0, day0 = w.assigned.copy(), w.day
        if w.day == 100 and holder is not None:  # a branch never carries the hook, and draws as the inner stream does
            b = W.branch(w)
            extra["branch_plain"] = type(b.rng) is np.random.Generator
            extra["branch_draw_equal"] = bool(b.rng.random() == copy.deepcopy(holder["rng"].inner).random())
            W.school_day(b)
        W.school_day(w)
        asg[day0] = (w.assigned - a0).T
    if case == "record_full":
        save_yoke(rec_path, holder["rng"].record())
    if holder is not None:
        extra["complete"] = holder["rng"].complete(W.SCHOOL_DAYS)
    h = hashlib.sha256()
    for k in sorted(vars(w)):
        _feed(h, k, getattr(w, k))
    print(json.dumps({"case": case, "state": h.hexdigest(), "practice": hashlib.sha256(att.tobytes()).hexdigest(),
                      "assigned": hashlib.sha256(asg.tobytes()).hexdigest(),
                      "practice_maths_y2": float(att[W.SUMMER_AT:, W.MATHS].sum()),
                      "quit_days": float(w.quit_days.sum()), **extra}))


def identity():
    import tempfile
    tmp = tempfile.mkdtemp(dir="/dev/shm" if Path("/dev/shm").exists() else None)
    res = {}
    for case in ("plain_full", "plain_full_again", "record_full", "replay_full_self", "plain_off", "replay_off"):
        r = subprocess.run(["nice", "-n", "19", sys.executable, __file__, "_ident", case, tmp], capture_output=True,
                           text=True, cwd=HERE)
        lines = r.stdout.strip().splitlines()
        if r.returncode != 0 or not lines:
            raise SystemExit(f"identity case {case} failed: {r.stderr[-800:]}")
        res[case] = json.loads(lines[-1])
    s = {k: v["state"] for k, v in res.items()}
    p = {k: v["practice"] for k, v in res.items()}
    g = {k: v["assigned"] for k, v in res.items()}
    rel = lambda c: res[c]["practice_maths_y2"] / res["plain_full"]["practice_maths_y2"] - 1  # noqa: E731
    checks = {
        "determinism (two unhooked runs identical)": s["plain_full"] == s["plain_full_again"],
        "record mode is an observer (state identical to unhooked)": s["record_full"] == s["plain_full"],
        "self-yoke identity (full replaying its own schedule is bit-identical)": s["replay_full_self"] == s["plain_full"],
        "cross-yoke assignment equal to the reference, every (day, taught domain, learner)": g["replay_off"] == g["plain_full"],
        "negative control: unhooked space_off differs in assignment": g["plain_off"] != g["plain_full"],
        "cross-yoke year-2 maths attempts within 2% of the reference (N 300)": abs(rel("replay_off")) <= 0.02,
        "negative control: yoked space_off differs in state from full": s["replay_off"] != s["plain_full"],
        "negative control: yoked space_off differs in state from unhooked space_off": s["replay_off"] != s["plain_off"],
        "every main-stream school day hooked exactly once": all(res[c]["complete"] for c in ("record_full", "replay_full_self", "replay_off")),
        "branches carry no hook": all(res[c]["branch_plain"] and res[c]["branch_draw_equal"] for c in ("record_full", "replay_full_self", "replay_off")),
        "quitting off: no quit day in any case": all(v["quit_days"] == 0 for v in res.values()),
    }
    out = {"rel_y2_maths_attempts": {c: rel(c) for c in ("plain_off", "replay_off")}, "N": IDENT_N, "seed": IDENT_SEED, "days": "every school day, summer decay at SUMMER_AT", "cases": res,
           "checks": checks, "pass": all(checks.values())}
    return out


def selftest2():
    assert hashlib.sha256((HERE / "rival_spacing_p8.py").read_bytes()).hexdigest() == FROZEN_SHA, "frozen file changed"
    assert not _allowed("mfloor", 5) and _allowed("mfloor", 4) and not _allowed("mfloor", 118)
    assert not _allowed("mcounted", 100) and not _allowed("mcounted", 5)
    rng = np.random.default_rng(7)
    full = 0.87 + 0.006 * rng.standard_normal(10)
    eps = 0.003 * rng.standard_normal(10)
    off = full - 0.05 + eps
    # q2m: lowers, carried, partly carried, raises, no effect; direction never taken from abs()
    v, c, x = q2m(full, full - 0.05 + eps, full, off)
    assert v == "MATCHED: SPACING OFF LOWERS P8" and c.startswith("MATCHED EFFECT AT LEAST HALF"), (v, c)
    v, c, x = q2m(full, full - 0.01 + eps, full, off)
    assert v.endswith("LOWERS P8") and c.startswith("MATCHED EFFECT UNDER HALF"), (v, c)
    v, c, x = q2m(full, full + 0.0001 * rng.standard_normal(10), full, off)
    assert v == "MATCHED: NO DETECTABLE EFFECT" and c.startswith("NO MATCHED LOWERING"), (v, c)
    v, c, x = q2m(full, full + 0.05 + eps, full, off)
    assert v == "MATCHED: SPACING OFF RAISES P8" and c.startswith("NO MATCHED LOWERING"), (v, c)
    v, c, x = q2m(full, full - 0.05 + eps, full, full + 0.05 + eps)
    assert c.startswith("NOT ASSESSED"), c
    v3, cis = q3m(full, {"A1": full - 0.05 + eps, "A2": full + 0.0001 * rng.standard_normal(10)})
    assert v3.startswith("MATCHED RIVAL A NOT SHOWN TO DIFFER") and "1 of 2" in v3, v3
    v3, _ = q3m(full, {"A1": full - 0.05 + eps})
    assert v3.startswith("MATCHED RIVAL A DIFFERS"), v3
    assert q3m(full, {})[0].endswith("(no confirmed GO point)")
    fz = {"Q1": "REPRODUCED (I <= 3)", "Q2": "NECESSARY (spacing off leaves the band downward, as predicted)",
          "Q2s": "SPECIFIC AMONG THE TESTED ARMS (...)", "Q3_A": "RIVAL A FAILS P8 (0 of 1 GO points inside the cut; below band)"}
    assert combined(fz, "MATCHED: SPACING OFF LOWERS P8", "MATCHED EFFECT AT LEAST HALF THE ORIGINAL (...)",
                    "MATCHED RIVAL A DIFFERS FROM FULL (all 1 GO points)") == \
        "P8 SUPPORTS SPACING OVER RIVAL A AT YOKED ASSIGNMENT WITH QUITTING OFF"
    assert combined(fz, "MATCHED: NO DETECTABLE EFFECT", "NO MATCHED LOWERING DETECTED (...)",
                    "MATCHED RIVAL A DIFFERS FROM FULL (all 1 GO points)").startswith(
        "P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR")
    assert combined(fz, "MATCHED: SPACING OFF LOWERS P8", "MATCHED EFFECT AT LEAST HALF THE ORIGINAL (...)",
                    "MATCHED RIVAL A NOT SHOWN TO DIFFER FROM FULL (1 of 1 GO points)").startswith(
        "P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR")
    assert combined({**fz, "Q2": "LOWERS BUT STAYS IN BAND"}, "MATCHED: SPACING OFF LOWERS P8", "MATCHED EFFECT AT LEAST HALF",
                    "MATCHED RIVAL A DIFFERS").startswith("P8 DOES NOT SUPPORT")
    print("selftest2 verdict strings: PASS")
    idn = identity()
    print(json.dumps(idn["checks"], indent=1))
    assert idn["pass"], "identity FAILED"
    print("selftest2 identity: PASS")
    return idn


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    cmd = argv[0]
    if cmd == "job":
        job(json.loads(argv[1]))
    elif cmd == "_ident":
        _ident_case(argv[1], argv[2])
    elif cmd == "selftest":
        F.selftest()
        F.selftest_pipeline()
        selftest2()
    elif cmd == "selftest2":
        selftest2()
    elif cmd == "identity":  # the identity checks, written to out/spacing-p8/amend2/identity.json
        idn = identity()
        OUT2.mkdir(parents=True, exist_ok=True)
        (OUT2 / "identity.json").write_text(json.dumps(idn, indent=1) + "\n")
        print(json.dumps(idn["checks"], indent=1), "\nPASS" if idn["pass"] else "\nFAIL")
    elif cmd == "mfloor":
        mfloor()
    elif cmd == "mfloor_diag":
        mfloor_diag()
    elif cmd == "run":
        run2(workers=int(argv[1]) if len(argv) > 1 else 1)
    else:
        raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    main(sys.argv[1:])
