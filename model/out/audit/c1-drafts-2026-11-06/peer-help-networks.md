# C1 draft: peer-help-networks (Peers, friendship and help networks)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml`, `targets.yaml`, `world.py` or the decision log is changed; a reviewer moves the record.

**Rung blockers addressed** (`certainty.rung_blockers`): "C1: rivals without signatures". §3 gives a signature against
each named rival and the null; §3.5 covers the practice-spread sub-claim, which the record's rivals do not touch.

## 0. How this was written (blindness record)

- **No model output for this mechanism was opened while writing the signatures.** Not opened: `out/discrimination.json`,
  the STATUS pattern table, any `out/` or `traces/` file naming M4, H1, P1, P7 or Z3, `patterns.py` output,
  `FLAGS.yaml`. The simulator was not run.
- Read: PLAYBOOK.md 200–230 and 314–360; the `peer-help-networks` record; a literature note in full; `world.py` code only (docstring l.160–167, 183–187, 212–216; peer help
  l.1668–1708; `make_friends()` l.2333–2351; `practice_game()` l.2472–2499; constants l.551–563); `targets.yaml` entries
  M4_density, M4_reciprocity, M4_isolates, M4_downhill, H1_*, P7_level_ratio, Z3_increase (band, source, estimand,
  harness statistic and declared mismatches only); `DATASETS.md`.
- **Model output seen incidentally, not used:** K17's scope paragraph quotes a brief's simulator figures (help
  reciprocity .68, a random-friend null .70, named-count SD 1.2, 6% naming nobody), and the record's `performance` block
  says which patterns fail. No threshold below uses them; the reciprocity predictions in 3.2 are derived from the coded
  rules, not from those figures.

## 1. The in-world form (as coded)

- **Friendship.** Each learner nominates Poisson(N_FRIENDS/2 · sociability) classmates with weight exp(−|level gap| /
  SD); friendship is the union of nominations (`tie |= tie.T`), so **every friendship is mutual**, capped at F_MAX 12.
- **Who is asked.** A help request (rate rising with mastery goals, falling with performance-avoidance, only when judged
  chance < .6) goes to a peer with probability PEER_SHARE 0.4 on short items, otherwise to the teacher (a hint). A
  learner with no friends asks the teacher. **Peer help goes only to friends**, chosen with weight exp(HELP_SEL 4 ·
  friend's share of limit on the component).
- **What is given.** The friend passes the misconception if it fires on a trap item; explains if the component is
  automated and the friend holds a mastery goal (asker gets a hint, helper learns EXPLAIN_GAIN); otherwise gives the
  answer (no learning).
- **Practices spread.** In `practice_game`, each learner records the practice of a random classmate in a memory of
  MEMORY 12 and switches to the majority of that memory with probability σ(2 · identity) (Centola et al. 2018).

Consequences that follow from the rules alone: help ties between non-friends are impossible (share 0); help in one-sided
friendships cannot exist (friendship has no direction); help in-degree should rise with competence among a learner's
friends (HELP_SEL is large: a friend at full share of limit is e^4 ≈ 55 times as likely to be picked as one at zero).

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| null (no-peers) | no peer help: every request goes to the teacher or is not made | the record (`null_model: no_peers`) |
| teacher-only | help comes from the teacher | the record; in effect the same prediction as the null for network statistics |
| nominations | observed ties are nominations of who generally helps, not counts of help events (a measurement rival, M4N) | the record; K16 §1, K17 |
| who-knows tie (named in the sources, not in the record) | some help goes to competent non-friends | K17 proposed mechanism (2); Kilday & Ryan 2022; Araya & Gormaz 2021 |

## 3. Falsification signatures

### 3.1 In-world vs teacher-only and the null: a peer help network exists, at a density

**Observable.** Within-class density of the help network (relations present / possible), and the share of help
requests that go to classmates rather than the teacher.
**Targets.** Existing: `M4_density` (van Rijsewijk et al. 2018, FULL: mean [sealed], SD [sealed], range [sealed]–[sealed] over 54 classes,
ages 12–14, general help). Literature closer to the task and age: Shin 2023 (FULL; Korea grades 5–6, academic help)
density .07 / .06 and 1.69 helpers named on average; Araya & Gormaz 2021 (ABS; Chile grade 4, maths online) classmates
asked about 3 times as often as the teacher when both are offered (≈ 75% of requests, derived).
**Direction and size.** Teacher-only and the null predict a peer help density of 0 and a classmate share of 0. **Sinks
both** if density ≥ .03 in most classes; every source read already shows that, so these rivals are refuted as stated
and carry little information. The informative version is the **classmate share**: the in-world form fixes it at
PEER_SHARE 0.4 of asks (less for friendless learners). Sinks the in-world value if an on-age choice design gives a
classmate share ≥ .65 (Araya & Gormaz's ≈ .75) or ≤ .2; that is a calibration signature, not a structural one.
**Data.** No help-nomination dataset is held or found open (`DATASETS.md` gaps table: Siena and RECENS are friendship
only; the platform is the route). The published tables are the targets.

### 3.2 In-world vs nominations rival: reciprocity is a composition of friendship strata

**Observable.** Share of help arcs returned, overall and by friendship stratum (mutual friends, one-sided friends,
non-friends), with help scored as nominations.
**Targets.** Existing: `M4_reciprocity` (van Rijsewijk 2016, 2020: 43.5–49.1%, 43.9–45.7%). Registrable from van
Rijsewijk et al. 2020 Tables 3–4 (FULL; grade 7, N = 953; strata derived in K17 1.1): returned .61–.64 among mutual
friends, .19–.20 in one-sided friendships, .08–.10 between non-friends; arcs 63–64% / 25–26% / 11% in those strata.
**Direction.** Because every in-world friendship is mutual and help never leaves friendship, the in-world form puts
100% of arcs in the mutual-friend stratum, so its overall reciprocity equals its within-mutual-friend reciprocity. The
nominations rival (help scored as "named j when j gave at least a share q of my help") can lower reciprocity only
through the threshold q, not through strata. **Sinks the in-world form as coded** if, in a source scored the same way,
overall reciprocity is ≥ .10 below within-mutual-friend reciprocity (2020: about .45 against .61–.64) and ≥ 30% of arcs
lie outside mutual friendship (2020: 36–37%). **The published values already meet both conditions**, for general help
at age 12–13. **Sinks the nominations rival** (as the explanation of the gap) if, within the mutual-friend stratum alone,
nomination-scored reciprocity matches event-scored reciprocity to within .05, which needs event logs and nominations on
the same children: no dataset has both.
**Note.** HN8 in K17 (a random-candidate null below observed reciprocity by ≥ .05) is the floor for this statistic and
should be registered with it.

### 3.3 In-world vs who-knows rival: help between non-friends

**Observable.** Share of help arcs (or maths help requests) between pupils with no friendship either way.
**Targets.** Van Rijsewijk 2020 (FULL): 10.9–11.1% of help arcs between non-friends (general help, grade 7); Kilday &
Ryan 2022 (ABS; grades 5–6): pupils ask higher-achieving non-friends, and that help leans to answers; Araya & Gormaz
2021 (ABS; grade 4): requests go to teacher-chosen tutors, friendship not reported.
**Direction and size.** The in-world form predicts exactly 0. The who-knows rival predicts 8–15% (K17's calibration
range). **Sinks the in-world form** if the share is ≥ .05 in a maths-help source at age 9–12; the only sized value read
(.11) is general help at 12–13, so for maths at age 10 the signature is written and **not yet observable**. Shares by
friendship level in Kilday & Ryan were not read; reading them is the cheapest step that could make it observable.

### 3.4 In-world vs who-knows and the sources: competence of the helper

**Observable.** Within-class correlation of help in-degree with the helper's achievement (or perceived competence).
**Targets.** K16 1.1 (FULL via K16; general help, grades 7–8): no alter effect of self-rated achievement overall (b =
.01), but low achievers name high achievers; Shin 2023 (academic help, grades 5–6): help in-degree concentrated
(centralisation .32 against .15 for friendship) and helper selection on behavioural engagement η = 0.25.
**Direction.** The in-world form (HELP_SEL 4, helpers drawn among friends who are themselves similar in level) predicts
a positive within-class r(in-degree, competence), damped by level-similar friendship. A purely friendship-driven rival
(HELP_SEL 0) predicts r ≈ 0. **Sinks HELP_SEL ≫ 0** if an academic-help network at the model's age gives r ≤ .05; the
general-help ≈ 0 is not that test (different help). No size for academic help at age 9–11 was read; direction only.

### 3.5 The practice-spread sub-claim (no rival in the record)

**Observable.** Final adoption of a practice among the uncommitted as a function of the committed share C.
**Target.** Centola et al. 2018 (I2 8.1; adults, online coordination game): adoption ≈ 6% for C < 25%, 72–100% for C ≥
25% (I2 pattern P6). **Direction.** The in-world memory-majority rule predicts a tipping point; simple contagion (adopt
with probability rising linearly in exposure) predicts no threshold. Sinks the in-world rule if adoption rises smoothly
with C with no jump of ≥ .4 between adjacent C bins. **No school-age target or dataset observes this**; the only source
is adult laboratory data, so this sub-claim cannot reach C1 at the model's ages until one exists.

## 4. Conditions (proposed)

- **assessment_support:** classroom help-nomination networks (van Rijsewijk 2016, 2018, 2020; Shin 2023); teacher-rated
  and self-reported help-seeking (Ryan, Patrick & Shim 2005; Butler 1998); revealed-preference request logs (Araya &
  Gormaz 2021, abstract only).
- **performance_regime:** ordinary classwork; help asked after errors or low judged chance.
- **measurement_assumptions:** sources observe nominations of who generally helps (general help, unlimited
  nominations); the world logs help events; scoring must convert one to the other (K17 `m4_nominations`).
- **temporal_scope:** a school year (networks measured once to three times a year).
- **population_context:** Dutch ages 12–14 (general help), Korean ages 11–12 (academic help), Chilean grade 4 (logs,
  abstract); no sized network source at age 9–10 or for maths help alone.
- **claim_support:** performance claims about help ties; the help-content claim (explain vs answer vs pass a
  misconception) has no network-level target.

## 5. Verdict

**C1-READY DRAFT, with one signature already against the coded form.** Rivals and null are named, each has a
signature with direction and size, and conditions are written. Teacher-only and the null are refuted by every source
(3.1) and carry little information. Against the coded form, the reciprocity-by-stratum signature (3.2) is met by the
published grade-7 values: help outside mutual friendship (36–37% of arcs) is impossible in the coded rules. That is a
specification finding for the reviewer (directed friendship and a non-friend tie, K17 proposals 1–2), not a reason to
withhold C1. What stays unobservable at the model's age: maths-help non-friend shares (3.3), helper competence in
academic help (3.4) and practice tipping (3.5); no help-nomination dataset is held or open, so every network signature
rests on published tables from ages 11–14.

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `peer-help-networks` record, world.py (`make_friends` l.2333–2351, `practice_game` l.2472–2499, constants
l.554–563, the peer-help block l.1666–1690), K17 (van Rijsewijk 2020 Tables 2–5 and its strata, Shin 2023, Kilday &
Ryan 2022, Araya & Gormaz 2021) and I2 8.1 (Centola 2018). No model output was opened and the simulator was not run.

**Verified.**
- The form matches the code:
  - nominations weighted by level gap, made mutual by `tie |= tie.T`;
  - peer help only to friends, weighted exp(4 × share);
  - PEER_SHARE .4;
  - the memory-majority rule with MEMORY 12 and conform σ(2 × identity).
- The figures match K17 and I2:
  - van Rijsewijk 2020 strata: 63.0 / 25.9 / 11.1% of arcs, and returned about .61–.64 among mutual friends;
  - Shin: density .07 / .06, 1.69 helpers named, centralisation .32 against .15, η .25;
  - Araya & Gormaz: "three times more";
  - Centola: 6% below 25%.
- The null and the record's rivals are named. The conditions are written. 3.1, 3.3, 3.4 and 3.5 are observable and
  directional, and each says what would sink the form.

**Verdict: REVISE.** The gaps:
1. **3.2's claim that the published values already sink the coded form does not separate the form from the
   nominations rival.**
   - In the data, the friendship strata come from directed friendship *nominations*.
   - In the world, friendship is a latent mutual tie.
   - A world mutual friendship that one child fails to nominate shows up as one-sided in the data. Measuring the
     world's friendships by nomination, which is the nominations rival applied to the friendship layer, can put world
     help arcs into the "one-sided friendship" stratum, and can also lower overall reciprocity.
   - So the 36–37% of arcs outside mutual friendship is not, on its own, beyond the coded form.
   - The fix: state that the harness scores *both* layers as nominations (K17 `m4_nominations` for help, and an
     equivalent for friendship) before the stratum split counts. Alternatively, rest the structural claim on 3.3. The
     non-friend stratum (no tie in either direction, 11%) is the cleaner test, because there the form's prediction is
     exactly 0 whichever way friendship is scored, except for friendships that were never nominated at all.
2. **3.5 contradicts the verdict.** The draft says this sub-claim "cannot reach C1 at the model's ages until" an
   on-age source exists. C1 does not need on-age data. The signature (a jump of ≥ .4 between adjacent committed-share
   bins) is written. Restate it as C1 specified, with C5 out of conditions at school age. Also note that Centola's
   72–100% is for 25–27% committed, not for all of C ≥ 25%.
3. **Minor.** Friendship is truncated to F_MAX per learner after it is made mutual (`[:F_MAX]`), so above 12 friends a
   tie can be one-sided in `w.friends`. "Every friendship is mutual" holds below the cap. Say so. The record's next
   step (narrow the M4 band) is not addressed. That is not a C1 requirement, but the record should keep it.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or the 7 Nov check, from this file, the
record in `mechanisms.yaml`, `world.py` (`make_friends`, the peer-help block) and the floor reads of the
explaining statistics (`diag/README.md` row 222 and the row 222 diagnostic's definitions; spent seeds, development
evidence), used only for the two explaining rivals the record gained on 19 Nov. No M4 value was read.

**1. 3.2 and 3.3 with the friendship layer scored as nominations (check gap 1).** The check is right: the data's strata
are built from directed friendship nominations, the world's friendship is a latent mutual tie, so the world must be
scored the same way before the strata count. The friendship scorer is stated as a nomination model: each child
nominates each latent friend independently with probability ρ (nomination recall), and no one else. Then, since the
world's help arcs all run inside latent friendship:
- the form predicts the help arcs' strata in proportions **ρ² (both nominate), 2ρ(1 − ρ) (one-sided) and (1 − ρ)²
  (neither: "non-friends")** (derived; assuming whether a friendship is nominated does not depend on help between the
  pair, stated);
- ρ is estimated from the same data, not chosen: under the form's mutual latent friendship the reciprocated share of
  friendship nominations is r_f = ρ² / (ρ² + 2ρ(1 − ρ)) = ρ/(2 − ρ), so **ρ̂ = 2r_f/(1 + r_f)** (derived);
- **3.3 restated (the cleaner test, as the check suggests).** The who-knows rival adds help to competent non-friends, so
  it predicts a non-friend share of help arcs above (1 − ρ̂)² by its own amount (K17's calibration range 8-15% of arcs).
  **Rules:** a non-friend share whose interval lies wholly above (1 − ρ̂)² + .04 (half the rival's lower bound) and
  includes (1 − ρ̂)² + .08 or more sinks the form in favour of who-knows; an interval that includes (1 − ρ̂)² and lies
  wholly below (1 − ρ̂)² + .04 sinks who-knows. The draft's "the form predicts exactly 0" holds only for latent
  friendship and is withdrawn as an observable claim.
- **3.2's "the published values already sink the form" is withdrawn.** With friendship scored as nominations, help
  outside reciprocated friendship is 1 − ρ² of arcs under the form, which can match van Rijsewijk 2020's 36-37% at
  ρ ≈ .8. 3.2 is kept against the nominations rival as drafted (it needs event logs and nominations on the same
  children, C4), with the friendship layer scored the same way in the world.

**2. 3.5 (check gap 2).** Restated: **C1 specified**; the signature (a jump of at least .4 in adoption between adjacent
committed-share bins, against simple contagion's smooth rise) is written; that the only source is adult laboratory data
puts the sub-claim **outside its conditions at school age, a C5 matter**. Corrected: Centola et al.'s 72-100% adoption is
for committed shares of 25-27%, not for all C ≥ 25%.

**3. Minor (check gap 3).** Friendship is made mutual and then truncated to F_MAX 12 per learner, so above 12 friends a
tie can be one-sided in `w.friends`; "every friendship is mutual" holds below the cap. The record's next step (narrow
the M4 band to the mean's uncertainty) is kept beside the C2 step.

**4. The two explaining rivals added to the record on 19 Nov.**
- **explain-goal-gate** is the current form kept as a named rival (an automated friend explains only if her mastery
  goal > 0). It is the form, so it carries no signature of its own (as with attribution-persistence's mindset-mediator);
  explain-competence-rate is signed against it.
- **explain-competence-rate** (competence sets the rate; performance-approach lowers it; mastery adds nothing).
  Observable: among helpers who have automated the skill, P(explain | mastery goal > 0) − P(explain | mastery goal ≤ 0)
  (the floor reads' gap_map). The form gives **exactly 1** (the gate is deterministic: derived from the code); the rival at its
  prior centre gives **−.025** (the floor reads' PROB read; about 0, its mastery term being absent and performance-approach
  correlating .3 with mastery). **Rules:** a gap interval that includes −.025 and lies wholly below **.49** (the midpoint)
  sinks the form in favour of explain-competence-rate; an interval that includes 1 and lies wholly above .49 sinks the
  rival. Its second statistic, r(explains, performance-approach) (form +.129, rival −.198), is supporting. No corpus logs
  who explains (C4).

**Verdict after revision: C1-READY.** Gap 1: both layers scored as nominations, ρ estimated from the data, 3.3 the
structural test and 3.2's claim withdrawn; gap 2: 3.5 C1 specified, C5 out of conditions; gap 3: noted. Every rival in
the record and the null has a signature: null and teacher-only 3.1, nominations 3.2, who-knows 3.3 (and 3.4),
explain-competence-rate item 4; explain-goal-gate is the form.

**Revision round 2 (answering the first cross-family check, below).**
- **ρ from an arc-level measure.** The friendship reciprocity used is the **share of friendship nomination arcs that are
  reciprocated**: under the nomination model each arc i → j exists with probability ρ and is returned with probability
  ρ independently, so that share is **ρ** itself and **ρ̂ = the arc reciprocity** (round 1's ρ/(2 − ρ) is the share of
  connected dyads that are mutual, a different measure, and is withdrawn). The strata of help arcs under the form stay
  ρ², 2ρ(1 − ρ), (1 − ρ)², and the 3.3 rules stand with this ρ̂.
- **The explaining gap, conditioned as the floor reads define it.** gap_map is computed over eligible events only: a friend who
  is asked, has automated the skill, **and does not pass a misconception** (the misconception route, when it fires on a
  trap item, comes first and is excluded). On those events the form explains iff her mastery goal > 0, so the gap is
  exactly 1 **on that conditioning** (derived from the peer-help block); unconditioned it would be below 1. The rules of
  round 1 item 4 are restated on the eligible events.
- **explain-goal-gate signed.** In the record it is a family: the goal gate at scale EXPLAIN_GOAL_SCALE s, mixed with the
  constant rate below 1, so it predicts **gap_map = s** (the floor reads: s 1 → 1.000, s .5 → .504, s 0 → .003). The full
  gate (s = 1) is the form; a partial gate is the rival proper. **Rules on the same statistic:** a gap interval that
  includes .5 and lies wholly inside (.25, .75) sinks the form (s = 1) in favour of a partial goal gate and sinks
  explain-competence-rate (about 0); an interval wholly above .75 that includes 1 favours the form; an interval wholly
  below .25 that includes −.025 favours explain-competence-rate (the round-1 rule at .49 is kept for the form against
  that rival).

**Revision round 3 (answering the second cross-family check, below).**
- **The cap carried into the formulas.** The nomination scorer works on the world's friend lists (`w.friends`): each
  learner nominates each listed friend with probability ρ. The cap leaves a share κ_c of list entries one-sided
  (listed by one learner only). Measured on the built world (`diag/c1_peer_cap.py`; build only, no run): **κ_c = .0049
  and .0048** (seeds 0, 1; 16 and 11 learners at the cap). Then, exactly under the nomination model: the arc reciprocity
  of friendship nominations is **ρ(1 − κ_c)**, so **ρ̂ = r_arc / (1 − κ_c)**; a help arc in a mutual-listed pair falls in
  the strata ρ², 2ρ(1 − ρ), (1 − ρ)², and one in a one-sided-listed pair (help flows only to listed friends) in 0, ρ,
  1 − ρ. With κ_h the share of help arcs in one-sided-listed pairs (computed in the world with the help log; bounded
  above by the entries' share when help is spread over listed friends, about .005), the form's non-friend share is
  **(1 − κ_h)(1 − ρ)² + κ_h(1 − ρ)**, which replaces (1 − ρ̂)² in the 3.3 rules (the rival's added .08-.15 and the
  half-way bound .04 are unchanged).
- **The nominations rival's own signature.** It is a measurement claim: observed help ties are nominations, so the data
  should match the world scored as nominations, not as events. Signature (3.2, restated): the help network's reciprocity
  in the data against the world's, computed both ways (event-scored, and nomination-scored with K17's `m4_nominations`
  and the friendship scorer above). **A data interval that includes the nomination-scored value and lies wholly on its
  side of the midpoint of the two sinks the event-scored form in favour of the nominations rival; one that includes the
  event-scored value on its side sinks the rival.** Round 1's "matches to within .05" rule (event logs and nominations
  on the same children) is withdrawn. The two world values are computed before registration; if their intervals
  overlap, 3.2 does not separate for that design.

**Revision round 4 (answering the third cross-family check, below).**
- **3.1, the outcome that sinks the form in favour of teacher-only and the null.** Both predict that no help request
  goes to a classmate: a classmate share of **0** and a peer-help density of 0. The form sends a request to a peer with
  probability PEER_SHARE .4 on short items when the asker has a listed friend, else to the teacher, so its classmate
  share s_form is .4 times the share of requests that are on short items from learners with friends: positive, at most
  .4 (derived), its value computed in the world for the registered setting. **Rules:** a classmate-share interval that
  includes 0 and lies wholly below s_form/2 sinks the form in favour of teacher-only and the null; an interval wholly
  above 0 sinks them (every source read, e.g. Araya & Gormaz's about .75 of requests to classmates, already does). The
  density version is the same rule with the form's computed density.
- **κ_h is computed, not bounded.** The round-3 bound (κ_h at most about the entries' share) is withdrawn: helper choice
  is skill-weighted (exp(4 × the friend's share of limit)), so one-sided entries can draw more or fewer help arcs than
  their share. κ_h is computed in the world from the help log for the registered setting, and the 3.3 formula uses it.
- **The nominations rival is a measurement rival, and its signature decides the measurement.** Its claim (the record's
  M4N) is that the observed ties are nominations of who generally helps, so the M4 statistics must be read from a
  nomination-scored world, while the current simulator statistic scores help events. "Sinking the form in favour of
  the nominations rival" therefore means sinking the **event-scored reading of the form** (the statistic as it stands),
  not the help-generating rules, which both readings share. That is what 3.2 does: a data interval including the
  nomination-scored value and wholly on its side of the midpoint sinks the event-scored reading in favour of the rival
  (the record's M4 statistics then move to nomination scoring); one including the event-scored value on its side sinks
  the rival. The help-generating rules are tested by 3.1, 3.3 and 3.4 under whichever scoring 3.2 selects.

**Revision round 5 (answering the fourth cross-family check, below): the who-knows mixture, corrected.** If a share a
of help arcs goes to genuine non-friends (no friendship listed either way, so neither member nominates the other) and
the rest follows the form, the nomination-scored non-friend share is **a + (1 − a)B**, B = (1 − κ_h)(1 − ρ)² + κ_h(1 − ρ)
the form's own (rounds 1-4). The rival's range a ∈ [.08, .15] (K17) therefore predicts a share in
**[.08 + .92B, .15 + .85B]**; the form predicts B. **Rules (replacing round 1's B + .04 and B + .08):** with
m = (B + .08 + .92B)/2, the midpoint of the form's value and the rival's lower end, a non-friend-share interval that lies
wholly above m and includes a value in [.08 + .92B, .15 + .85B] sinks the form in favour of who-knows; an interval that
includes B and lies wholly below m sinks who-knows. B, ρ̂ and κ_h are computed as in rounds 1-4.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 7 Nov check and the revision rounds (prompt: `c1_crosscheck.py`, the brief the earlier cross-check pass
used; about $0.03 a call). Five rounds:
1. REVISE: ρ/(2 − ρ) is the dyad measure, not the arc one; explain-goal-gate needed a signature; the gap is exactly 1
   only on eligible events. Round 2.
2. REVISE: the F_MAX cap leaves one-sided entries, which the formulas ignored. Round 3 (κ_c measured on the built world:
   .0049, .0048; `diag/c1_peer_cap.py`).
3. REVISE: 3.1 sank the rivals but gave no sink of the form in their favour; κ_h's bound did not follow; the nominations
   rival is a measurement rival. Round 4.
4. REVISE: the who-knows mixture is a + (1 − a)B, not B + a. Round 5.
5. **PASS**: all three gaps answered; new problems none.
