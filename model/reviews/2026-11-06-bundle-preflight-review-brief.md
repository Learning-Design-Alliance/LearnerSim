# Brief: independent review of the bundle pre-flight registration (rig 3b), before the seal opens

For the main session to give to a fresh agent (PROCESS §7, 36, 38; `reviews/REVIEWER-BRIEF.md` is the template).
Written 6 Nov 2026. The reviewer judges the rule and the code as if no run existed. Sealed outputs exist and must
stay unread.

---

You are an independent reviewer of a pre-registration for a learner-model estimator's pre-flight check (rig 3b) on
spent data, before a re-flight on an untouched corpus. Be adversarial: find anything that would make the planned
GO/NO-GO meaningless, decided in advance, biased, unable to fail, mis-matched to the flight it predicts, or able to
leak sealed outcomes before approval.

**Context, pasted (do not look it up):** flight 1 flew on KDD Cup Bridge to Algebra 2006-07 and failed: the
next-answer clause N1 missed (lower CI of E3 minus Best-LR on unassisted answers -.0211 against -.02), calibration N3
missed (recalibration slope .863), retention missed. The miss was traced to items with fewer than 30 training rows,
which the estimator set to their component centre. The bundle now proposed: (1) empirical-Bayes pooling of sparse
items, `estimator.calibrate(item_pool=("eb",1))`; (2) an exact iAFM fit in the harness (`HARNESS_IAFM_EXACT=1`);
(3) a no-carry effort state (`STATE_HL_SHORT=0.001`); (4) a gap term (`gap_term="step+dose@all"`: a session-start step
plus a monotone dose in log(1+days)) included only if a separately registered floor at the observed dose size passes.
Bridge 2006-07 is now spent; the re-flight will use half A of KDD Cup Algebra I 2006-07, never opened.

**Read:**
- the registration: `model/reviews/2026-11-06-bundle-preflight-registration.md` (all of it;
  it quotes some development numbers from spent data and says so: judge whether any of them lets the rule be tuned to
  its own outcome);
- the process: `PROCESS.md` §7, §9, §10, 28, 36, 38, 39, 40; `PLAYBOOK.md` §4.4, §5d-5e;
- the flight-1 rule it restates: `a separate study` up to (not including) any results
  or "Notes after the verdict" section.

**You may read the code:** `preflight2.py` (all, especially the seal check and `--score`), `reflight_split.py`,
`estimator.py` (`calibrate` and the `item_pool` and `gap_term` paths), `shared/semisynth.py`,
`score_overlay1.py` (the seal pattern), `rent.py` and `shard.py` (only if the registration's compute uses them),
`checks.py` (`StateEstimator`).

**Do not open:** anything under `out/sealed/`, the working copy's `preflight2/sealed/`, `out/ledger/`, any other
review or result file, git history, or anything under a private research folder of the programme. Never print environment values
(PROCESS 41). Never open KDD Cup Algebra I 2005-06, Algebra I 2006-07, Algebra 2008-09 or Bridge 2008-09.

**Questions to answer, among any you find:**
1. Can each GO clause fail on plausible data? Is any a near-tautology?
2. Do the bundle's flags and the criteria match what the re-flight will actually run and score?
3. Is the gap-term condition (floor PASS -> term in, retention gates; FAIL -> term out, retention reported) sound, and
   can the seal be opened in the wrong state?
4. Are the semi-synthetic worlds (and the "half of Algebra I 2006-07" shape, inferred from file sizes only) fit to
   rehearse the re-flight, and is anything about the untouched corpus learned improperly?
5. Is the split rule deterministic, outcome-blind and fixed before use?
6. Are the convergence remedy and every other re-fit fixed before reading?

**Write** `model/reviews/2026-11-06-bundle-preflight-registration-review.md`: findings as
blocking, major or minor, each with a fix; then one verdict line, exactly one of `Verdict: APPROVED`,
`Verdict: APPROVED WITH CONDITIONS` (list the conditions), or `Verdict: NOT APPROVED`. Commit it with a plain message
(no model identifiers) and push to the current branch with retries; never delete a git lock in use. Do not edit the
registration or any code.
