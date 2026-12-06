# Blind review of (4 Nov 2026)

Reviewer: an independent agent with no part in the rulings, the path-items brief or the staged check. Read: CLAUDE.md;
PLAYBOOK §1 and §4; PROCESS §10 (corrections to targets), §15, 19b, 24 and 27; ledger rows and
-; the `targets.yaml` records for LF_rt, IL1_d1 and P8_pre_gain; `target_registry.py` and its last three
diffs; `targets.STAGED_ESTIMAND_1` and `STAGED_PATH_1`; `staged_check.py`'s output
(`out/staged-check/STAGED-CHECK.md`); `traces/p8_pre_gain_null.md`; `roles.needs_david`; K49
(`a literature note`) and its history; and the adversary
review of the path items. Nothing under the programme's private research folder or `a separate study` was opened. No code
or ledger row was changed.

| Ruling | Right on the evidence? | Whose call | Verdict |
|---|---|---|---|
| | The mechanism is sound. The LF_rt record has two defects. | David: it changes completeness test | **REVISE** |
| | Yes | Agent: it applies a condition set in advance | **UPHOLD** |
| | The source basis is real and predates the result. The ledger handling is not right. | David: it changes a registered pattern statement | **REVISE** |

##: assumptions count toward a complete mapping

**On the evidence.** PROCESS 24 tells a study to state an assumption when a source does not establish a fact, to
label its result conditional, and to report how sensitive the result is. The `assumptions:` field puts that into the
records: an entry needs a field, an assumption and a sensitivity; `conditional_keys()` lists the rows that rest on
assumptions; and only estimand fields qualify. That is a careful reading of PROCESS [sealed] The IL1_d1 reliability
assumption is harmless. Test error shrinks an expected d toward zero but cannot flip its sign, and the band is now
sign-only. The LF_rt record has two defects:

1. **The sensitivity claim for population and age is half wrong.** The record says that if children's latency
   plateaus once accuracy saturates, "a correct model would fail LF (a false fail), never pass a wrong one." But a
   plateau in children means a model that keeps speeding up is the wrong one, and that model passes `LF_rt < 0`. That
   is a false pass. The live risk is the false pass, because the base reads -.16 to -.19 on every spent seed. The
   adversary review makes the same point about strategy change and speed-accuracy trade-offs.
[sealed] **PROCESS 24's two preconditions do not hold for LF_rt's population.**
   - PROCESS 24 applies when a fact "is not in the report". Here the fact was not *read*: the record cites only the
     abstracts of Logan 1988 and Rickard 1997. Their full texts very probably state their samples. I expect adults,
     usually undergraduates, but I did not verify this. If they do, the field is established: it is an OFF-age
     declared mismatch, not an unspecified field carried by an assumption.
   - PROCESS 24 also requires the assumption and its sensitivity to be "written before any outcome is read". LF_rt's
     sensitivity text quotes the spent-seed values, so it was written after them.

**Whose call.** is David's decision. Its rule is that "a band without a complete mapping counts as provisional,
not as a full test". changes what counts as complete: it adds a third state, complete but conditional, and that
state moves rows from provisional to counted. That is a change to the structure of an evidence rule, not a parameter
inside it. PROCESS 19b lists constants, fit rules, grids, thresholds, scoring-rule parameters, re-stated bands and
arms. A new completeness category is none of these.

The ledger also hides this from the approval check:
- the row carries `parameter_only: true`;
- its subject is not the FOUNDATION string `evidence-rule`;
- so `needs_david()` returns False.

The agent wrote "if he sees that as a change to structure, retract". That disclosure was right. But the default
should run the other way: the rows stay provisional until David says yes.

**Verdict: REVISE.**
- Keep the code. It is opt-in and well guarded.
- Treat as pending David's decision. LF_rt and IL1_d1 stay provisional, and are reported but not counted, until
  he rules.
- Drop `parameter_only` from any superseding event.
- In LF_rt, rewrite the sensitivity to name the false-pass case.
- Read the samples of Logan 1988 and Rickard 1997 before relying on the population assumption. If the samples are
  printed, record population as a declared OFF-age mismatch and remove the assumption.
- For both rows, state that the assumptions were written after outcomes were read. PROCESS 24's timing condition is
  not met, and the conditional label should say so.

##: P8_pre_gain becomes a source-description band

**On the evidence.** staged P8_pre_gain as an acceptance test only "after a null check". The trace
(`traces/p8_pre_gain_null.md`) wrote the rule and its central case first: rho .855 is the model pre-test's own KR-20
and split-half, and k = 1. It then computed the closed form. That form is

r_null = -(1 - rho) / sqrt(1 + k^2 - 2 rho),

which gives -.269. That value lies inside the printed absolute-gain CI [-.370, -.149]. A world in which prior knowledge
has no relation to learning therefore passes the band, and under the row cannot be an acceptance test. The
algebra is right; the k = 1 case reduces to -sqrt((1 - rho) / 2). The source's own absolute-gain value carries the
same regression-to-the-mean component, so the band cannot tell a learning relation from pre-test noise.

The trace computed the null at k = 1.37 as well, the base's own SD ratio. There the null falls outside the band. The
trace correctly reports this without letting it decide, because k comes from the base's spent seeds.

**Whose call.** The agent's. applies a condition set before the check, and the check reads no model
output. It also tightens rather than loosens: it narrows what counts as an acceptance test.

**Notes, not conditions.**
1. **The demotion takes a failing held-out row out of the count.** The base reads +.24 to +.37, outside both bands
   and of the opposite sign. Under PLAYBOOK §4.3 this should be visible in the headline count of counted, credited,
   discriminating rows.
2. **The base's miss must stay reported.** The base sits above even the noise-only null (-.27). That points to a
   strong positive prior-knowledge-to-gain relation in the model, and it is a separate PLAYBOOK §1 question, as the
   trace says.
3. **The path back to acceptance is the right one.** The row becomes an acceptance test again only on a harness that
   disattenuates the gain or uses an independent second pre-test, with the null re-run on that harness.

**Verdict: UPHOLD.**

##: IL1's "d30 > d1" clause becomes report-only

**Would the clause have been made report-only from the source alone, before any run?** Yes. There is evidence from
before the result:
- **K49 was blind to model values.** Its first commit, (2 Nov), says so. K49 read Rohrer, Dedrick &
  Stershic (2015) in full. In in an earlier commit (2 Nov, 14:37 UTC), its row DI6 says: "the growth with delay is
  report-only". That is two days before.
- **The source's reasons are on record.** The schedule × delay interaction is F(1, 124) = 2.84, p = .09, and the
  authors note that interleaving also carries more spacing.
- **A secondary account agrees.** A published secondary account also describes the delay difference as not
  significant (MDPI, *Behavioral Sciences* 15(5), 662).
- **The harness cannot test the clause.** It runs one session and has no spacing contrast, so it cannot produce the
  part of the growth that comes from spacing.

So the clause would have been demoted on the source alone. It was not, because nobody applied K49's ruling to IL1 when
K49 landed. The agent's disclosure is honest, and the 0/5 to 5/5 move on spent seeds is correctly called "not
evidence".

**The rule against loosening after seeing results is PROCESS §10, "Corrections to targets".** meets its four
conditions:
1. it rests on a literature strand that checks the source's design (K49, full text);
2. it applies from the next registration;
3. it says the failure prompted it;
4. it leaves the earlier verdicts as they were recorded.

`needs_david` does not fire, because no pending candidate prompted. So the change is defensible. Its handling
is not:

- **It changes a pattern's definition, not a parameter.** PREREGISTRATION l.187 registers IL1 as "worse in practice
  and better at test, *more so after a delay*". Dropping the clause rewrites that registered pattern statement.
  `pattern-definition` is a FOUNDATION subject. The event was logged as a decision with `parameter_only: true` and a
  free-text subject, which takes it around the approval check. It is also a role change for part of a statistic
  (report-only), so under PROCESS §15 it belongs as a role event, where LOOSENING would flag it. It is David's call.
- **p = .09 does not establish that there is no growth.** The source's point estimates grow from .42 at 1 day to .79
  at 30 days. The base's effect *shrinks* by .01 to .035 on every seed. Report-only means "not decided"; it does not
  mean "consistent". The report should keep showing that the model's sign is opposite to the source's point estimate.
- **IL1 now enters the carried list.** Passing makes IL1 a carried pattern that can veto candidates through no-harm.
  It should not do that until it has passed on unspent seeds under the new rule, and a registration should say IL1
  entered the list through.
- **The remaining rule has had no null check.** IL1 now rests on blocked > interleaved in practice and on
  `IL1_d1 > 0`. acceptance condition says a null world must fail the test, and that has not been run for this
  rule. `out/discrimination.json` shows IL1_d1 moved by only 1 of 19 ablations.
- **No symmetric scrutiny yet.** PROCESS §10 (i) asks for the passing rows of the same family to be re-examined on
  the same terms. Check IL1, IL3, LB and P13 for clauses that rest on a source contrast with p > .05 and that the
  base passes.

**The honest treatment.** Keep the clause out of the verdict, as the blind K49 ruling would have, but on these terms:
- route it to David as a pattern-definition change, and re-log it as a role event without `parameter_only`;
- at the next registration, print the counterfactual: IL1 fails 0/5 on spent seeds under the registered clause;
- report `IL1_d30 - IL1_d1` every run, with its sign against the source's [sealed] and [sealed];
- credit IL1, and let it act as a carried pattern, only after it passes on unspent seeds;
- run a null check of the reduced rule before it counts.

Keeping the clause and testing it on unspent seeds would not help. The clause's problem is its validity for this
harness, not chance, and the base fails it on every seed. Keeping the clause and recording IL1 as failing would score
the model against a contrast that its harness cannot produce and that the source does not establish.

**Verdict: REVISE.**
