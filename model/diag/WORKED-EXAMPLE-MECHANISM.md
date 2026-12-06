# Worked examples: what the sources say, what the model does, and three candidate mechanisms (22 Nov 2026)

A design note for work queue rows 55 and 188 and known answer B6. It is not a pre-registration, and nothing was run. No
model setting, default or `release_base.py` was changed. The sources were read on 22 Nov from the copies David supplied
(the page-level record is in `SOURCE-CHECKS.md`, three entries dated 22 Nov):

- Kalyuga, Chandler, Tuovinen & Sweller 2001, *J Educ Psychol* 93(3), 579-588, doi:10.1037/0022-0663.93.3.579
  ("Kalyuga 2001").
- Kalyuga, Ayres, Chandler & Sweller 2003, *Educational Psychologist* 38(1), 23-31, doi:10.1207/S15326985EP3801_4
  ("Kalyuga 2003").
- Barbieri, Miller-Cotto, Clerjuste & Chawla 2023, *Educational Psychology Review* 35, article 11,
  doi:10.1007/s10648-023-09745-1 ("Barbieri 2023").

## 1. What the theory and the sources say

**For a novice.** Problem solving without schemas runs a means-ends search, which loads working memory and leaves
little for building the schema (Kalyuga 2001 p. 579; 2003 p. 26). A worked example removes the search and points
attention at each problem state and its move. The benefit is a gain-side effect: more of the attempt goes into schema
construction.
- Kalyuga 2001 Exp 1, same-session tests: d +.61 at stage 1 and +.97 at stage 2 (Table 1, p. 583).
- The worked-example learners rated the material easier: 3.9 against 5.4 and 6.2 on a 9-point scale (Table 1).
- They also spent less time on instruction: 57% and 73% of the problem solvers' time (Table 1).
- Barbieri 2023 pools mathematics studies from grade 1 to adults: g .48 [.36, .60], k 55 studies (p. 19).

**For an expert.** A learner with partial or full schemas no longer needs the search. A worked example then duplicates
guidance the schemas already give. "Cross-referencing and integration of related redundant components will require
additional working memory resources", and redundant information "is frequently difficult to ignore" (Kalyuga 2003
p. 24). The cost is again on the gain side: extra load during study. The experts did not lose time to the examples;
the cost came from the load.
- Kalyuga 2001 Exp 2 stage 2: d -.94 (Table 2, p. 586).
- The worked-example group rated the material harder (5.0 against 3.7; rating d +.71).
- It failed more test attempts (9.6 against 4.0) after a shorter instruction time (70% of the problem solvers').
- The authors reject instruction time as the cause (p. 587).

**Where the crossover falls.** Neither source states it. From the printed scores (out of 12):
- The advantage is large where the problem solvers score 3.7-3.8 (Exp 1 stages 1-2).
- It is small and not significant at 5.4 (Exp 1 stage 3, d +.24).
- It is reversed at 10.2-10.6 (Exp 2, d -.29 and -.94).

Exp 2 used a different, easier task, so these scores locate the crossover only roughly. Expertise was set by training
stages, not measured per learner. Barbieri 2023 could not pool prior knowledge. Of the 12 articles that tested it,
three favour high prior knowledge, five favour low prior knowledge (all with incorrect examples), and four found no
difference (pp. 22-23).

**What none of the three gives:**
- an effect at a delay: Kalyuga tests in the session; Barbieri codes no test timing;
- a size for ages 8-11: Barbieri's five elementary studies are not estimated apart;
- a moderator for the comparison condition or for fading: neither was coded or estimated;
- any storage or forgetting rate for studied solutions.

**Design facts B6 does not copy.**
- Kalyuga's worked arm alternated example and problem: 12 examples and 12 problems against 24 problems (p. 581), and
  23 + 23 against 46 (p. 585).
- In Barbieri's Table 1, 29 of 43 articles pair examples with practice problems (counted here, pp. 14-17).
- In Kalyuga's problem-solving arm, the correct program was shown after three failed attempts (p. 581). That arm is
  failed generation followed by feedback, not unaided retrieval.

## 2. How the model represents it now

`world.attempt` treats a worked example as an assisted attempt (`assist=True`):
- the overload term counts two fewer unautomated elements;
- eta gains +0.5 (more successes, so more recall-credited gain);
- the module docstring (line 28) halves the practice gain "on elements the learner has already automated".

- **Base (R55_WE 0):** every assisted short attempt's gain is halved; the composite branch halves only automated ones.
  B6 passes by the wrong route: novices +.028 (P .96), top third -.253, so experts are harmed by the halving (row 55
  release base, a file not in this repository).
- **Level 1:** the halving applies only above `auto_at(ROLE_AUTO_LOAD)`, as the docstring says. A worked example stays
  a retrieval (with the +0.5 support, effort bonus and spacing credit). Under G9, a success is a kind-1 event, stored
  at G9_R102_AR 159.6 x (1 - R).
- **Level 2:** level 1, plus the worked example is a studied solution:
  - gain factor FAIL_LEARN .5;
  - no spacing credit;
  - item memory updated as a study;
  - a kind-3 G9 event, stored at G9_R102_AS .5 x (1 - R).

**Why level 1 fails (experts gain too).** B6's top tercile sits on a skill introduced on day 0, so few of its components
are past the automation threshold by days 0-3. The halving rarely fires for them. They get what novices get: overload
relief, the +0.5 success boost and full retrieval credit (t3 +.135 against novices +.186; reversal +.057). The model
keys the expert cost to a binary automation threshold. Kalyuga's experts had "partially constructed schemas" (2001
p. 580) and scored 9.4-10.6 of 12, so their cost is graded and applies before automation. The world also has no
redundancy load: assistance only ever removes elements (row 188).

**Why level 2 fails (a studied solution stores too little).** On the release base, an event's R is read on the trace
(G9_F1_RTRACE; R .75 x ret after the first event), and the ratio AR / AS is 159.6 / .5 = 319:
- one recalled success in the problem-solving arm stores as much as about 319 studied examples at the same R;
- so at day 7 a worked example's gain decays on a component that has almost no storage strength;
- novices read -.133 (P .00) and the top third -.760.

G9_R102_AS and AR were calibrated on spent seeds to B1 (retrieval against restudy), B2 and P13 (row 102). Their
restudy arm re-exposes material already studied. Roediger & Karpicke 2006 and the Rowland 2014 studies all give an
initial study before the restudy or test arm. AS was therefore never fitted to the first encoding of a solution the
learner has not yet seen, and level 2 extrapolates it there. Rowland's own split points the same way: test arms whose
retrievals mostly failed, without feedback, end near restudy (g .03, initial success 50% or less; Table 1, p. 13). A
319:1 storage ratio per success has no counterpart there for a low-success novice.

## 3. Candidate mechanisms

Each candidate is a form to screen, with its settings split into those the sources fix and those that remain
judgement. The readings are what a correct form should show, not predictions of a run.

### M1. A graded redundancy load for known steps (row 188's sourced expert cost). Ranked first.

**Form.** On an assisted attempt, the worked steps the learner already knows add load instead of relieving it:
- each element adds `RED_C x frac`, where `frac = theta / L` of its component;
- the extra load enters `overload` in `p_of` and therefore reaches gain through `exp(-GAMMA_L x overload)`;
- the two-element relief stays for steps the learner does not know.

This load replaces the 0.5 halving as the expert route, so the cost is not counted twice. Level 1's rule is kept for
the gain factor; level 2's study form is not used. The composite branch takes the same term, since P4 runs composites.

**Fixed by the sources:**
- the sign: load rises with a worked example for experts and falls for novices (Kalyuga 2001 ratings, Tables 1-2);
- the cost is in processing, not time (2001 p. 587; 2003 p. 24);
- it grows with knowledge before automation: "partially, or even fully, constructed schemas" (2003 p. 27).

**Judgement:**
- `RED_C`;
- whether `frac` or a known-fraction readout weights it;
- how the cost carries to 7 days (through gain only, by construction).

The performance sizes (+.79 novice mean, -.94 expert, same session) are targets, not settings.

**Readings.**
- B6_novice: about level 1's +.19 (novices know few steps), clear "+" at 3 SE.
- B6_reversal: "-" at 3 SE, from the top third gaining less, not from novices gaining more.
- P4_expert: toward [[sealed], [sealed]] (Tetzlaff 2025 d [sealed]).
- P4_novice: not away.
- B1, B2, B3, B7, B8, P13: bit-identical (no assisted attempts).
- SA1: not away from level 1's +.07 toward; its learners know little on day 0.

### M3. B6 read on its source's design (a known-answer correction, run beside M1). Ranked second.

**Form.** No world change:
- B6's worked arm alternates example and problem (assist share .5, alternating) instead of assist share 1.0;
- the same-session check (day 3) is the sourced contrast;
- the 7-day check is kept, reported as an extrapolation until row 213 finds a delayed, on-age estimate.

**Fixed by the sources:**
- the alternation and the .5 share (Kalyuga 2001 pp. 581, 585; Barbieri Table 1, 29 of 43 paired);
- same-session testing (2001 pp. 581-586);
- feedback after three failures in the problem arm (p. 581). Whether the evaluator's problem-solving arm shows the
  answer should be checked.

**Judgement:** whether the 7-day check stays scored. That is David's call (row 213 b), because changing a known answer
is a decision.

**Readings.**
- Under level 2, the paired problem gives each studied solution a retrieval soon after it, so the 7-day novice
  deficit should shrink.
- Under level 1 alone, the reversal stays "+" (no expert cost). M3 cannot stand in for M1.
- B1, P4 and SA1: untouched (B6 only).

### M2. First encoding of an unseen solution stored apart from restudy. Ranked third.

**Form.** Level 2's study form, with a separate storage rate `AS_ENC` for a worked example on a step the learner has
not encoded. "Not encoded" means the component's G9 storage strength is below a cut, or `frac` is below the automation
threshold. Restudy of stored material keeps row 102's AS.

**Fixed by the sources:**
- AS's calibration domain is restudy (the B1 sources);
- for low-success learners, the retrieval advantage is near zero without feedback (Rowland Table 1 and Table B1).

**Judgement:**
- `AS_ENC` and the cut. No source gives a storage rate for first encoding, or forgetting of studied examples at a week;
- whether a novice's rare successes should keep AR in full.

A screen would read B6 across `AS_ENC` from AS (.5, level 2) to the value at which a studied example stores as much as
an attempt at the novice's own success rate. That is a sensitivity, not a fit.

**Readings.**
- B6_novice: from -.13 toward level 1's +.19.
- B6_reversal: "-" only through the top third's restudy AS, which is the storage route the sources do not describe.
  So M2 alone repairs the novice part by a plausible route and leaves the expert part on an unsourced one.
- B1: bit-identical (B1's restudy arm is `restudy()`, not an assisted attempt).
- P4 and SA1: both carry assisted attempts after instruction, so both move. Their sign is not fixed in advance.

### Ranking

1. **M1 with M3**: the one pair whose every route the sources name.
2. **M1 alone**, if David keeps B6 as it stands.
3. **M2**, only after a source gives forgetting of studied examples at a delay. Barbieri 2023 does not: it codes no
   test timing. So row 213's delay moderator is still unfound.

Level 2 should not be revived without M2. The row 55 release base already showed it conflicts with row 267's storage
settings.

## 4. Open

- B6's problem-solving arm: does it show the solution after failures, as Kalyuga's did?
- A delayed, on-age worked-example estimate (row 213 a). Barbieri 2023 has none.
- Whether the redundancy load should also reach split attention (SA1) and fading designs. Kalyuga 2003 pp. 25-28
  reports the same reversal for split attention, redundancy and modality.
