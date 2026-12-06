# Independent pre-registration review: flight 1 pre-flight (rig 3b), attempt 2, before counted seeds 62–66

Reviewer: claude/unspecified (independent subagent, no part in the work), 5 Nov 2026 (Denver). Brief:
`reviews/2026-11-05-flight1-preflight-review-brief.md`, plus the main session's four priority questions (the scorer fix,
the BASE-FAIL override, P8 at the sourced OCC_SD, everything else).

**Verdict: APPROVE WITH CONDITIONS.** Run the counted registration on seeds 62–66 once conditions 1 and 2 are met. Both
are report-only additions or disclosures: neither changes the pass/fail rule, a band, a constant or a seed. Conditions 3
and 4 apply to the write-up of the counted result, not to the run.

## What I read, and a disclosure

Read: registration §1–§8 and Amendment 1 (A1–A6); decisions ––;
`score_flight1.py` (all of it); `score.py` (`Counted`, `Spec`, `calibration_rows`, `edge_rows`, `go_rows`, `seq_rows`,
`seq_state`, `go_verdict`, `counted_rule`, `apply_target_registry`, `run`, `go_cli`, `go_precheck`); `precheck.py`
(docstring, `run`, `verdict_of`, `text`, `log`, `check`, `spec_rows`); `patterns.py` (`parallel_rel`, `occ_retest`, the
P8 and HARNESS lines); `world.py` (`OCC_SD`); `constants.yaml` (`OCC_SD`); `a working note not in this repository`; `targets.py`
(`STAGED_HELDOUT_1`, `STAGED_AUDIT_C2P8`); `roles.py` (`needs_david`); the four source and band files the brief names;
`out/audit/iafm-floor.json` (synthetic worlds only); `out/flight1-gated-rows.json` (names only); PROCESS §9, §10, §15,
28, 34; PLAYBOOK §4.4, §5d, §5e.

From `out/ledger/process.ndjson` I extracted only the two flight-1 precheck events' verdict, row names and run reason, to
answer question 2. From git I read only commit times, the diff of `score_flight1.py`, and names-only history (for
`out/*f1occ*`: which commit first added a file, not its contents).

**Disclosure.** When I read the registration I went past the line where §8 ends and read §9, attempt 1's result. The
brief told me not to. §9 holds attempt 1's spent-seed reads (C1 −[sealed], C2 [sealed], P8_pre_post_dis [sealed], the effort rows).
Every one of them is also quoted, or implied, in A6, in, or in the precheck run reason, all of which I was
told or needed to read. So the breach adds nothing I would not otherwise have seen, but it is recorded. I read no
attempt-2 output and no `flight1-*go*`, `consolidate/`, `patterns-*` or `explore-selfconcept-*` file. I opened nothing
under any of the programme's private research folders. Calculations are in `<working copy>/specreview/calc/` (`bands.py`, `repro.py`,
`repro_direct.py`). Every Python I ran blocked `Path.write_text`, and no repository file changed.

Wiki (PROCESS 25): queries "transient error test-retest occasion variance", "additive factors model learning rate per
opportunity", "fall spring achievement test correlation stability". Page used as an index:
`claim/map-growth-reliability-095-subject-and-interval-variation`. It points to the MAP technical report that both the
P8 band and the OCC_SD note already cite, so there was no new evidence.

## 1. The scorer fix: a genuine routing bug, fixed minimally. It routes the registered rule and does not change it

**The bug is real.** Reproduced with the real modules (`calc/repro.py`). The script executes `score.py` as `__main__`
(as `python3 score.py --go score_flight1` does), imports `score_flight1` the way `go_cli` does, and evaluates synthetic
numbers. In the test case the null passes the band, and the candidate is in band on 5/5 but above the null on only 2/5:

| | `score.counted_rule` wrapped | `__main__.counted_rule` wrapped (what `run()` calls under `--go`) | C1-like synthetic test via `__main__` |
|---|---|---|---|
| fix lines removed | yes | **no** | **fail** (base-null rule applied) |
| repository file | yes | yes | pass (floor-null rule) |

Mechanism: `score.py` running as `__main__` is a second module object. `score_flight1` does `import score as SC`, which
loads a third copy, `score`, and patches `SC.counted_rule`. `go_cli` then calls `__main__.run`, whose global
`counted_rule` was never patched. `FloorNullBand` survives `apply_target_registry` (verified: the band types after the
registry are `FloorNullBand` for both IAFM keys and `tuple` for P8). So the only lost behaviour was `use_null=False`.

**The fix is complete for every path.**
- `--go` (full and `--sequential`): patched. `seq_state` never calls `counted_rule`, so the sequential stop was never
  affected.
- `--stage-a` and the counted run `python3 score_flight1.py`: `__main__` is `score_flight1`, and one `score` copy is
  loaded (`calc/repro_direct.py`: copies of score loaded `['score']`; `run()` resolves `counted_rule` from `score`, wrapped).
  The counted path was never affected.
- The other monkeypatches do not have the two-copies problem.
  - `TR.load = staged_registry` patches the single `target_registry` module, which `__main__`'s `apply_target_registry`
    imports locally. Verified: `TR.load is staged_registry`, and `P8_pre_post_dis` is in the registry seen from
    `__main__`.
  - `T.CORRECTED.update` and `T.STAT_IN_DOUBT[...]` mutate the single `targets` module in place, and `T._CURRENT` is
    reset. Verified: `__main__.T is score.T`, and `__main__` sees IL1_d1's staged band ([sealed], [sealed]).
  - No module-level value in `score.py` is derived from `T.current()` before the patch.
  - Nothing on the scoring path imports `score_flight1` a second time by name. A second copy would have broken the
    `isinstance` test, because the wrapper passes `tuple(band)` on.
  - No other scorer uses the `SC.x = ...` pattern.

**The fix changed nothing but routing.** `git diff -- score_flight1.py` is the six-line hunk above,
three lines of it comments. The wrapper passes identical arguments to every non-`FloorNullBand` test (P8, every
near-null and matched-arm re-score), so only C1 and C2's null-first condition moved. `score.py`, `targets.py`,
`targets.yaml`, `target_registry.py`, `target_grades.py`, `precheck.py`, `staged_check.py`, `patterns.py`, `world.py`,
`iafm.py`, `constants.yaml` and `a working note not in this repository` have no change from an earlier commit (the attempt-2 amendment, 12:32 UTC) to `HEAD`.

**The rule predates every outcome.** `FloorNullBand` and `use_null = False` entered in an earlier commit (10:23 UTC), together
with registration §2's text. Attempt 1's first outputs are in an earlier commit (10:38 UTC; §9 and the registry record name it),
and an earlier commit is its ancestor. The direction bands now read, C1 (−∞, 1.109] and C2 [0.005, ∞), entered `targets.py` in
an earlier commit (12:15 UTC), from `blind-bands-C1C2.yaml` (12:03) and `blind2-iafm.yaml` (12:10). No `out/*f1occ*` file is in
any commit at or before an earlier commit. The first is in an earlier commit (12:40). Stage A in-process, under the same rule, is
what disagreed with the first `--go`. That is the bug's signature, not a reading chosen afterwards.

**Ruling.** This is a genuine bug fix that routes a pre-registered rule, which the brief allows. It is not a change to
the rule. The NO-GO it overturned came from a path that silently scored C1 and C2 under a rule the registration
expressly did not adopt. That rule was in any case incoherent for these clauses: it asks the candidate to sit *above*
the base on 4/5 seeds, `direction = +1`, on a clause about sitting *below* mastery, when both arms carry the same
learning mechanism.

**The null rule itself.** I redid arithmetic from `iafm-floor.json` (sha256 …1341, matching the blind
file):

| Test | Null world (10 fits) | m | s | edge = m ± t.99,9 · s · √1.1 | rounded |
|---|---|---|---|---|---|
| C2 dir | F4 no learning | 0.0000895 | 0.0015332 | 0.0000895 + 2.82144 · 0.0015332 · 1.04881 = 0.0046265 | 0.005 |
| C1 dir | F5 mastery | 1.360947 | 0.084934 | 1.360947 − 2.82144 · 0.084934 · 1.04881 = 1.109615 | 1.109 |

Checks: F4 and F6 fail C2 10/10, and F5 fails C1 10/10. The planted-effect worlds pass (F2_theta1 9/10 on C1, all others
10/10). The edge is a one-run 99% bound, while the counted rule needs 4/5 seeds plus the pooled mean. So a null world
passing the counted test is negligibly likely, and replacing the base re-run with the floor's null worlds does not let a
test through that the programme's null-first rule exists to stop. quote of C2 values cannot steer a bound
computed from null worlds alone, and blind2 re-derived it blind. **The bands are not compromised.**

## 2. The BASE-FAIL override on the four effort rows: sound

Logged reason (`process.ndjson`, precheck PASS event): the four rows (V8E_r_effort_pre, V8F_TE1, V8F_TE3, V8E4_PF2) are
calibration rows of the value stack, which the candidate carries and the base does not. On attempt 1's candidate (same
stack, spent seeds 0–4) all four were in band. The first precheck event shows BASE-FAIL with no reason, and the job
stopped as intends. The override is factually right:
- each row is tuned by a V8F/V8E constant that the candidate's switches set (`tuned_by`: V8F_AV, V8F_BI, V8F_BV, all
  owned by effort-state);
- `base-f1` has none of those switches, so it is the wrong reference for these rows;
- the override only permitted runs, and the GO pass then measured the rows against their bands and the margin.

Two weaknesses, neither blocking:
- **(a)** The reason rests on attempt-1 reads at OCC_SD 0. It does not address A6's own warning that OCC_SD adds test
  noise to test-read rows, and V8F_TE1_r_effort_score and V8F_TE3 read test scores. The GO measured this, so it is moot
  for the decision.
- **(b)** mechanism for exactly this case is a declared fix, not free text. Declaring the value-stack switches in
  `CANDIDATE_FIXES` for these rows, or teaching the precheck that a calibration row fitted by a candidate switch is not a
  base-fail, would make the reason checkable (minor).

## 3. P8 at the sourced OCC_SD: fixed from the source first, and scored once

- **Order.** The source note is an earlier commit (12:26 UTC). OCC_SD = 0.32 entered `constants.yaml` and `score_flight1.py` in
  an earlier commit (12:32), with the amendment. No attempt-2 output exists before 12:40, and no constant or scorer change
  follows 12:32 apart from the routing fix.
- **Scored once.** The first `--go`, the re-score after the fix and the stage-A and sequential reads all read the same
  runs at the same constant. Re-reading after a routing fix is not re-tuning, and nothing was re-run at another value.
- **Mapping f → OCC_SD.** Sound as algebra. OCC_SD·z is added to every item logit of a sitting, as the person term is,
  so the share is preserved under the link. 1.28·√(.06/.94) = 0.323 (range 0.225–0.377 for f .03–.08), and I reproduced
  two of the f values: Al-araida .040/.535 = .075; easyCBM grade 6 form 6 .006/.102 = .059. f ≈ .06 is the centre of
  the child G-studies, so a reasonable reader would pick it.
- **The harness check is a faithful version of the sources' design.** `parallel_rel` and `occ_retest` share one sitting's
  occasion z (stream `[seed, 9971, calendar day, domain]`), so same-day forms treat occasion as true variance, as MAP's
  marginal reliability does. Five school days later a new z is drawn, as in the 1–2-week G-studies. The drop includes
  real change over the week, as the sources' retests do. The check is on 40-item forms at P8's own pre time point, so it
  is on P8's scale.
- **Could the check pass while OCC_SD is the wrong size for P8?** Only within the check's width (OCC_SD about 0.22–0.37
  passes), and at P8's post time point, where a larger person variance lowers f for the same OCC_SD. P8 is then judged
  in the source's own disattenuated metric, so this residual is the soft grade the constant already carries, not a
  mismatch.
- **Independence from P8.** Two qualifications to disclose, neither disqualifying:
  - **(i)** The source agent read the constants note's screen value 0.3, which was chosen with P8 in view, before
    searching. The agent says so.
  - **(ii)** The f range's ceiling uses the MAP Growth technical report: Table 7.10 winter–spring against Table 7.7.
    P8's band comes from the same tables (the fall–spring column). That is a shared source, and (R_eq − r)/R_eq is one
    minus a disattenuated retest r.
  - What protects the test: the point value .06 comes from the G-studies and the adult estimate, not from MAP (without
    MAP, f is still .06–.065). And by A6's own numbers (latent .959 at OCC 0), P8_dis ≈ .959(1 − f) stays inside
    [.872, .922] for every f from about .04 to .08. So neither the anchor nor the shared table decides the outcome
    within the sourced range.

## 4. Everything else

- **Scope.** Recomputed `gated_rows` live: 49 gated and 23 report-only. Identical to the frozen file, cone
  included, and the file holds no number.
  - "Owners, not reach" is defensible: reach gates everything, as §3 says.
  - V8E4_PF2_value_direct is gated through V8F_BV, which `mechanisms.yaml` gives to effort-state. That is consistent
    with the effort equation owning β_v, and it is the rule working as written.
  - No row is wrongly in or out.
- **Counted tests.** The registry with keeps exactly C1 dir, C2 dir and P8_pre_post_dis. C1 and C2 are tested
  through `FloorNullBand`, and P8 through the base null, which fails P8's band, so P8 must be in band on 4/5 seeds with
  the pooled mean in band.
  - Design match: C1 and C2 are direction clauses only (sizes soft, fit bands printed). P8 is disattenuated by
    same-sitting reliability, as the source divides by marginal reliability.
  - Each band excludes its null.
- **Margin.** `go_rows` takes the five gated calibration rows and the three kept tests, and the margin applies to
  each finite edge. C1 and C2 each have one finite edge, so the adversary's "no margin at infinite edges" is not a gap.
- **Sequential stop.** Historical base SDs. For P8 these come from OCC_SD 0 runs and may understate the
  candidate's SD. That can only cause an earlier NO-GO, never a GO.
- **Harm.** Rebuilt under the overlay at import. My import reproduced the committed file byte for byte (writes were
  blocked and none was attempted): sha256 …85dd, the same as attempt 1, as expected, since it is built from base
  runs. no-veto set applies, and harm is checked on every carried pattern.
- **Near-null and matched arms.** As v8h: ψ .05, `verdict+calibration`; h30 and h78 shift-gated at k 2.
- **Registry overlay for P8 (`staged_registry`).** P8_pre_post's record is copied with the blind band, and the size
  clause's adequacy and role are recomputed. IL1_d1 has band [[sealed], [sealed]] and stays provisional, so it is reported, not
  counted.
- **.** A5 names every key, and the IAFM grades (4 Nov) predate the first read. The direction bands are
  a re-derivation after attempt 1's read: see condition 1.
- **Cross-rival.** Computed on pooled means in band for each arm, so a counted test's "rival-independent" verdict
  uses a different rule from its counted verdict (4/5 seeds). Agreement in band is robustness, not separability, as
  the adversary notes. This bears on what may be stated and never on pass/fail: see condition 3.
  - The estimator-flag handling is right: no prediction reads the interval.
  - Leaving as a build item before the flight is acceptable.
- **Verdict string (§6).** `verdict_string` matches the adoption rule. The counted tests are the kept three, calibration
  is the five gated rows, vetoing harm is under, the arms are compared by `verdict+calibration_same` and
  `no_harm_same`, and the cross-rival count is m of 7. The counted run writes `flight1-preflight-a2-RESULT.md` twice
  (`run`, then `main` with the extra lines). The second write is a superset, so this is harmless.
- **Exactness.** No reused path is restated, and the keys are read under their registered names.
  - `p8_counterfactual` calls the unwrapped rule on purpose: it is an ordinary band test.
  - `check_gated_frozen` runs only on the direct path. That covers the counted run, but not `--go` (minor).

## Findings

**Blocking:** none.

**Major**
1. **The PROCESS §10 counterfactual under the old rows is not printed.**
   - Element: C2's direction band moved from [.08, ∞) to [.005, ∞), and C1's from (−∞, .718] to (−∞, 1.109], after
     attempt 1 had read C2 failing.
   - Assessment: the route was legitimate (a fresh-eyes level-1 audit, blind re-derivation, effect from the next
     registration). Still, it is a loosening made after a result, and on an agent's authority. PROCESS §10 requires
     that a candidate whose adoptability depends on such a correction "states the counterfactual verdict under the old
     rows". Neither A2 nor the scorer prints it.
   - Fix (**condition 1**, before the counted run): print a report-only line in the counted result: C1 and C2 under the
     attempt-1 bands, and the verdict string's value under them. Name as the decision David should see (PROCESS
     30).
2. **Disclose the shared MAP source and the screen-value anchor** (§3 above) in the result, beside P8.
   - Fix (**condition 2**): one sentence in the result file's P8 line, or in the registration before the run.

**Minor**
3. **Cross-rival statement (condition 3, for the write-up).** For each counted test, state that "rival-independent"
   uses pooled means in band, or compute it with the counted rule. Reconcile §5's "flown only on rival-independent
   predictions" with, under which flight 1 states its retention verdict without the matrix and flies the
   memory rivals flagged.
4. **Size beside direction (condition 4, for the write-up).** C1 and C2 are direction tests. Report a pass beside the
   size keys' fit-band counterfactuals, IAFM_theta [[sealed], [sealed]] and IAFM_delta [[sealed], [sealed]], so the pass cannot be
   read as matching the source's size.
5. **Make the two-copies failure loud.** For example, assert in `score_flight1` that `__main__.counted_rule is
   _counted_rule_f1` whenever `__main__` defines `Spec`, or alias `sys.modules["score"]` to `__main__` in `score.py`'s
   `__main__` block, with a selftest case. Do this after the run: the counted path is unaffected.
6. **Run `check_gated_frozen` on the `--go` path too.**
7. **BASE-FAIL bookkeeping.** Declare value-stack fixes in `CANDIDATE_FIXES` rather than free text (§2 (b)).

## Cross-model adversary (`adversary.py`, openai/gpt-6-sol; excerpts §1–§8 lines 1–131, Amendment 1 lines 161–212, `score_flight1.py` 72–93)

The run wrote `reviews/2026-11-05-adversary-flight1-preflight-a2.md`. Since only this review is committed, I moved that
file to the working copy (`<working copy>/specreview/`). Its five points, with my assessment:
- **(1) The harness drop conflates occasion noise with real weekly change.** True, and it is faithful: the sources'
  retests include it too, and the base's drop is printed.
- **(2) C1 and C2 constrain only directions.** True, as registered. This is finding 4.
- **(3) The floor null worlds are not rival learning processes; the two-copies fragility; no margin at infinite edges;
  a PASS rests on 3 of 49 rows.**
  - Fragility: a fair point (finding 5).
  - Infinite edges: wrong, because each test has one finite edge, and the margin applies there.
  - 3 of 49: true, and stated by.
- **(4) A real-learner counterbalanced test would decide.** That is flight 1's job, not rig 3b's.
- **(5) Rival separability is not shown.** True. It does not change this verdict (finding 3).

Bears on: flight-1, registration
