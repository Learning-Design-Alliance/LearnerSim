# Brief: independent review of flight 1's pre-flight registration (rig 3b), attempt 2, before the counted run

For the main session to give to a fresh agent (PROCESS §7 and §10; `reviews/REVIEWER-BRIEF.md` is the template). Written
5 Nov 2026 after attempt 2's clean spent-seed GO. The reviewer must not see the spent-seed values: the review is of the
rule and the code, judged as if no run existed.

---

You are an independent reviewer of a pre-registration for a learning-theory simulator: flight 1's pre-flight check
(rig 3b), scoped to the subsystems flight 1 needs (decision). Be adversarial. Before the counted run on seeds
62–66, find anything that would make the planned pass/fail meaningless, implied by the calibration, decided in advance,
biased, or mis-matched to its sources.

**Read:**
- the registration: `model/reviews/2026-11-05-flight1-preflight.md`, **§1–§8 and Amendment 1
  (A1–A6) only. Stop at the line "Reviewers: do not read below this line", and do not read §9** (both hold spent-seed
  values);
- the decisions it applies, in `the earlier decision log (not in this repository)`:   (quote model values for C2 and P8: read them, and say whether that compromises the bands);
- the sources: `reviews/2026-11-05-occ-sd-source.md` (OCC_SD), `reviews/2026-11-05-blind-band-P8.yaml`,
  `reviews/2026-11-05-blind-bands-C1C2.yaml`, `reviews/2026-11-05-blind2-iafm.yaml`,
  `reviews/2026-11-05-blind-bands-IL1-LF.yaml`;
- the process: `PROCESS.md` (§7, §9, §10, 28, 34), `PLAYBOOK.md` §4.4, §5d–5e.

**You may read** the code: `score_flight1.py` (all of it), `score.py` (`run`, `counted_rule`, `apply_target_registry`,
`go_rows`, `edge_rows`, `go_verdict`, `go_cli`, `seq_state`, `judge_gated`, `build_harm_reference`), `staged_check.py`
(`overlay`), `target_registry.py`, `target_grades.py`, `targets.py` (`STAGED_*`, `CORRECTED`, `V8F_*`),
`patterns.py` (`parallel_rel`, `occ_retest`, `iafm_stats`, the P8 lines, `HARNESS_*`), `world.py` (`OCC_SD`,
`test_score`), `iafm.py`, `precheck.py`, `flight_readiness.py`, `a working note not in this repository`, `constants.yaml` (the `OCC_SD`
entry), `out/flight1-gated-rows.json` (names only), `out/audit/iafm-floor.json` (synthetic worlds only),
`out/harm-reference-f1.json`.

**Do not open:** anything else under `out/` (in particular no `patterns-v7k-ee-*`, `explore-selfconcept-*`,
`flight1-*go*`, `consolidate/` file), `traces/` (apart from what a decision above names as its evidence, and then not
`traces/p8_form_triage*`), `STATUS.md`, [`PREREGISTRATION.md`](../PREREGISTRATION.md), the programme board (not in this repository), git history or diffs of `out/`. Never read a
a private research file of the programme directory. Do not modify repository files. Write calculations under `<working copy>/specreview/calc/`.

**Literature (PROCESS 25).** Where you check a source or a band, start in the learning wiki
(`cd && git pull -q; python3 scripts/mcp_server.py --call search '{"query": "..."}'`), then the
source itself. A wiki page is an index, never evidence. Record "Wiki: <queries>; pages used: <slugs or none>".

**Check, at least:**
1. **Scope.** Is the gated set computed as stated (owners of a row in flight 1's cone, `score_flight1.gated_rows`)?
   Is "owners, not reach" defensible, and is any row put in or left out wrongly (V8E4_PF2_value_direct is gated by its
   effort-owned constant; the value rows are report-only but still checked for harm)?
[sealed] **The three counted tests.** C1 dir (−∞, [sealed]], C2 dir [[sealed], ∞), P8_pre_post_dis [[sealed], [sealed]]: design match,
   estimand, and whether each band excludes its null. Redo the C1/C2 band arithmetic from the floor's null worlds and the
   P8 disattenuation from the source.
3. **The C1/C2 null rule (`FloorNullBand`, §2).** The base re-run carries the same learning mechanism, so the registration
   reads C1/C2's null-first condition from the floor's null worlds instead. Is that right, or does it let a test pass that
   the programme's null-first rule would fail? **A scorer bug disclosed to you:** under `python3 score.py --go
   score_flight1`, score.py runs as `__main__`, a second module copy, and the wrapper first did not reach that copy's
   `run()`, so the rule silently fell back to the base-re-run null. It now patches `__main__` too
   (`score_flight1.py`, after `SC.counted_rule = ...`). Check that the fix is complete: every path the counted run
   (`python3 score_flight1.py`) and the GO pass use. Check also that no other monkeypatch in `score_flight1.py`
   (`TR.load`, `T.CORRECTED`, `T.STAT_IN_DOUBT`) has the same two-copies problem.
4. **OCC_SD 0.32.** Is the mapping f → OCC_SD sound, is the harness check (`patterns.occ_retest`,
   `OCC_retest_drop` in [.03, .08], N 500, seeds 0–2) a faithful version of the sources' design (two forms one sitting,
   then a week of school), and is the value independent of P8? Could the harness check pass while OCC_SD is
   still the wrong size on P8's scale?
5. **Decided in advance.** Given what A6 discloses (attempt 1's reads; a rig-2 read of P8 at OCC_SD 0.3), is any counted
   test predictable, and does that matter for a test whose band and constant were both set blind?
6. **Bookkeeping.** 4 of 5 seeds and the pooled mean; the GO margin; the sequential stop; the precheck's
   BASE-FAIL and its run reason; the harm reference rebuilt under the overlay; the near-null and matched arms; the
   registry overlay for `P8_pre_post_dis` (`staged_registry`) and IL1_d1's band; guard (b) (the registration names
   every key it reads, and every grade and assumption predates the first read).
7. **Cross-rival check (§5).** Are the predictions and rivals right, and is "rival-independent" computed on the
   right quantity? The estimator flag's handling, and left as a build item before the flight.
8. **The verdict string (§6).** Does `verdict_string` say exactly what the rule says?
9. **Exactness.** Any reused code path restated rather than called; any key read under a different name than registered.

**Also run the cross-model adversary**: `python3 adversary.py flight1-preflight-a2 reviews/2026-11-05-flight1-preflight.md:<first line>-<line before "Reviewers: do not
read below this line"> --bears-on ", flight1-preflight"` (§1–§8 and Amendment 1 only), and report what it raises.

**Report.** Write the review to `<working copy>/specreview/REVIEW-flight1-preflight-a2.md`. Give findings as blocking,
major or minor, each with the element concerned, what the source or code does, and a fix. Report back the blocking and
major findings in 250 words or fewer, ending with one line: `Bears on: flight1-preflight`.
