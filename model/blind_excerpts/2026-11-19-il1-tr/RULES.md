# Grading rules for blind graders (PLAYBOOK 4.4, rules only; built by blind_excerpts.py)

- **Unit.** Each clause of a target is graded separately: its direction (`dir`), its size (`size`), a null
  (`no-effect`), and any interaction ("more so after a delay") or ordering. A key's band tests its dir, size and
  no-effect clauses, so the key is only as firm as the weakest of them; interaction and ordering clauses are judged by a
  pattern rule, never by the key's band.
- **Two properties per clause.** The **evidence grade** says how well the source establishes the clause. The
  **band adequacy** says whether the band the code scores excludes the no-effect value (`adequate`, `admits-null`,
  `null-clause` for a no-effect clause, `no-band` for an interaction or ordering). They are separate: a strong source
  scored on a band a null world passes (AT4_r: children r [sealed] [[sealed], [sealed]] on a band [0, inf)) has firm evidence and an
  inadequate band, and is not hazy. Round 1 conflated the two; both blind graders flagged it.
- **Grader and timing.** Two graders, each grading from the source alone and from a grade-free list
  (`target_registry.py --grade-worklist --blind`: ids and clause text only), having seen no model output for the target
  (not `out/`, not `traces/`, not a review or ledger row that quotes the model's values). The grade is recorded before
  the target is first scored. A grade written or changed after a model outcome for the target has been read is in force
  only with two blind grades by different graders, both recorded. At least one of the two graders is from a different
  model family than the other (PROCESS §47, David 10 Nov 2026): two Claude graders do not make the pair.
- **What a blind grader is given (6 Nov 2026).** The clean excerpt for each target (`blind_excerpts.py`, one file per
  target under `blind_excerpts/<date>/`) and the primary papers it names; nothing else. Never the literature notes
  (...), [PREREGISTRATION.md](../../PREREGISTRATION.md), targets.yaml or the full `--grade-worklist`: the notes and the
  preregistration interleave source values with the simulator's, and on 6 Nov a brief that pointed graders at K14, K15,
  K22, K25, K40, K42, K51 and [PREREGISTRATION.md](../../PREREGISTRATION.md) rows left 41 of 98 targets with a grade marked blind: false (106 of
  200 clauses pending; `out/audit/blind-grades-2026-11-06-reconciled.md`). The builder keeps only the record's source
  side, the cited note passages and the pattern row's source cell, removes every line or table cell that may quote a
  simulator, model, run or base value, logs each removal by location only, and refuses to build if its detection floor
  (the 6 Nov breach lines and planted lines) is not met or a finished excerpt still flags. A grader who needs a passage
  the excerpt removed reads the primary paper. The excerpt lists the clause ids to grade, so both graders grade the same
  clause set (on 6 Nov they defined theirs independently, and 24 clauses were single-graded). A grader who reads anything
  outside the excerpt and the primary papers records it and marks the grade blind: false.
- **Reconciliation.** Where the two agree, that grade; one step apart, the weaker; contested against hazy,
  hazy (never credit); further apart, or contested against firm or soft, contested. Earlier grades are kept under
  `superseded`, never deleted.
- **Evidence criteria.** acceptance criteria stand: a printed interval, an identified estimand and an
  age-appropriate measure (its fourth, a null world that fails the band, is now the band adequacy). Evidence is hazy
  when any of these holds (codes used in `basis`):
  - CI0: the interval includes zero, or p ≥ .05;
  - N: a small n, or one study with no replication;
  - ID: the design does not identify the estimand (a correlational source standing in for a causal clause; the
    researcher's own instrument, or a construct a model coded with no human reference; a statistic that regression to
    the mean or test error produces on its own);
  - AGE: an age or population mismatch;
  - FORK: clear signs of a forking path (several outcomes, one reported; a corpus dropped from the band);
  - QUAL: no quantity printed (a qualitative or theory source).
  NULL (the band admits the no-effect value) is a band code, not an evidence code. Evidence none of the other codes
  touches is firm; evidence that is sound but leaves only its direction secure (no interval on the subset; ages pooled
  with the model's inside) is soft.
- **Grade and band to role.**
  - **firm evidence, adequate band:** an acceptance test, counted pass/fail;
  - **firm evidence on a band that admits the null, or soft evidence:** a fit band, never an acceptance test. A firm
    or soft clause whose band admits the null also gets a **band re-derivation task**: the band comes from the source's
    printed interval, written by an agent who has read no model value for that target, before any is read, and applied
    from the next registration. Once it applies, a firm clause on it is an acceptance test;
  - **hazy:** report-only, always printed;
  - **contested:** the sources disagree; both are carried and flagged, as PROCESS 27 does.
  Every hazy or contested clause prints its counterfactual: what the verdict would be if it were counted
  (`score.py`, a registration with `target_registry` on).
- **Temporal scope (4 Nov; restored by, 12 Nov).** A band re-derived from a source's interval must also
  match the estimand's temporal scope, and the re-deriver checks it before writing the band. State both: the source's
  (a cross-sectional level, accumulated over the learners' history; a change over a stated period; a prospective,
  prior-controlled effect) and the simulator statistic's (how long the run lasts, and the state it starts from). A level correlation
  accumulated over years, which also carries the reverse path, is not a band for a simulator statistic whose run starts
  from a near-uniform state, or with the trait independent of attainment, and runs a year or two: the source's interval
  transcribes correctly and still answers another question. Then either convert, with the conversion argued from the
  estimand alone (never from the model's value) and written beside the band, or keep the sign band and record why
  (`harness.mismatches` field `contrast / timing`, `handling: declared`; `uncertainty.declared_mismatch` "sign check
  only"). `target_uncertainty.staged_block` refuses a staged band on a sign-band record that declares either, and on any
  key a decision has returned to a sign band (`SIGN_BAND_DECISIONS`). AT4_r lost this once: re-derivation
  copied Sisk 2018's children [.16, .23] and checked only disattenuation; returned it to a sign band; the staged
  view took the band_task band anyway and the target reached a registration on it (audit
  `out/audit/at4r-miss-audit-2026-11-12.md`).
- **Downstream.** Only an acceptance-test key passes or blocks a counted test, readiness or a flight
  (`flight_readiness.py`, revision 5 of flight.yaml). A fit band or report-only key never blocks and never credits; a
  subsystem whose criterion (d) is met only because none of its targets is a test is flagged `d_vacuous`. Ungraded keys
  are read as before. **(David):** from the next registration, STATUS.md's headline and the no-harm rule count
  only patterns whose graded deciding keys are real tests (`status.py --graded`, `Spec.graded_scoring`); every other
  graded pattern is printed as fit-only or report-only with its counterfactual, its harm is reported but never vetoes,
  and the first registration under the rule prints the old and new headlines side by side. A pattern mixing real-test
  and other graded keys is judged on its real-test keys alone in the headline; its harm does not veto until a harm gate
  on those keys alone is built. Flag off, both outputs are unchanged (dry run in traces/target_grading_pilot.md).
- **Upgrades.** A hazy clause becomes firm only through new evidence: a replication, or a better-designed source,
  named in `upgrade_source`. It never becomes firm because the model passes it.

Records: `clauses: [{id, text, grade, reconciled, band_adequacy, role, grades: [{grader, graded_by, graded_at, blind,
grade, basis}], status, decision, counterfactual_print, band_task, superseded}]` under each target in `targets.yaml`.
A target with no `clauses` block is ungraded: listed by `--grade-worklist` (held-out first), never a failure, so the
list shrinks as grading proceeds. Plain `--grade-worklist` shows grades and warns that it does; a blind grader gets
`--blind`. Pilot and round 1 (5 Nov, the 40 held-out targets): `traces/target_grading_pilot.md`. Round 2 (6 Nov, the 98 tuned and diagnostic targets; `pending` says what each pending clause
waits for, `declined` records a grader who would not grade): `out/audit/blind-grades-2026-11-06-reconciled.md`.
