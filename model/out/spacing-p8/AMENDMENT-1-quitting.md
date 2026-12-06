# rival_spacing_p8.py, Amendment 1 after the freeze: a quitting-held-equal pair for Q2 and Q3 (draft; stopped at its own check)

Written 12 Nov 2026 (Denver) by an agent with no part in the frozen test or in the quitting check that stopped its
registration. The frozen file (sha256...) is not edited: this amendment would add arms
through a new file, `rival_spacing_p8_amend1.py`, which imports the frozen module and adds the arms. That file was
not written, because the amendment's own precondition, change (3) below, failed on spent seeds. Prior, committed
alone before any run: `out/ledger/prior-p8-amend.json`.

**Status: NOT REGISTERED. STOPPED at change (3).** Nothing ran on seeds 118-[sealed] No model value of P8_pre_post,
P8_pre_post_dis or P8_pre_gain was computed or read. No review was run, because an amendment that fails its own
precondition is not one anyone is asked to adopt (brief: "if the new pair still fails it, STOP").

Numbering: the frozen file already carries Amendments 1-7, all written before the freeze. This is the first
amendment after the freeze; it is called Amendment 1 (post-freeze) to match, and would sit in the record as
Amendment 8 of the file.

## Why an amendment is needed

stopped P8's registration: quitting is not held equal across its arms. Over year 2 (the window between P8's two
sittings) space_off practises 3.1% less maths than full and ends 14% fewer practised days by quitting (spent seeds
0-9, N 1,500; `out/audit/at4r-p8-register-2026-11-11.md` section 3). The rule written before that check was
"MOVABLE BY QUITTING if practice volume differs by more than 2% or quitting by more than 10% relative"
(`out/ledger/prior-at4r-p8-register.json`). Both fired. The design evaluator had already shown a simulated spacing
advantage disappearing once quitting was switched off (spaced vs massed at 30 days +.016, -.001 with quitting off;
[`evaluator/out/a-spaced-retrieval.md`](../../evaluator/out/a-spaced-retrieval.md); a working note not in this repository section 0). P8's arms do not share the
evaluator's design artefact (no arm sets a session length or quit input), but a contrast that runs partly through a
quitting difference is not a single-mechanism contrast.

## Change (1): a quitting-held-equal pair added to Q2 and Q3

Choice: **(a) quitting off in every arm of the pair**, by `Q0 = -50` (the intercept of `world.quit_chance`'s logit;
default -4.0). world.py has no separate QUIT switch; `Q0 -50` is the evaluator's `no_quitting` arm. The largest
other terms of the logit (error run x Q_RUN 0.5, ability attribution x Q_AB 1, the climate and goal terms) do not lift
it anywhere near 0: measured, no practised maths day ended by quitting in either arm on any of 10 spent seeds. The quit draw
(`w.rng.random(len(failed))`) is still made, so the switch adds no draw and removes none.

New arms (each paired by seed with every other arm):

| arm | OVERRIDE added to the frozen arm | pair |
|---|---|---|
| full_q0 | Q0=-50.0 | Q2-held, Q3-held reference |
| space_off_q0 | SPACE_RULE=none, Q0=-50.0 | Q2-held |
| rival A GO points, q0 | the confirmed GO point's constants plus Q0=-50.0, not refitted | Q3-held |

Why (a) and not (b), replaying the full arm's per-learner quit times in the comparison arm:
- (a) is an existing switch read at import, needs no new code path, and is the arm the evaluator used, so the two
  results are comparable. (b) needs a re-implementation of `school_day`'s slot loop in a new file (the quit decision is
  drawn inside it only for failed attempts, so a learner whose replayed quit slot is a success in the other arm has no
  decision to replace), which copies frozen simulator logic into a study file.
- Neither equalises practice volume. The volume gap does not come from quitting: with quitting off in both arms it is
  wider (4.6%) than with it on (3.1%), because it comes from the mastery-policy assignment (2 items a day, plus 2 when
  yesterday's accuracy was below .55) and optional practice, both of which respond to each arm's own accuracy and
  beliefs. Quitting narrows the gap (full loses 12.8% of its practice to quitting, space_off 11.0%). Replaying full's
  quit times would impose full's 12.8% loss on space_off and leave the assignment gap, so (b)'s gap is expected near
  (a)'s.

What each costs in realism:
- (a) removes a behaviour the model carries for every learner (about a fifth of practised maths days end by
  quitting) and raises year-2 maths practice by about 13% in full. The full_q0 arm is therefore not the model P8's
  band was set for: Q1 is never judged on it, and the held-equal pair reports a paired difference, not a band verdict.
- (b) keeps the full arm as it is and realistic quitting volume in the other arm, but quitting there no longer responds
  to that arm's own errors, attributions or value, which is a change to the comparison arm's learner model of its own.

Which pair carries the verdict (stated before any counted value): **the held-equal pair carries Q2's and Q3's
direction**, the original pair keeps its frozen strings and is reported beside it. Pre-stated readings:
- Q2-held, from the paired difference d_q0 = space_off_q0 - full_q0 (99% paired CI, as Amendment 4):
  "HELD-EQUAL: SPACING OFF LOWERS P8" (CI upper < 0); "HELD-EQUAL: NO DETECTABLE EFFECT" (CI includes 0);
  "HELD-EQUAL: SPACING OFF RAISES P8" (CI lower > 0).
  Against spacing: Q2 NECESSARY or LOWERS on the original pair with "NO DETECTABLE EFFECT" or "RAISES" on the held-equal
  pair reads "CARRIED BY QUITTING"; so does a held-equal mean difference below half the original pair's mean
  difference with the held-equal CI including half the original's point estimate ("CARRIED PARTLY BY QUITTING").
  For spacing: the held-equal CI excludes 0 downward and its mean is at least half the original's.
- Q3-held: each confirmed rival A GO point re-run with Q0 -50 (not refitted), paired with full_q0. The frozen Q3 string
  is decided on the original pair. Against spacing on the held-equal pair: a rival A point whose paired difference with
  full_q0 has a 99% CI including 0 ("RIVAL A INDISTINGUISHABLE WITH QUITTING HELD EQUAL"), whatever the original pair
  read.
- Change (4) below: these strings add a reading; they change what a pass means for Q2 and Q3, and say so.

## Change (2): rival A and NO_DECAY

Rival A was defined (Amendment 3 (1), Amendment 5 (1)) before world.py had NO_DECAY (landed, used
). It is SPACE_RULE "none" with KC_HALF and FLOOR_FRAC refitted: no spacing benefit through component
half-lives, forgetting kept and refitted. NO_DECAY 1 switches forgetting off (decay_to leaves recall and
familiarity unchanged). That is the opposite of rival A's claim (forgetting only, no schedule effect on half-lives),
so **rival A should not be built on NO_DECAY, and its definition is not changed**. What NO_DECAY settles is the
earlier worry Amendment 3 (1) recorded: rival A was never built on `no_forgetting` (KC_HALF 1e6), which does not stop
forgetting, and that is still true. One consequence is recorded, not acted on: found P8_pre_post moved by
NO_DECAY (z -9.9), so forgetting itself moves P8 strongly; rival A's refit of the forgetting constants therefore has
real leverage on P8, which is what makes Q3 a live test.

## Change (3): the practice-equality check, re-stated for the held-equal pair

Pre-stated (here, before the re-measure was read): the rule of `prior-at4r-p8-register.json` applied to
space_off_q0 against full_q0, spent seeds 0-9, N 1,500, the main stream as patterns.main runs it. Volume: maths
attempts per learner in year 2 (the window between the two sittings), relative to full_q0, mean over seeds; the
whole-run figure (years 1 and 2) is reported beside it. Quitting: share of practised maths days ended by quitting,
relative. FAILS if |volume difference| > 2% or |quitting difference| > 10% relative. If it fails, STOP: no review, no
registration, no counted run.

Result (independent re-measure, `out/spacing-p8/amendment1-practice-check.json`; counter script in the agent's
working copy, read-only wrapper on world.attempt, no test scored): **FAILS on volume.**

| pair (spent seeds) | year-2 maths attempts per learner, ref / cmp | relative volume, year 2 [seed range] | relative volume, whole run | quit share ref / cmp | relative quitting | check |
|---|---:|---:|---:|---:|---:|---|
| space_off_q0 vs full_q0 (0-9) | 649.3 / 619.3 | -4.6% [-4.9%, -4.4%] | -4.2% [-4.3%, -3.9%] | 0 / 0 | 0 | FAILS (volume) |
| space_off vs full (0-1, cross-check) | 574.5 / 555.4 | -3.3% | -2.6% | .205 / .179 | -12.9% | FAILS (both) |

The re-measure reproduces the earlier check to every printed digit (same world.py). Per learner, year-2
practice in the held-equal pair correlates .83. Holding quitting equal removes quitting's part of the contrast and
leaves a larger practice gap, which is not quitting's. By the brief, the amendment stops here.

## Change (4): what a pass means

Any change to the pass statistic changes what a pass means (PROCESS 46). Change (1) adds verdict strings that can turn
a frozen Q2 NECESSARY or a Q3 RIVAL A FAILS into "carried by quitting", so it changes what a pass means for Q2 and Q3:
under it, "P8 SUPPORTS SPACING OVER RIVAL A" would also need the held-equal pair to read "SPACING OFF LOWERS P8" with
at least half the original size, and no rival A point indistinguishable from full_q0. The frozen statistic
(P8_pre_post, the band, the cut, the CI level, TAU, the seeds) is unchanged. This amendment is not registered, so none
of this is in force.

## What would let P8 go forward (for the main session; not done here)

The practice gap that fails the check is not quitting's: it is the dose difference that comes from the mastery-policy
assignment and optional practice responding to each arm's accuracy. Whether that dose difference is part of the
spacing mechanism's own consequence (spacing raises retention, so accuracy, so assignment, so practice) or a second
path to be held equal is a definition of the mechanism, not a check result; deciding it after seeing 4.6% changes
what the rule meant, so it is the main session's and David's decision, not this amendment's. The options are listed
in the agent's report.
