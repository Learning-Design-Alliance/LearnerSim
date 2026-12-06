# Review: response model, step 3 (answer kinds on multiple choice), 2026-10-31

DRAFT at the end of PREREGISTRATION.md. `checks.py`: 15 OK (1 skipped). Diffed reference vs step-3 file.

**1. Same rule? Yes. Elimination and the intuitive fragment are consistent with the other paths. Chance is not counted twice.**
`answer_kind` (world.py:1459-1461) passes `FAM_REC, w.fam[idx, k], 1 - w.lure[item]` in the same order as
`answer_short` (1437) and `test_score` (1828). It uses the same eta as `answer_short`, without `mem` or `notice`,
and agrees with `attempt`'s pre-multiplied `fam_f` (1123, 1139) to rounding. The intuitive fragment overrides any
right answer, guessed or recognised ones included: `np.where(fired, 1, …)` (1466). `answer_short` does the same
(`y & ~intuitive_fires`, 1441), and so does `attempt` (`& ~miserr`, 1218). The elimination branch (1464-1465)
matches `attempt`'s `pick` (1219-1222). It only splits wrong answers between the lure and the other options, so
chance enters P(right) once. The old code was the inconsistent one: it left out the 1/4 of guesses that land on
the right option. Two tensions remain, both shared with `attempt` and neither new: partial knowledge narrows wrong
answers onto the lure but never raises a guess above .25, and the lure weakens recognition but not elimination.
"No random draws added" holds. In the diff, only EE, HC1, KP-a/b/c/g and RF1 statistics move.

**2. Are the refactors exact? Yes, bit for bit.** `observed` (response.py:22-27) with one factor computes
`0.25 + 0.75 * (p + (1 - p) * FAM_REC)`. That is the old `_retrieve` line, operation for operation
(patterns.py:1182), since `1 - 0.25` is exactly 0.75. With no factors it computes `0.25 + 0.75 * (p + 0.0)`, and
`p + 0.0 == p` for p in (0, 1), so it matches the old EE line (1242). Both inputs are float arrays, so `np.where`
changes neither shape nor dtype. The reproduction claim follows from the code.
Not disclosed: both stay off the full rule. `_retrieve` recognises with FAM_REC alone (no familiarity or lure); EE's
confidence lacks the recognition its answer now has; HC1's confidence (1085-1086) is a raw logistic with no format.
Step 2 made `judged` see the observed p; these three are outside that rule and the regex guard.

**3. Code grounds versus tuning: the code argument suffices. The source argument is partly wrong and is not what the code implements.**
The code argument is enough by itself: v6a puts recognition on every MC answer, and one item should answer the same
whichever harness asks. The draft's FCI argument fails harness by harness. KP-b/c/g (Bao & Redish, K1 §3.2) are MC,
and the notes record raw response shares by model with no guessing correction, so guessing belongs; but the FCI has
five options (DIFFICULTY-SOURCES.md:151), and `CHANCE_MC` = .25 is above its chance level. KP-a's school-framed arm
was an open-ended exam (constructed response); only the everyday arm was the MC FCI (K16:80-81). For HC1
(Butterfield & Metcalfe 2001) the repo has the abstract only (I3:228-233); from background knowledge, unverified,
the items were general-information questions with typed short answers, i.e. constructed response. RF1 (Schroeder
& Kucera 2022): abstract truncated (L1:483), outcome formats not read. EE (Eedi) is four-option MC, and only
`ee_check` filters to `item_mc` (patterns.py:1239).
Item format is drawn at random per item, independent of trap or framing (world.py:729-732, MC_SHARE .6). Per-item
`item_mc` therefore does not give each harness its source's format: about 40% of KP-b's FCI-like items are
constructed response. As the step-2 review found, this is pre-existing and not a reason to withdraw, because
`observed` never adds recognition to constructed response. It does mean the FCI sentence should not be the grounds. The tuning disclosure is one-sided. KPbT_weak_n [sealed] → [sealed] falls **below** its band ([sealed]-[sealed]); it was in band on
4/4 seeds at .436, so "toward its floor" understates it. KPbT_strong .541 is still below .55, so KP-b still fails
on seed 0. EE2_S middle third .631 → .717 moves further out of .38-.58. EE1_top_over_bottom .263 → .228,
EE3_popular/other and the retired KPb_* names also move, undisclosed. Step 3 swaps one failing arm for another
rather than rescuing KP-b, so the tuning risk is smaller than the draft fears.

**4. Disclosure and adoption plan: incomplete.** "As steps 1-2 were" needs to be spelled out. (a) Set
`RESP_RECOG_KIND = 1` and check that the committed default reproduces the step-3 file on every shared statistic;
record the switch state in the output. (b) Add a checks.py test that `answer_kind` passes FAM_REC × fam × (1 − lure)
to `RSP.observed`, patched as at checks.py:173. (c) Make a new reference, keeping the old runs as `*-prestep3`;
rerun the wind tunnel on seeds 0-4 and the full base on seeds 0-8. (d) Mark KP-a/b/c/g, RF1, HC1 and EE as
pre-step-3 wherever they are reported: status, diagnostics, history, `design_checks.py`, `explore_confidence.py`:31,
and the step-2 re-baseline's KP-b **Fails**. (e) Pre-commit that the seeds 1-4 KPbT reading after step 3 is KP-b's
verdict, whichever way it falls.

**Verdict: PASS WITH CHANGES** (1) Ground the change on the code argument alone; replace the FCI sentence with the
per-harness formats above, and queue a registered "harness formats as their sources" change (KP-b/c/g MC with five
options, KP-a school arm constructed response, HC1 and RF1 after their methods are read). (2) Correct the disclosure:
weak_n leaves its band, the EE1/EE2/EE3 and old KPb_* values move, and KP-b still fails on seed 0. (3) Disclose that
`_retrieve`, EE confidence and HC1 confidence remain off the full rule; queue them as step 4 or justify them.
(4) Add (a)-(e) to the adoption plan.
