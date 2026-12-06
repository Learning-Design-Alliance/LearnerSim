# G4_map: blind re-derivation as gaming the system

4 Nov [sealed] Blind: read only `targets.yaml` (G4_map, G3, G2 entries), `patterns.py` (`v5b_patterns`), `world.py`
behaviour-code lines, `out/audit/target-ages*.md`, and the sources below. No out/, traces, status, queue, result,
preregistration, ledger or simulator-quoting review was opened. Nothing is committed.

## What the harness computes

`patterns.v5b_patterns`: `G4_map = corr(g[:, W.MAP], harvest)`, where

- `g` is `W.goals(w, learners, MATHS)`, the **latent mastery-approach goal read at the end of the run**, with no
  measurement error added;
- `harvest` is, per learner, the share of year-2 maths attempts (`day >= SUMMER_AT`) coded `behav == 3`
  ("answering wrong on purpose to be shown the answer"). It is an exact log count, not a detector;
- the unit is the learner (N 1500), it is a Pearson r, and there are no controls;
- the gaming code `behav == 1` is a separate behaviour and is **not** in this statistic.

Under harvesting is gaming the system, so the estimand needed is r(mastery-approach goal, frequency of gaming)
across learners aged about 8.5-10.5 in tutor or computer practice.

## What the gaming literature reports

| Source | DOI (Crossref) | Read | Sample, age | Goal measure | Gaming measure | Printed result |
|---|---|---|---|---|---|---|
| Baker, Walonoski, Heffernan, Roll, Corbett & Koedinger 2008, "Why students engage in 'gaming the system' behavior in interactive learning environments", JILR 19(2) 185-224 | none (no Crossref record found; as `target-ages-verified.md`) | FULL (author PDF, pp. 199-215) | ASSISTments study: 323 students, two urban Worcester schools, grade not stated, end-of-year survey (p. 205) | Single 5-point item "My goal when using the ASSISTment system was to learn new things." (Table 2, mapped to H1/H10) | Knowledge-engineered detector: clustered hint abuse and guess-and-check (Walonoski & Heffernan 2006), whole year (p. 206) | r = 0.03, F(1,323) = 0.24, p = 0.62 (p. 214) |
| Same paper, Cognitive Tutor Study One | none | FULL | 102 students, ages about 12-14, Pittsburgh suburbs, one two-period lesson (p. 200) | Two 4-option multiple-choice items, performance vs learning orientation, adapted from Mueller & Dweck 1998 (p. 201) | Latent-response-model detector trained on observations (p. 200) | r = -0.03, F(1,100) = 0.09, p = 0.76; r = -0.06, F(1,100) = 0.41, p = 0.52, "between gaming and performance goals" (p. 207). Coding of the 4 options to a number not printed |
| Baker, Roll, Corbett & Koedinger 2005, "Do performance goals lead students to game the system?", AIED 2005 | none found | FULL (author PDF) | Same 102 students as CT Study One: **not independent** | Performance goals = performance-oriented answer on both items | Detector, harmful gaming | r = 0.00 with performance goals (Table 1); F(1,100) = 0.78, p = 0.38 (harmful), F(1,100) = 0.0, p = 0.99 (non-harmful) |
| Fancsali, Bernacki, Nokes-Malach, Yudelson & Ritter 2014, CogSci | none checked | ABSTRACT (search snippet; PDF host returned 503) | 273 Cognitive Tutor users, grade not read | Embedded achievement-goal questionnaires | Hint-seeking and glossary use, **not gaming** | No number read |
| Hershkovitz, Baker, Gobert & Nakama 2012, ICLS | none found | TITLE/ABSTRACT only (ISLS repository blocked) | Middle school, science microworld | Goals, attitudes, beliefs | Disengaged behaviours; whether gaming and a mastery goal are in the path model not established | No number read |
| Muldner, Burleson, van de Sande & VanLehn 2011, UMUAI 21, 99-135 | 10.1007/s11257-010-9086-0 (title, Muldner, 2011 match) | ABSTRACT | College physics (Andes); high-school Algebra CT replication | Not established that any goal survey was used | Gaming detector | Student predicts gaming better than problem; no goal correlation read |
| Peters, Arroyo, Burleson, Woolf & Muldner 2018, ITS 2018 | 10.1007/978-3-319-91464-0_41 (title, Peters, 2018 match) | ABSTRACT (snippet) | MathSpring | Not established | Gaming | No goal correlation read |
| Beal, Qu & Lee 2008, JCAL 24(6) 507-514 | 10.1111/j.1365-2729.2008.00288.x (title, Beal, 2008 match) | SECONDHAND (press summary) | 91 high-school students | Self-concept, value, expectancy, ability beliefs: **no achievement goal** | Guessing, help use | No number read |
| Andres, Hutt, Ocumpaugh & Baker 2022, ICCE | none checked | FULL | 99 sixth-graders, Betty's Brain | Interview-coded mastery/performance approach | Affect and SRL behaviours; **no gaming measure** | Not applicable |

No meta-analysis of goal orientation and gaming the system was found. No study below age 12 relating a goal to
gaming was found. Paquette & Baker (10.1080/10494820.2019.1610450) and the detector papers report detectors, not
goal correlations. Fritz et al. 2023 (the current source) is academic dishonesty, which rules out as the
construct; its numbers no longer bear on G4_map.

The one estimate on a mastery-type item is Baker 2008's ASSISTments r = 0.03. A 95% interval reproduced from the
printed r and df (Fisher z, N = 325 from F(1,323)), **labelled as computed here, not printed**: [-0.079, 0.138].
CT Study One's r = 0.00 (N 102, Baker 2005 Table 1) reproduces to [-0.194, 0.194], but its sign for the
mastery side follows only if "not performance on both items" is read as the mastery pole. The paper does not say
how the items were scored.

## Mismatches against the harness (best source: Baker 2008 ASSISTments item)

- **Goal:** one task-specific "learn new things" item, not a mastery-approach scale. Its reliability is not
  reported, and a single item cannot give one. The harness goal is latent and error-free. The source r is attenuated
  by an unknown amount, so it cannot be put on the harness scale.
- **Gaming measure:** a knowledge-engineered detector of hint abuse plus guess-and-check. The harness counts harvested
  attempts exactly. The detector's construct is closer to the union of `behav` 1 and 3 than to `behav` 3 alone.
- **Timing:** the survey was given at the end of the year and asked about the year it closed (retrospective and
  concurrent with the gaming). The harness reads the goal at the end of the run against year-2 behaviour. That
  roughly matches.
- **Unit:** learner, Pearson r, no controls. Matches.
- **Age:** grade not stated (two urban Worcester schools, 2004-05). The other studies are ages 12-14 or older.
  The harness is 8.5-10.5. Nothing age-matched exists.

## Verdict: REPORT-ONLY

- No acceptance test is possible under. The only estimate with an interval (reproduced) includes zero, so a
  null world passes it. The estimand is not identified on the harness's latent scale. No source is age-appropriate.
- SOURCE-DESCRIPTION was considered and rejected. A fit to [-0.08, 0.14] would tie a latent, error-free r to an
  attenuated single-item r of unknown reliability, and the direction of the needed correction is known while its
  size is not.
- **What the literature says, for the record:** across three samples (two independent) of middle-school tutor users,
  goal orientation, measured as performance vs learning orientation or as a "learn new things" item, does not
  correlate with detected gaming: r between -0.06 and 0.03, all p > 0.3. Baker et al. 2008 conclude that "students
  do not game because of performance goals" (p. 207). Gaming tracked disliking the tutor or computers, lack of
  self-drive and disliking maths instead.
- **Consequence for the current band (-0.28, -0.06):** it excludes zero and has no support in the gaming
  literature. Every printed gaming estimate lies outside it, above its upper bound. The band came from a construct
  has ruled out, and this review recommends withdrawing it, not re-sourcing it. If the simulator's
  harvest-falls-with-mastery mechanism rests on G4_map, that mechanism has no direct gaming-literature support at
  any age. That is a mechanism question for the maintainer, outside this review.

## Do the G2 sources bear on G4?

- **Baker, Corbett, Koedinger & Wagner 2004, CHI** (10.1145/985692.985741, title/first author/year match; full text
  searched): no goal measure. Performance orientation is only hypothesised (p. 383 and the discussion), so the paper
  does not bear on G4_map. Its observation protocol is the training base for the CT detector used in Baker 2008.
- **Baker 2008** (the G3 source) is the paper that bears on G4_map, through the ASSISTments "learn new things" item
  and the CT Study One goal items. G3_pap and G4_map draw on the same goal items, so the two targets are not
  independent evidence.
- Baker 2005 AIED is a conference report of CT Study One and must not be counted as a second sample.

## Not done

Full texts of Fancsali et al. 2014, Hershkovitz et al. 2012 and Peters et al. 2018 were not read (hosts returned 503
or 403). Gobert, Baker & Wixon 2015 (Educational Psychologist) was not checked. Expedient or executive help-seeking
studies with children (Butler 1998; Butler & Neuman 1995) were not used: they measure help-seeking, not gaming, under
