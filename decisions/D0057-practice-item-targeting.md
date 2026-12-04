# D0057 Targeted practice items and composite readiness (switches, off)

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer. Two switches, off by default: off, every
output is byte-identical (`checks/test_prac_sel.py`; the fast tier's IDENTITY passes).

**Why.** The curriculum's practice accuracy (school_day, every attempt, N 500, 360 days, spent seeds 0-3) is .50 on
the release base (.46-.50 with R5 off). First-attempt accuracy in real tutor and homework practice is .74-.87 (three
spent corpora: ASSISTments 2015 skill builders, KDD Cup Algebra I and Bridge to Algebra 2006-07, learner-weighted), and
Rosenshine (2012, *American Educator* 36(1), p. 17) reports 73-82% in fourth-grade mathematics classrooms, with about 80%
as the optimum. Low accuracy starves the success-gated memory rules and caps interleaving.

**Diagnosis.** (1) A third of the curriculum's slots are composite items scored once (.25-.28 correct), where a tutor
scores per step; single-component items read about .60. (2) `choose()` assigns composites whose components include the
one taught that day, and `short_item()` draws items uniformly whatever the learner's level. (3) Most of the gap is where
learners are when they practise: a median theta/limit of .44 under the lockstep curriculum (accuracy .87 at .8-1.0).
Item selection cannot close that part: an oracle that always gives the easiest item reaches .66.

**What changes.** `PRAC_SEL` 1: each short practice item is drawn among the `PRAC_M` (4) school items whose predicted
success, from the learner's ability plus noise of SD `PRAC_NOISE` (.5 logit, its own stream), is nearest `PRAC_P` (.80);
2: from the class mean ability. The world's main stream is drawn exactly as often. `COMP_READY` 1: composites only on
hyperedges whose components are all below the one taught now.

**Evidence (spent seeds 0-3).** Both on: curriculum accuracy .585-.593 on the release base (+.08), +.08 with R5 off.
In the design evaluator (KAP and IL designs at the release base): practice accuracy .31 -> .43, the review's first
success .31/.26 -> .45/.34 (gap 1/gap 8), M1's gap-8 minus gap-1 delayed check +.009 -> +.016, procedure accuracy at
the IL check .325 -> .346.

**Why off.** On the release base the candidate is not no-worse on the fast targets (4 seeds each): C4S_gap .107 -> .084
and C4S_bottom .507 -> .531 (both already outside their bands, now further), P5_item_repeat .057 -> .088 (in band; .122
with R5 off, a near miss); P13_summer_loss .28 -> .33 (in band). Turning it on is a base change, for the release
decision, after the C4S rows are reread on the R5-on fast tier.

**Rivals, not adopted.** Class-mean targeting (`PRAC_SEL` 2) gives the same lift; a narrower choice (`PRAC_M` 2, noise
.3) +.03 more at a cost in item variety, unsourced; lowering `CHOOSE_COMPOSITE` changes the unit scored rather than
learners' success.
