"""
The whole learner model as one simulator, for the Phase 1 pattern check (PREREGISTRATION.md).

Every equation of the learner model's specification is here once, so that the patterns in
`patterns.py` emerge from one world rather than from a model built for each. No corpus is read.

**Learners.** Capacity b (working memory and speed: develops with age, is not learned), traits pi
(conscientiousness), home h, out-of-school familiarity x with three kinds of setting, and for each of
48 components a stable level theta, below a limit. Six domains of eight components: maths, science,
verbal, history are taught; chess and typing are isolated and used only by the far-transfer branch.
Each learner also has per-domain self-concept beta and value v, a daily state tau, item memory (a
fast trace lasting days and a slow trace built by successful retrieval), and chunks.

**Domains overlap through membership, not nesting.** Omega (components x domains) puts each
component in its own domain and some in others: three science components also in maths (quantitative
tools), three history components also in verbal (reading sources), and argument components shared by
science and history. Coupling is M = scale * (Omega Omega^T + M0) with a zero diagonal and spectral
radius C_COUPLING; M0 is a weak coupling among all components (shared processes).

**Growth (mutualism).** At rest mutualism gives theta = K + M theta (van der Maas et al. 2006), so
each component grows towards an effective limit L = K + M theta: its own limit K raised by the levels
of the components it is coupled to. Growth per school day is intrinsic r * theta * (1 - theta/L) plus
practice; forgetting acts only while a component is unused (v4). Ability enters a response on a log scale, A(theta) = 1.6 log(theta/0.6),
because levels at rest can sit several times above K when coupling is strong.

**Practice.** Each attempt trains the components the item needs, by G * effort * exp(-GAMMA_L *
overload) * (1 - theta/L). Overload = unautomated elements + 0.3 * automated elements - capacity.
High assistance removes two unautomated elements (worked steps) but halves practice on elements the
learner has already automated (redundant reading in place of practice).

**Chunks.** Tasks bind components in hyperedges. When every component of a hyperedge is past
CHUNK_LEVEL of its limit and the learner has practised them together CHUNK_COUNT times, they become
one element for that learner: the item then poses one automated element and its level is their mean.

**Response.** eta = A(C) - delta + memory + idiosyncratic(learner, item) + ZETA * tau -
GAMMA_R * overload + context familiarity (rich tasks) + support, with C = 0.5 min + 0.5 mean over the
item's elements at the learner's grain. A very low tau is a rapid guess (p = 0.25, no learning).

**Beliefs.** Weekly, self-concept moves towards the learner's standing in their class in that domain
and away from their standing in other domains (internal/external comparison); value follows
self-concept; effort follows value, conscientiousness and the class's incentives.

**Platform.** Each school day, in each taught domain: two attempts, two more if yesterday's accuracy
was below 0.55 (a mastery policy), plus optional attempts that rise with conscientiousness. A
component is introduced every 45 school days; 70% of short practice is on the newest, 30% review; a
composite item is chosen 30% of the time once its hyperedge is taught.

Parameters are set by judgement before the first run (v0) and are not tuned to the patterns.

**v1 structural changes** (each prompted by a v0 failure; see README):
- Lessons. When a component is introduced, each learner learns from the lesson before practising, by
  G_LESSON * rate * (L_k / mean L_k) * (1 - theta/L): what they already know in coupled components
  prepares them to learn it (prompted by P1 and P2: v0 had no way for existing knowledge to help
  learning something new).
- Learning rate. rate = exp(RATE_B * b + RATE_V * mean value) scales lesson and practice gains:
  capacity sets how fast expertise is gained (Stern 2017), and motivation, which follows self-concept,
  lets a learner's standing drift (prompted by P7b: in v0 old data predicted as well as recent).
- Elements inside a component. An unmastered component poses 1 + E_INNER * (1 - theta/L) elements,
  as in a separate study (prompted by P4: in v0 a novice was never overloaded).

**v2 structural changes** (each prompted by a v1 failure; see README):
- Self-concept compares by distance (dimensional comparison theory, Moller & Marsh 2013): a learner
  contrasts each taught domain with the other family (maths and science against verbal and history)
  and assimilates with its near partner (prompted by P2: with four subjects compared equally, maths
  and verbal self-concepts both subtracted science and history and so moved together).
- State that day persists. Effort has a learner-level part that carries over from day to day with a
  half-life of STATE_HALF_LIFE school days (fatigue, other priorities, threat last for days), beside
  the daily part (prompted by P7b and P8: with independent days nobody's standing drifted).
- Settings are many. Each rich task is set in its own setting, and each learner has their own
  experience of each of N_SETTINGS settings (prompted by P5: a rich task averages many components,
  so component levels alone cannot make person x task large).

**v3 structural changes** (each prompted by a v2 failure; see README):
- Task-class knowledge. Each learner knows how to do each of N_TASK_CLASSES kinds of whole task (the
  procedure, materials and how the parts fit): psi, standard normal at the start (experience outside
  school), growing only by doing whole tasks of that class, one class a week. It acts as a chunked
  schema for the task: it scales the unautomated elements a rich task poses by 2 / (1 + exp(psi))
  (v3b; v3 added psi to the score directly and left load, a person-level term, dominating). A long task can also take an early wrong turn,
  with a chance that falls as the learner's level and task-class knowledge rise (prompted by P5).
- Mixed strategies. A learner uses the chunked strategy on a composite item with probability
  s = 1 / (1 + exp(-8 (readiness - 1))), readiness = (lowest share of limit / CHUNK_LEVEL) *
  min(1, practice together / CHUNK_COUNT); the chunk counts as formed when s first reaches 0.5
  (prompted by P10: an instant switch has no period of mixed performance).
- Retrieval effort (v3; replaced by stability in v4). A successful retrieval adds MEM_SLOW_MAX * (1 - p) to the durable item trace, p
  being the chance it would succeed, so hard retrievals build lasting memory and easy repeats build
  little; restudy adds MEM_STUDY * (1 - p) (Pyc & Rawson 2009; prompted by P7a and P9).
- Engagement episodes. A learner-level engagement state with a half-life of ENGAGE_HALF_LIFE weeks
  moves both effort and learning rate (prompted by P7b and P8: standing still did not drift).

**v4 forgetting, from the programme's evidence and a literature review**
(a literature note, H2-forgetting-literature.md):
- Item memory has two stores. A short boost MEM_FAST fading with e-folding MEM_FAST_DAYS (its setting's reason joins when its source study is
  published, D0004), and a
  stability S in days with power-law retrievability R = (1 + F t / S)^-C (FSRS form, R(S) = 0.9). A
  first successful retrieval sets S = S0; each later success multiplies S by
  1 + G_STAB * S^-S_EXP * (exp(R_EFF * (1 - p)) - 1), p being the chance it would succeed, so easy
  repeats add little and effortful ones add much (FSRS; Pyc & Rawson 2009); a failure halves S. In skill
  items the durable store adds at most MEM_DUR logits: the lasting gain from practice lives in the
  component, not the item. The v0-v3 slow trace (MEM_SLOW_*) is gone.
- Components forget only while unused. The learned gain above a floor shrinks hyperbolically with
  calendar days since the component was last practised or taught, losing half in KC_HALF days (about
  6.5 months: Tatel & Ackerman 2025); the floor is the higher of the starting level and FLOOR_FRAC of the
  highest level reached. The v0-v3 flat FORGET per school day is gone.
- The domain level has no decay of its own; it follows its components. A summer break of SUMMER_DAYS
  calendar days separates the two school years.

**v5a: cognitive core** (V5-DESIGN.md parts A-E; reviews I3 and J3; patterns registered first):
- Response times. Each attempt takes seconds from its route: worked out (a base plus time per
  element, falling with practice on the component) or the chunked route (fast); low effort shortens
  it (rushing); a rapid guess takes 2-5 s; a hint adds time.
- Transitions as a second route. Each learner-hyperedge is undiscovered until a discovery event, whose
  chance per composite attempt rises with readiness and after a failure (an impasse). After discovery
  the chunked route is chosen with probability pK, which takes over logistically with use; the new
  route starts less accurate (proficiency PROF0, rising with use), so its arrival can dip performance.
  A chunk counts as formed when pK reaches 0.5.
- Attachment. A lesson attaches to anchors: coupled components weighted by how recently they were
  used. The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A -
  ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more
  slowly (half-life KC_HALF * exp(BETA_LAMBDA (A - ENC_MID))).
- Misconceptions. MIS_PER_DOMAIN components per taught domain carry an intuitive misconception, held
  by MIS_PREV of learners at a strength mu. On a trap item the misconception answers instead of the
  correct schema with probability sigmoid(MIS_K (mu - share of limit)); feedback on a trap error
  weakens mu in proportion to the correct schema's strength, never below MIS_FLOOR of its peak. A
  lesson met with a stronger misconception than anchor strengthens the misconception (a hybrid) and
  halves the lesson's gain.
- Task profile. Each item has extraneous elements (adding load), a format (multiple choice has a
  guessing floor of 0.25) and, on misconception components, may be a trap.
- Zone of proximal development. Before answering, a learner may ask for a hint when success looks
  unlikely; a hint removes two unautomated elements, supplies knowledge worth HINT_BOOST logits (v5a2:
  in v5a a hint only lowered load, and hint-only AI did not raise practice) and keeps HINT_GEN of the learning; a hinted
  attempt that still fails ends in a bottom-out answer, which teaches nothing. AI support (for the
  registered experiment): answer-giving (correct 95% of the time, no learning) or hint-only (as a hint).

**v5b: goals behind behaviours** (V5-DESIGN.md parts F-G; review I2; patterns registered first):
- Each learner has, per domain, four achievement goals: mastery-approach, performance-approach,
  performance-avoidance, work avoidance. Each is a stable part (correlated across goals, shared across
  domains with a domain deviation) plus a weekly state. A week of low standing in class lowers
  mastery-approach and raises performance-avoidance; the class's mastery and performance climates
  pull the goals; classmates' work avoidance spreads.
- Goals act through behaviour: effort rises with mastery and falls with work avoidance; help requests
  rise with mastery and fall with performance-avoidance; gaming comes in bursts (mean GAME_BURST
  attempts) started by low value for the domain, frustration and low prior level, not by
  performance goals; careless errors strike on automated skills, more under performance-approach;
  assigned work is left undone with work avoidance and performance-avoidance, less with mastery;
  answer harvesting (answering wrong on purpose to be shown the answer) rises with work avoidance and
  performance-approach and falls with mastery. Gamed and harvested attempts teach nothing.
- v5b2: every motivation-to-behaviour link is multiplied by GOAL_SCALE = 0.3, one factor calibrated on
  G1 (v5b's links made every goal-behaviour relation 2-4 times its real size and set off a loop
  between value, gaming and self-concept). G1 is a calibration target from v5b2; the rest are tests.

**v5c: other agents** (V5-DESIGN.md part H; reviews J1, J2; patterns registered first):
- Monitoring (prompted by v5b's H1). A learner judges their chance of success as
  sigmoid(m * logit(p) + 0.5 (1 - m)), with monitoring accuracy m = 0.3 + 0.7 sigmoid(2 z) rising with
  their level z in the domain: novices are poorly calibrated and overconfident. Help requests and
  confidence in discussion use this judgement, not the truth.
- Dispositions (prompted by v5b's G2 and S1). Each learner has a stable propensity to game and to
  harvest answers, added to those behaviours' logits (spread GAME_DISP_SD, HARV_DISP_SD).
- Friends. Each learner has N_FRIENDS friends in their class, chosen by similarity of level.
- Peer help. A help request goes to the most able friend PEER_SHARE of the time. A friend who holds the
  misconception on a trap item passes it on; a friend who has automated the component and holds a
  mastery goal explains (knowledge supplied, the asker does the work, the helper learns by explaining);
  otherwise the friend gives the answer (no learning).
- Teachers. Each class's teacher knows each misconception with probability TEACHER_KNOWS and, for a
  taught component whose misconception they know, teaches against it weekly.
- Parents. A learner's parent helps with optional homework with probability rising with home
  resources; help is intrusive (gives answers) more often for learners with low prior level, otherwise
  supportive (hints).
- Discussion. Partners who disagree end on one answer: each takes the other's with probability
  sigmoid(SWITCH_K (own judged chance - partner's)). Partners who are both wrong reach the right answer
  together with probability CO_CONSTRUCT times their mean share of limit. Reaching the right answer
  through discussion teaches like a hint and weakens the misconception; adopting a wrong answer on a
  trap item strengthens it, as a misconception passed on in help does.

**v5c2** (prompted by v5c's M1, M3 and M4):
- Reasons, not only confidence. A partner's answer persuades through confidence and through the
  reason that comes with it: ARG * (s_other - s_self), where s is the share of limit on the component
  for a right answer (an understanding the partner can follow), MIS_ARG times the misconception's
  strength for a wrong answer on a trap item (plausible but less demonstrable; Laughlin & Ellis 1986),
  and 0 otherwise. A central source gives a bare answer (s = 0).
- Friendship is mutual and sociability varies. Each learner nominates Poisson(N_FRIENDS / 2, scaled by
  a sociability with spread SOC_SD) classmates by similarity; friends are those nominated either way.
  Help goes to a friend chosen with weight exp(HELP_SEL * share of limit on the component), not always
  to the most able one, so help is exchanged across components; a learner with no friends asks the
  teacher.

**v5c3** (prompted by v5c2's M2: with reasons, even pairs of similar level always converged on the right
answer, where children without feedback regress as often as they improve, Tudge 1992):
- A reason persuades only as far as the listener can follow it: the reason term is weighted by the
  listener's own share of limit on the component (demonstrability needs a shared conceptual system;
  Laughlin & Ellis 1986). Novices are moved by confidence; learners who partly understand, by reasons.

**v5d: belonging, identity and agency** (V5-DESIGN.md part J; review I2; patterns registered first):
- Belonging in each domain = the class's affordance (how far it offers membership) times
  sigmoid(appraisal) (Walton et al. 2023). The appraisal has a stable part and a weekly part pulled
  toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that
  week + BS_REC * standing in class; for learners exposed to a stereotype about their group in that
  domain (STEREO_SHARE, maths and science), low standing costs BS_STEREO more (Walton & Cohen 2007;
  Good et al. 2012). Exposure is a feature of the setting, not a trait of a group.
- Identity with the domain's community moves slowly toward the belonging logit plus ID_REC * standing.
  It weights how far the class's goal climate pulls a learner's goals: 2 sigmoid(2 identity) - 0.5,
  so a learner with low identity moves away from the climate (rejection). Effort gains IDC * identity
  * yesterday's difficulty: difficulty read as identity-congruent raises effort, incongruent lowers it
  (Oyserman et al. 2006). Low belonging raises skipped work.
- Protest: on self-directed attempts, a deliberate wrong answer with logit PROT_BASE - PROT_K * belonging
  logit (behaviour code 4; teaches nothing).
- Agency: agentic engagement each week (mastery goal plus belonging) moves the teacher's support for that
  learner toward the class teacher's warmth + TS_AE * last week's agentic engagement (Reeve 2013).
- Class practices: a learner keeps a memory of the last MEMORY practices seen in classmates and adopts
  the more frequent, updating each day with probability rising with identity with the class (Centola
  et al. 2018); a peer norm per class (hide) says how far visible effort is penalised. When a board of
  the class's top answerers is shown, optional practice falls by exp(-VIS_COST * hide * chance of
  appearing on it) and rises with performance-approach for the rest (Bursztyn & Jensen 2015).

**v6a: levels of mastery, transfer span, discrimination** (V6-DESIGN.md parts L, T, D; reviews K3 and
L1; patterns registered first):
- Familiarity. Each learner and component has a familiarity f in [0, 1], raised by any exposure
  (FAM_G per attempt, FAM_LESSON per lesson, including being shown the answer) and forgetting while
  unused with FAM_HALF_X times the component's half-life. A multiple-choice item is answered by
  recall q or, failing that, by recognition: P = 0.25 + 0.75 (q + (1 - q) FAM_REC f).
- Learning depends on retrieval. An attempt's gain is multiplied by 1 for a success through recall and
  FAIL_LEARN for a failure (feedback still teaches) or a success through recognition alone.
- Levels. A share APPLY_SHARE of constructed short items are new instances away from the taught context
  (distance U(0.1, 0.5)); recall items sit at distance 0.
- Span. Each learner and component has a span (start SPAN0): how far from the taught context the
  learner sees that the component applies. An item at distance beyond the span costs TR_COST logits
  per unit of excess. A success at distance widens the span (SPAN_G x distance); a lesson case adds
  SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV.
- Discrimination. Neighbouring components in a domain have a similarity in [0, SIM_MAX]. When an item
  does not announce its component (review practice, tests), the learner picks the neighbour instead
  with chance similarity x sigmoid(-discrimination), and then answers wrong. Discrimination grows by
  DISC_G each time the choice is made, DISC_ERR times more after a wrong choice; it does not grow in
  blocked practice, where the block announces the component.

**v6a2** (prompted by v6a's LA, LC, LD, LE, TF and TG):
- Lures. Each multiple-choice item has a lure strength U(0, 1): how tempting its wrong options are.
  Recognition helps only against weak lures: P = 0.25 + 0.75 (q + (1 - q) FAM_REC f (1 - lure)).
- Retrieval effort. A success through recall teaches more the less likely it was:
  gain x (1 + RE_C (1 - p)) / (1 + RE_C / 2), p being the item's chance of success in its format.
- Noticing. Beyond the taught context the learner must first notice that the component applies:
  success x sigmoid(NOTICE_K (span - distance) + NOTICE_0), replacing v6a's graded penalty.

**v6b: attribution and persistence** (V6-DESIGN.md part A; review K4; patterns registered first):
- After an outcome on self-directed practice a learner explains it as ability, effort or strategy, or
  something external, by a softmax over: a style per domain (general part STYLE_GEN, domain part
  STYLE_DOM), a mindset (growth lowers ability causes and raises effort causes), their confidence before
  the attempt (an expected outcome gets a stable cause), the item's difficulty (hard items get external
  causes), the class's error climate (raises effort causes), and a self-serving bias SSB (successes
  internal, failures external; Mezulis et al. 2004).
- A failure put down to ability lowers self-concept (AB_BETA), raises performance-avoidance (AB_PAV) and
  lowers effort in the domain by HELP_TAU, decaying by HELP_DECAY a day (helplessness; Diener & Dweck
  1978). Effort or strategy raises effort by EFF_TAU. An external cause lowers value by EXT_VAL.
- Persistence. After each error a learner stops that domain's practice for the day with chance
  sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness
  - Q_MAP x mastery goal - Q_CLIM x error climate).

**v6c: knowledge in pieces** (V6-DESIGN.md part K; review K1; patterns registered first):
- Misconceptions are intuitive fragments (p-prims), N_PRIM per taught domain, each cued by one or more
  of the domain's misconception components (PRIM_OF_Q): a fragment shows up across topics.
- A fragment has a cueing priority for school framing and one for everyday framing. A share
  EVERY_SHARE of each misconception component's trap items is framed in everyday terms, and everyday
  framing cues the correct schema less (its share of limit counts CUE_EVERY times).
- Correction after a trap error, peers and discussion change the priority in the framing where they
  happen, with SPILL of the change in the other framing; a hybrid formed in a lesson is in school
  framing; a teacher who knows the misconception refutes it in both framings.

**v6c2** (prompted by v6c's KP-a and KP-g):
- School practice is school-framed: everyday-framed items appear only in tests and experiments.
- The intuitive answer is read out stably: each learner has one threshold per fragment and framing,
  drawn once, and the fragment answers when sigmoid(MIS_K (priority - cued share of limit)) exceeds
  it. Answers are consistent within a framing and can differ across framings.

**v7a: rival fixes for over-predictable learners** (set by RIVAL; PREREGISTRATION.md v7a):
- A. A test sitting draws on the learner's state that day (persistent state, engagement episode) and a
  shock shared by the sitting's items (TEST_SD).
- B. Test items sit at TEST_DIST from the taught context, so transfer spans enter tests.
- C. The learning rate drifts: an autoregressive term on the log rate (DRIFT_SD, half-life DRIFT_HALF
  days), unrelated to standing.

**v7b: adolescence** (review K5; PREREGISTRATION.md v7b; on only when w.adol is set, by adolescence.py):
- A cohort runs grades 3-8 as cycles of this two-grade year (new_cycle): motivation, beliefs, goals,
  belonging, identity, attribution and intuitions carry over; each new curriculum starts from a level
  set by the last cycle's attainment (CARRY); capacity keeps growing with age.
- Age = 8.5 + grades completed. Pubertal status P = sigmoid((age - onset) / P_WIDTH), onset normal
  (ONSET_MEAN, ONSET_SD).
- Peer weight (1 + P)(1 - RESIST_SLOPE x years past 14) multiplies classmates' work-avoidance pull and a
  pull of each learner's value toward their friends' (FRIEND_V).
- Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers
  (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and mastery goals
  (FIT_G) each week while positive.
- Teacher support feeds value (TV_W), more for learners below their class (LOW_W).
- Self-concept tracks standing plus an optimism that fades with age (OPT0 - OPT_SLOPE x (age - 8.5)),
  so value drifts down (a calibration on Scherrer & Preckel 2019).
- Entering a middle school (to_middle_school): classes re-formed by level (at random when
  MS_CLASSES=random, v7b2), friendships re-formed,
  teachers less warm (WARM_DROP) and offering less autonomy, climate moved from mastery toward
  performance (CLIM_SHIFT), teachers' knowledge of misconceptions redrawn.

**v7c: conceptual change by prevalence** (reviews K1 2.5, I3 5.4 and 6.2, L1; patterns registered first):
- The correct schema competes with the intuitive fragment through a schema cue per learner, component
  and framing (start 1 in school framing, CUE_EVERY in everyday): the fragment answers when its
  priority beats share of limit x schema cue. Conceptual change raises the schema's cue rather than
  only weakening the fragment (Potvin et al. 2015).
- A teacher who knows the misconception raises the cue weekly in both framings (SC_REF, toward SC_MAX).
  Correction after a trap error raises it in the error's framing (SC_ERR, SPILL to the other) and
  weakens the fragment; both scale with confidence before the error, 0.5 + confidence
  (hypercorrection; Butterfield & Metcalfe 2001).
- A refutation lesson (experiments) raises the cue in both framings by RF_SC and weakens the fragment by
  RF_PRIM, beside the ordinary lesson gain.

**v7d: a known state with a small slip** (PREREGISTRATION.md v7d): the response to a short item mixes a
known state, kappa = sigmoid(KN_K (share of limit - AUTOMATED)), answered right but for a slip SLIP,
with the logistic response: P = kappa (1 - SLIP) + (1 - kappa) q. Intuitive fragments, discrimination
and guessing act as before, so a learner who knows a component errs mostly through them.

**v7e: choosing among options by elimination**: a wrong answer to a multiple-choice trap item that the
fragment did not produce picks the misconception's option with chance 1/3 + (2/3) x share of limit
(partial knowledge eliminates implausible options), and counts as an intuitive error.

**v7f: spaced retrieval lengthens a component's half-life**: the first practice of a component on a new
calendar day multiplies its half-life by 1 + SP_G (1 - exp(-gap / SP_T)), gap being the days since it
was last practised, up to HALF_MAX; repetitions within a day add nothing (Cepeda et al. 2008).

**v7g: peers as relationships**: belonging's peer term is relational, the number of friends plus being
asked for help that week (both standardised), in place of help received, which is remedial and marked
struggle (prompted by v5d's B2).

**v7h**: spacing grows with retrieval difficulty, replacing v7f's rule: a new day's first successful
retrieval of a component multiplies its half-life by 1 + SP_G2 (1 - R), R = 1 / (1 + gap / half-life) being
how much was still retained; a failed one multiplies it by SP_FAIL. Rapid guessing: on self-directed
practice a learner guesses without engaging with chance sigmoid(RG0 + RG_K (0.4 - judged chance)).

**v7i: two stores per component** (complementary learning systems; on when TWO_STORE): gains from practice,
lessons and experiments enter a labile store that forgets on the FSRS curve from stability LAB_S0 days;
each school day a share CONS of the retained labile gain consolidates into the durable level, which
forgets as before. A new day's first successful retrieval multiplies the labile stability by
1 + LAB_G (1 - R); a failed one by LAB_FAIL. Responses read durable + retained labile. Gains are routed by
bookkeeping at each day's start and end (route_gains), so every place that raises theta feeds the labile
store and every loss falls on the durable one.
"""
from __future__ import annotations

import copy
import os
from dataclasses import dataclass, field

import numpy as np

# ---- parameters (v0, set before any run) ----
N_LEARNERS = 1500
CLASS_SIZE = 25
N_DOMAINS, PER_DOMAIN = 6, 8
TAUGHT = (0, 1, 2, 3)
MATHS, SCIENCE, VERBAL, HISTORY, CHESS, TYPING = range(6)
K = N_DOMAINS * PER_DOMAIN
ITEMS_PER_COMP = 20
DAYS_PER_COMP = 45
SCHOOL_DAYS = 360
C_COUPLING = 0.80
M0 = 0.08
R_INTRINSIC = 0.002
G_PRACTICE = 0.04
MEM_DUR = 0.3
FSRS_C, FSRS_F = 0.5, 19 / 81
S0, G_STAB, S_EXP, R_EFF, FAIL_FRAC, STUDY_FRAC = 1.0, 3.0, 0.17, 0.8, 0.5, 0.2
KC_HALF, FLOOR_FRAC = 195.0, 0.5
SUMMER_DAYS, SUMMER_AT = 84, 180
GAMMA_L = 0.6
GAMMA_R = 0.5
ZETA = 0.4
MEM_FAST, MEM_FAST_DAYS = 1.2, 1.2
IDIO_SD = 0.35
CHUNK_LEVEL, CHUNK_COUNT = 0.70, 25
AUTOMATED = 0.75
HYPER = ((0, 1), (1, 2, 3), (3, 4), (4, 5, 6), (5, 6, 7))
COMPOSITE_ITEMS = 10
RHO_SELF, KAPPA_SELF, RHO_VALUE = 0.10, 0.15, 0.05
SUPPORT = 0.8
G_LESSON = 0.35
RATE_B, RATE_V = 0.3, 0.3
E_INNER = 3.0
KAPPA_NEAR = 0.05
STATE_SD, DAILY_SD, STATE_HALF_LIFE = 0.45, 0.45, 10
N_SETTINGS = 24
FAMILY = {MATHS: SCIENCE, SCIENCE: MATHS, VERBAL: HISTORY, HISTORY: VERBAL}
CONTEXT_SD = 0.6
N_TASK_CLASSES = 12
G_TASK = 0.10
CASCADE = 1.0
ENGAGE_SD, ENGAGE_HALF_LIFE = 0.3, 8
# v5a
DISC_H0, DISC_K, IMPASSE, TAKEOVER, PK0, PROF0, PROF_RATE = 0.05, 8.0, 1.0, 0.12, 0.10, 0.60, 0.05
RT_BASE, RT_PER_ELEM, RT_CHUNK, RT_SPEED, RT_SD, RT_HINT = 4.0, 3.0, 3.0, 40.0, 0.3, 15.0
MIS_PER_DOMAIN, MIS_PREV, TRAP_SHARE, MIS_K, MIS_GROW, MIS_CORRECT, MIS_FLOOR = 3, 0.7, 0.4, 4.0, 0.15, 0.15, 0.3
ENC_FLOOR, ENC_K, ENC_MID, G_UNANCHORED, ACT_DAYS, BETA_LAMBDA = 0.3, 8.0, 0.3, 1 / 8, 10.0, 1.0
EXT_PROBS, MC_SHARE = (0.6, 0.3, 0.1), 0.6
HELP_PROP, HINT_GEN, HINT_REMOVES, HINT_BOOST = 0.5, 0.8, 2, 1.0
NONE, HINT, ANSWER_AI, HINT_AI = 0, 1, 2, 3
# v5b
MAP, PAP, PAV, WA = range(4)
GOAL_CORR = np.array([[1, .3, 0, -.3], [.3, 1, .4, 0], [0, .4, 1, .2], [-.3, 0, .2, 1]])
GOAL_DOMAIN_SD, GOAL_FAIL, GOAL_DECAY, GOAL_CLIMATE, WA_SPREAD = 0.5, 0.08, 0.10, 0.05, 0.05
GAME_BASE, GAME_VALUE, GAME_FRUST, GAME_PRIOR, GAME_BURST = -5.5, 0.8, 2.0, 0.6, 4.5
CARELESS, CARELESS_PAP = 0.03, 0.3
SKIP_BASE, SKIP_WA, SKIP_PAV, SKIP_MAP = -3.5, 0.8, 0.6, 0.5
HARV_BASE, HARV_WA, HARV_PAP, HARV_MAP = -6.0, 1.0, 0.6, 0.8
HELP_MAP, HELP_PAV = 0.4, 0.5
# v5c
GAME_DISP_SD, HARV_DISP_SD = 1.2, 1.5
N_FRIENDS, PEER_SHARE, TEACHER_KNOWS, EXPLAIN_GAIN, MIS_PASS = 4, 0.4, 0.5, 0.3, 0.10
PARENT_HELP, REFUTE = 0.5, 0.2
SWITCH_K, CO_CONSTRUCT = 3.0, 0.15
ARG, MIS_ARG, HELP_SEL, F_MAX, SOC_SD = 4.0, 0.5, 4.0, 12, 0.7  # v5c2
# v5d: belonging, identity, agency (set before any v5d run)
APP_MEAN, APP_SD, AFF_MEAN, AFF_SD, STEREO_SHARE, RHO_APP = 1.0, 0.8, 1.5, 1.0, 0.3, 0.15
BS_TEACH, BS_PEER, BS_REC, BS_STEREO = 0.5, 0.3, 0.3, 0.5
RHO_ID, ID_REC, IDC, BEL_SKIP = 0.03, 0.5, 0.4, 0.8
RHO_TS, TS_AE, PROT_BASE, PROT_K = 0.3, 0.5, -8.0, 1.5
MEMORY, VIS_COST, VIS_PAP, BOARD_TOP = 12, 1.0, 0.3, 5
# v6a: levels of mastery, transfer span, discrimination (set before any v6a run)
FAM_G, FAM_LESSON, FAM_REC, FAM_HALF_X, FAIL_LEARN = 0.15, 0.3, 0.6, 3.0, 0.5
APPLY_SHARE, SPAN0, SPAN_G, TR_COST = 0.3, 0.3, 0.05, 4.0
SPAN_CASE, SPAN_CMP, SPAN_INV = 0.05, 0.25, 0.25
SIM_MAX, DISC_G, DISC_ERR = 0.6, 0.08, 2.0
NOTICE_K, NOTICE_0, RE_C = 8.0, 2.0, 1.0  # v6a2
# v6b: attribution and persistence (set before any v6b run)
STYLE_GEN, STYLE_DOM, AB0, EF0, EX0, SSB = 0.3, 0.8, -1.0, 0.0, -0.5, 0.5
MS_W, STAB_W, TASK_W, CLIM_W = 0.6, 2.0, 2.0, 0.5
AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL, HELP_DECAY = 0.02, 0.05, 0.3, 0.15, 0.01, 0.7
Q0, Q_RUN, Q_AB, Q_PI, Q_MAP, Q_CLIM = -4.0, 0.5, 1.0, 0.5, 0.5, 0.5
# v6c: knowledge in pieces (set before any v6c run)
N_PRIM, PRIM_OF_Q, SPILL, CUE_EVERY, EVERY_SHARE = 2, {1: 0, 3: 1, 5: 0}, 0.3, 0.7, 0.5
# v7a: rival fixes for over-predictable learners, chosen by the RIVAL environment variable (A, B, C)
RIVAL = os.environ.get("RIVAL", "")
TEST_SD, TEST_DIST, DRIFT_SD, DRIFT_HALF = float(os.environ.get("TEST_SD", 0.8)), 0.3, 0.4, 120
# v7b: adolescence (off unless w.adol; set before any v7b run)
ONSET_MEAN, ONSET_SD, P_WIDTH, RESIST_SLOPE = 12.0, 1.0, 0.5, 0.15
AUT_NEED0, AUT_P, AUT_ELEM, AUT_MS, FIT_V, FIT_G = 0.0, 1.0, 0.5, -0.5, 0.004, 0.01
TV_W, LOW_W, FRIEND_V, OPT0, OPT_SLOPE = 0.004, 1.0, 0.02, 0.2, 0.04
WARM_DROP, CLIM_SHIFT, CARRY = 0.6, 0.5, 0.4
# v7c: conceptual change by prevalence (set before any v7c run)
SC_MAX, SC_REF, SC_ERR, RF_SC, RF_PRIM = 1.6, 0.04, 0.10, 0.3, 0.4
SLIP, KN_K = 0.05, 12.0  # v7d
SP_G, SP_T, HALF_MAX = 0.15, 10.0, 2000.0  # v7f
RELATIONAL = os.environ.get("RELATIONAL", "1") == "1"  # v7g
SP_G2, SP_FAIL, RG0, RG_K = 2.0, 0.85, -3.0, 4.0  # v7h
TWO_STORE = os.environ.get("TWO_STORE", "1") == "1"  # v7i
LAB_S0, CONS, LAB_G, LAB_FAIL = 2.0, 0.15, 3.0, 0.8
GOAL_SCALE = 0.3  # v5b2: one scale on every motivation-to-behaviour link, calibrated on G1 (see README)


def comp(d: int, q: int) -> int:
    return d * PER_DOMAIN + q


def calendar(day: int) -> int:
    return day + 2 * (day // 5) + (SUMMER_DAYS if day >= SUMMER_AT else 0)


def retrievability(S, t):
    return np.where(S > 0, (1 + FSRS_F * np.maximum(t, 0) / np.maximum(S, 1e-6)) ** -FSRS_C, 0.0)


@dataclass
class World:
    rng: np.random.Generator
    b: np.ndarray
    pi: np.ndarray
    h: np.ndarray
    x: np.ndarray
    cls: np.ndarray
    incentive: np.ndarray
    k_tilde: np.ndarray
    theta: np.ndarray
    beta: np.ndarray
    value: np.ndarray
    M: np.ndarray
    omega: np.ndarray
    delta_item: np.ndarray
    idio: np.ndarray
    last_seen: np.ndarray
    stab: np.ndarray
    rev_day: np.ndarray
    hyper: list
    chunked: np.ndarray
    together: np.ndarray
    chunk_day: np.ndarray
    yesterday_acc: np.ndarray
    state: np.ndarray
    week_correct: np.ndarray
    week_n: np.ndarray
    day: int = 0
    log: dict = field(default_factory=dict)
    psi: np.ndarray = None
    engage: np.ndarray = None
    last_prac: np.ndarray = None
    peak: np.ndarray = None
    theta0: np.ndarray = None
    decay_cal: int = 0
    # v5a
    disc: np.ndarray = None
    disc_n: np.ndarray = None
    pK: np.ndarray = None
    prof: np.ndarray = None
    last_fail: np.ndarray = None
    mis: np.ndarray = None
    mis_peak: np.ndarray = None
    prim: np.ndarray = None
    prim_peak: np.ndarray = None
    prim_of: np.ndarray = None
    item_ctx: np.ndarray = None
    readout_u: np.ndarray = None
    sc: np.ndarray = None
    practice_items: np.ndarray = None
    practice_n: np.ndarray = None
    half: np.ndarray = None
    prac_n: np.ndarray = None
    item_ext: np.ndarray = None
    item_mc: np.ndarray = None
    item_trap: np.ndarray = None
    mis_comps: tuple = ()
    # v5b
    goal_trait: np.ndarray = None
    goal_state: np.ndarray = None
    climate: np.ndarray = None
    gaming: np.ndarray = None
    assigned: np.ndarray = None
    skipped: np.ndarray = None
    # v5c
    game_disp: np.ndarray = None
    harv_disp: np.ndarray = None
    friends: np.ndarray = None
    teacher_knows: np.ndarray = None
    parent: np.ndarray = None
    par_sup: np.ndarray = None
    par_int: np.ndarray = None
    help_edges: list = None
    afford: np.ndarray = None
    app_trait: np.ndarray = None
    app_state: np.ndarray = None
    stereo: np.ndarray = None
    ident: np.ndarray = None
    warmth: np.ndarray = None
    tsup: np.ndarray = None
    ae: np.ndarray = None
    help_recv: np.ndarray = None
    help_recv_year: np.ndarray = None
    help_given: np.ndarray = None
    help_given_year: np.ndarray = None
    rapid_n: np.ndarray = None
    dur: np.ndarray = None
    lab: np.ndarray = None
    lab_S: np.ndarray = None
    lab_t: np.ndarray = None
    theta_last: np.ndarray = None
    day_tried: np.ndarray = None
    day_succ: np.ndarray = None
    hide: np.ndarray = None
    board: bool = False
    opt_correct: np.ndarray = None
    weekly_ae: list = None
    drift: np.ndarray = None
    adol: bool = False
    cycle: int = 0
    onset: np.ndarray = None
    aut_offer: np.ndarray = None
    theta_start: np.ndarray = None
    fam: np.ndarray = None
    fam_peak: np.ndarray = None
    span: np.ndarray = None
    discrim: np.ndarray = None
    sim: np.ndarray = None
    item_dist: np.ndarray = None
    item_level: np.ndarray = None
    lure: np.ndarray = None
    mindset: np.ndarray = None
    style: np.ndarray = None
    errclim: np.ndarray = None
    err_run: np.ndarray = None
    helpless: np.ndarray = None
    last_attr: np.ndarray = None
    attr_counts: np.ndarray = None
    quit_days: np.ndarray = None
    prac_days: np.ndarray = None

    def limit(self):
        return self.k_tilde + self.theta @ self.M.T

    def capacity(self):
        return 3.0 + 0.8 * self.b + 0.25 * (self.day + 360 * self.cycle) / 180


def build(seed: int = 0) -> World:
    rng = np.random.default_rng(seed)
    n = N_LEARNERS
    b, pi, h = rng.normal(size=n), rng.normal(size=n), rng.normal(size=n)
    x = rng.normal(size=(n, N_SETTINGS))
    order = np.argsort(h + rng.normal(scale=1.0, size=n))
    cls = np.empty(n, int)
    cls[order] = np.arange(n) // CLASS_SIZE
    incentive = rng.normal(scale=0.3, size=cls.max() + 1)

    omega = np.zeros((K, N_DOMAINS))
    for d in range(N_DOMAINS):
        omega[comp(d, 0):comp(d, 0) + PER_DOMAIN, d] = 1.0
    for q in (0, 1, 2):
        omega[comp(SCIENCE, q), MATHS] = 0.5
        omega[comp(HISTORY, q), VERBAL] = 0.6
    for q in (6, 7):
        omega[comp(SCIENCE, q), HISTORY] = 0.3
        omega[comp(HISTORY, q), SCIENCE] = 0.3
    raw = omega @ omega.T + M0
    np.fill_diagonal(raw, 0.0)
    M = raw * C_COUPLING / max(abs(np.linalg.eigvals(raw)))

    k_tilde = np.exp(0.25 * b[:, None] + 0.15 * h[:, None] + 0.2 * rng.normal(size=(n, K)))
    theta = 0.12 * k_tilde * np.exp(0.2 * h[:, None])
    beta = 0.3 * rng.normal(size=(n, 1)) + 0.5 * rng.normal(size=(n, N_DOMAINS))
    value = beta.copy()

    comp_offset = rng.normal(scale=0.3, size=K)
    n_short = K * ITEMS_PER_COMP
    hyper = [(d, tuple(comp(d, q) for q in e)) for d in TAUGHT for e in HYPER]
    n_items = n_short + len(hyper) * COMPOSITE_ITEMS
    delta_item = np.concatenate([np.repeat(comp_offset, ITEMS_PER_COMP) + rng.normal(scale=0.6, size=n_short),
                                 rng.normal(scale=0.5, size=len(hyper) * COMPOSITE_ITEMS)])
    idio = rng.normal(scale=IDIO_SD, size=(n, n_items)).astype(np.float32)
    psi = rng.normal(size=(n, N_TASK_CLASSES))  # in units of the realised spread of task level; see rich_score
    w = World(rng=rng, b=b, pi=pi, h=h, x=x, cls=cls, incentive=incentive, k_tilde=k_tilde,
                 theta=theta, beta=beta, value=value, M=M, omega=omega, delta_item=delta_item, idio=idio,
                 last_seen=np.full((n, n_items), -999, np.int32), stab=np.zeros((n, n_items), np.float32),
                 rev_day=np.zeros((n, n_items), np.int32), hyper=hyper,
                 chunked=np.zeros((n, len(hyper)), bool), together=np.zeros((n, len(hyper)), np.int32),
                 chunk_day=np.full((n, len(hyper)), -1, np.int32), yesterday_acc=np.full((n, N_DOMAINS), 0.7),
                 state=rng.normal(scale=STATE_SD, size=n), engage=rng.normal(scale=ENGAGE_SD, size=n),
                 week_correct=np.zeros((n, N_DOMAINS)), week_n=np.zeros((n, N_DOMAINS)),
                 log={k: [] for k in ("learner", "day", "item", "comp", "hyper", "domain", "correct", "assist",
                                      "rt", "help", "route", "miserr", "behav")})
    w.psi = psi
    w.last_prac = np.full((n, K), -1, np.int32)
    w.peak = theta.copy()
    w.theta0 = theta.copy()
    ne = len(hyper)
    w.disc = np.zeros((n, ne), bool)
    w.disc_n = np.full((n, ne), -1, np.int32)
    w.pK = np.zeros((n, ne))
    w.prof = np.zeros((n, ne))
    w.last_fail = np.zeros((n, ne), bool)
    w.mis_comps = tuple(comp(d, q) for d in TAUGHT for q in (1, 3, 5)[:MIS_PER_DOMAIN])
    w.prim_of = np.full(K, -1)
    for j_d, d in enumerate(TAUGHT):
        for q, j in PRIM_OF_Q.items():
            w.prim_of[comp(d, q)] = j_d * N_PRIM + j
    has = rng.random((n, len(TAUGHT) * N_PRIM)) < MIS_PREV
    level0 = np.where(has, 0.9 * rng.beta(2, 2, size=has.shape), 0.0)
    w.prim = np.stack([level0, level0], axis=2)  # school, everyday framing
    w.prim_peak = w.prim.copy()
    w.half = np.full((n, K), KC_HALF)
    w.prac_n = np.zeros((n, K), np.int32)
    w.item_ext = rng.choice(3, size=n_items, p=EXT_PROBS)
    w.item_mc = rng.random(n_items) < MC_SHARE
    item_comp = np.r_[np.arange(n_short) // ITEMS_PER_COMP, np.full(n_items - n_short, -1)]
    w.item_trap = np.isin(item_comp, w.mis_comps) & (rng.random(n_items) < TRAP_SHARE)
    w.item_ctx = (w.item_trap & (rng.random(n_items) < EVERY_SHARE)).astype(int)
    w.readout_u = rng.random((n, len(TAUGHT) * N_PRIM, 2))
    w.sc = np.ones((n, K, 2))
    w.sc[:, :, 1] = CUE_EVERY
    w.practice_items = np.zeros((K, ITEMS_PER_COMP), int)
    w.practice_n = np.zeros(K, int)
    for k in range(K):
        ok = [it for it in range(k * ITEMS_PER_COMP, (k + 1) * ITEMS_PER_COMP) if w.item_ctx[it] == 0]
        w.practice_items[k, :len(ok)] = ok
        w.practice_n[k] = len(ok)
    general = rng.normal(size=(n, 4)) @ np.linalg.cholesky(GOAL_CORR).T
    w.goal_trait = general[:, None, :] + GOAL_DOMAIN_SD * rng.normal(size=(n, N_DOMAINS, 4))
    w.goal_state = np.zeros((n, N_DOMAINS, 4))
    w.climate = rng.normal(scale=0.5, size=(cls.max() + 1, 2))  # mastery, performance climate
    w.gaming = np.zeros((n, N_DOMAINS), np.int32)
    w.assigned = np.zeros((n, N_DOMAINS))
    w.skipped = np.zeros((n, N_DOMAINS))
    w.game_disp = rng.normal(scale=GAME_DISP_SD, size=n)
    w.harv_disp = rng.normal(scale=HARV_DISP_SD, size=n)
    lvl = k_tilde.mean(1)
    sociable = rng.normal(scale=SOC_SD, size=n)
    tie = np.zeros((n, n), bool)
    for c in np.unique(cls):
        members = np.flatnonzero(cls == c)
        for i_ in members:
            others = members[members != i_]
            wgt = np.exp(-np.abs(lvl[others] - lvl[i_]) / lvl.std())
            m = min(len(others), rng.poisson(N_FRIENDS / 2 * np.exp(sociable[i_] - SOC_SD ** 2 / 2)))
            tie[i_, rng.choice(others, m, replace=False, p=wgt / wgt.sum())] = True
    tie |= tie.T
    w.friends = np.full((n, F_MAX), -1)
    for i_ in range(n):
        f = np.flatnonzero(tie[i_])[:F_MAX]
        w.friends[i_, :len(f)] = f
    w.teacher_knows = rng.random((cls.max() + 1, K)) < TEACHER_KNOWS
    helps = rng.random(n) < 1 / (1 + np.exp(-0.5 * h))
    intrusive = rng.random(n) < 1 / (1 + np.exp(0.8 * (lvl - lvl.mean()) / lvl.std()))
    w.parent = np.where(helps, np.where(intrusive, 2, 1), 0)
    w.par_sup = np.zeros(n)
    w.par_int = np.zeros(n)
    w.help_edges = []
    n_cls = cls.max() + 1
    w.afford = 1 / (1 + np.exp(-rng.normal(AFF_MEAN, AFF_SD, size=n_cls)))
    w.app_trait = rng.normal(APP_MEAN, APP_SD, size=(n, N_DOMAINS))
    w.app_state = np.zeros((n, N_DOMAINS))
    w.stereo = np.zeros((n, N_DOMAINS), bool)
    w.stereo[:, [MATHS, SCIENCE]] = (rng.random(n) < STEREO_SHARE)[:, None]
    w.warmth = rng.normal(scale=0.5, size=n_cls)
    w.tsup = w.warmth[cls].copy()
    w.ae = np.zeros(n)
    w.help_recv = np.zeros((n, N_DOMAINS))
    w.help_recv_year = np.zeros((n, N_DOMAINS))
    w.help_given = np.zeros((n, N_DOMAINS))
    w.help_given_year = np.zeros((n, N_DOMAINS))
    w.rapid_n = np.zeros(n)
    init_stores(w)
    w.hide = rng.beta(2, 2, size=n_cls)
    w.opt_correct = np.zeros(n)
    w.weekly_ae = []
    w.drift = np.random.default_rng(seed + 7001).normal(scale=DRIFT_SD, size=n) if "C" in RIVAL else np.zeros(n)
    w.ident = bel_logit(w)
    w.fam = np.clip(theta / w.limit(), 0, 1)
    w.fam_peak = w.fam.copy()
    w.span = np.full((n, K), SPAN0)
    w.discrim = np.zeros((n, K))  # pair (k, k + 1) within a domain, stored at k
    w.sim = rng.uniform(0, SIM_MAX, size=K)
    w.sim[PER_DOMAIN - 1::PER_DOMAIN] = 0.0
    applied = ~w.item_mc & (item_comp >= 0) & (rng.random(n_items) < APPLY_SHARE)
    w.item_dist = np.where(applied, rng.uniform(0.1, 0.5, size=n_items), 0.0)
    w.item_level = np.where(item_comp < 0, -1, np.where(w.item_mc, 0, np.where(applied, 2, 1)))
    w.lure = rng.random(n_items)
    w.mindset = rng.normal(size=n)
    w.style = STYLE_GEN * rng.normal(size=(n, 1)) + STYLE_DOM * rng.normal(size=(n, N_DOMAINS))
    w.errclim = rng.normal(size=n_cls)
    w.err_run = np.zeros((n, N_DOMAINS))
    w.helpless = np.zeros((n, N_DOMAINS))
    w.last_attr = np.zeros(n, np.int8)
    w.attr_counts = np.zeros((n, N_DOMAINS, 2, 3))
    w.quit_days = np.zeros((n, N_DOMAINS))
    w.prac_days = np.zeros((n, N_DOMAINS))
    return w


def judged(w: World, idx, d, p):
    """A learner's own estimate of success: calibration improves with level in the domain."""
    m = 0.3 + 0.7 / (1 + np.exp(-2 * prior_z(w, idx, d)))
    lp = np.log(np.clip(p, 1e-4, 1 - 1e-4) / (1 - np.clip(p, 1e-4, 1 - 1e-4)))
    return 1 / (1 + np.exp(-(m * lp + 0.5 * (1 - m))))


def mis_get(w: World, i, k, ctx):
    """Cueing priority of the fragment behind component k, for learners i, in framing ctx (v6c)."""
    j = w.prim_of[k]
    return np.where(j >= 0, w.prim[i, np.maximum(j, 0), ctx], 0.0)


def mis_set(w: World, i, k, ctx, new, spill=SPILL):
    """Move that priority to new in framing ctx; the other framing moves by spill of the change."""
    i, k = np.atleast_1d(i), np.broadcast_to(k, np.shape(np.atleast_1d(i)))
    ctx = np.broadcast_to(ctx, i.shape)
    new = np.broadcast_to(new, i.shape)
    j = w.prim_of[k]
    ok = j >= 0
    i, j, ctx, new = i[ok], j[ok], ctx[ok], new[ok]
    delta = new - w.prim[i, j, ctx]
    np.add.at(w.prim, (i, j, ctx), delta)
    np.add.at(w.prim, (i, j, 1 - ctx), spill * delta)
    np.clip(w.prim, 0.0, 1.0, out=w.prim)
    w.prim_peak = np.maximum(w.prim_peak, w.prim)


def init_stores(w: World):
    w.dur = w.theta.copy()
    w.lab = np.zeros_like(w.theta)
    w.lab_S = np.full_like(w.theta, LAB_S0)
    w.lab_t = np.zeros(w.theta.shape, np.int32)
    w.theta_last = w.theta.copy()
    w.day_tried = np.zeros(w.theta.shape, bool)
    w.day_succ = np.zeros(w.theta.shape, bool)


def lab_retained(w: World, cal):
    return w.lab * retrievability(w.lab_S, cal - w.lab_t)


def route_gains(w: World, cal):
    """Book changes to theta since the last check: rises enter the labile store (refreshed now), falls
    come off the durable level (v7i)."""
    delta = w.theta - w.theta_last
    up = delta > 0
    kept = lab_retained(w, cal)
    w.lab = np.where(up, kept + delta, w.lab)
    w.lab_t = np.where(up, cal, w.lab_t)
    w.dur = np.where(up, w.dur, np.maximum(0, w.dur + delta))


def day_start(w: World, cal):
    route_gains(w, cal)
    w.theta = w.dur.copy()
    decay_to(w, cal)  # forgetting acts on the durable level
    w.dur = w.theta.copy()
    w.theta = w.dur + lab_retained(w, cal)
    w.theta_last = w.theta.copy()
    w.day_tried[:] = False
    w.day_succ[:] = False


def day_end(w: World, cal):
    first = w.day_tried & (w.lab_t < cal)  # the store's first retrieval on a new day
    R = retrievability(w.lab_S, cal - w.lab_t)
    w.lab_S = np.where(first, w.lab_S * np.where(w.day_succ, 1 + LAB_G * (1 - R), LAB_FAIL), w.lab_S)
    route_gains(w, cal)
    kept = lab_retained(w, cal)
    moved = CONS * kept
    w.dur += moved
    w.lab = np.where(w.lab > 0, (kept - moved) / np.maximum(retrievability(w.lab_S, cal - w.lab_t), 1e-6), 0.0)
    w.theta = w.dur + lab_retained(w, cal)
    w.theta_last = w.theta.copy()


def space(w: World, i, k, cal, y):
    """Spacing: a new day's first retrieval of a component changes its half-life, more after a harder
    successful retrieval (v7h; v7f's rule replaced)."""
    last = w.last_prac[i, k]
    gap = cal - last
    new = (last >= 0) & (gap >= 1)
    if new.any():
        ii, kk, ok = i[new], k[new], y[new]
        R = 1 / (1 + gap[new] / w.half[ii, kk])
        w.half[ii, kk] = np.minimum(HALF_MAX, w.half[ii, kk] * np.where(ok, 1 + SP_G2 * (1 - R), SP_FAIL))


def known(frac):
    """Chance the learner is in the known state for a component (v7d)."""
    return 1 / (1 + np.exp(-KN_K * (frac - AUTOMATED)))


def respond(q, kn):
    return kn * (1 - SLIP) + (1 - kn) * q


def correct_error(w: World, i, k, item, conf, L):
    """After a trap error with feedback: the fragment weakens and the schema's cue rises in the error's
    framing, both more after a confident error (v7c)."""
    c = w.item_ctx[item]
    hyper = 0.5 + conf
    frac = w.theta[i, k] / L[i, k]
    pk = w.prim_peak[i, np.maximum(w.prim_of[k], 0), c]
    mis_set(w, i, k, c, np.maximum(MIS_FLOOR * pk, mis_get(w, i, k, c) * (1 - np.minimum(1, MIS_CORRECT * frac * hyper))))
    gain = SC_ERR * hyper * (SC_MAX - w.sc[i, k, c])
    np.add.at(w.sc, (i, k, c), gain)
    np.add.at(w.sc, (i, k, 1 - c), SPILL * gain)
    np.minimum(w.sc, SC_MAX, out=w.sc)


def refutation_lesson(w: World, idx, k: int):
    """A lesson that states the intuition and refutes it (v7c experiments)."""
    case_lesson(w, idx, k, "tell")
    w.sc[idx, k] += RF_SC * (SC_MAX - w.sc[idx, k])
    for c in (0, 1):
        mis_set(w, idx, k, c, mis_get(w, idx, k, c) * (1 - RF_PRIM), spill=0.0)


def schema_cue(w: World, item):
    return np.where(w.item_ctx[item] == 1, CUE_EVERY, 1.0)


def goals(w: World, idx, d):
    return w.goal_trait[idx, d] + w.goal_state[idx, d]


def belonging(w: World):
    """Belonging per learner and domain, in (0, 1): affordance times appraisal."""
    return w.afford[w.cls][:, None] / (1 + np.exp(-(w.app_trait + w.app_state)))


def bel_logit(w: World):
    b = np.clip(belonging(w), 1e-3, 1 - 1e-3)
    return np.log(b / (1 - b))


def prior_z(w: World, idx, d):
    lvl = w.theta[:, comp(d, 0):comp(d, 0) + PER_DOMAIN].mean(1)
    return ((lvl - lvl.mean()) / lvl.std())[idx]


def decay_to(w: World, cal: int):
    """Forgetting of each component's learned gain while unused, from the last call up to calendar day cal."""
    if cal <= w.decay_cal:
        return
    used = w.last_prac >= 0
    t_prev = np.maximum(0, w.decay_cal - w.last_prac)
    t_now = np.maximum(0, cal - w.last_prac)
    factor = (1 + t_prev / w.half) / (1 + t_now / w.half)
    floor = np.maximum(w.theta0, FLOOR_FRAC * w.peak)
    above = used & (w.theta > floor)
    w.theta = np.where(above, floor + (w.theta - floor) * factor, w.theta)
    hf = FAM_HALF_X * w.half
    factor_f = (1 + t_prev / hf) / (1 + t_now / hf)
    floor_f = FLOOR_FRAC * w.fam_peak
    w.fam = np.where(used & (w.fam > floor_f), floor_f + (w.fam - floor_f) * factor_f, w.fam)
    w.decay_cal = cal


def rate(w: World, idx=None):
    r = np.exp(RATE_B * w.b + RATE_V * w.value[:, list(TAUGHT)].mean(1) + w.engage + w.drift)
    return r if idx is None else r[idx]


def lessons(w: World):
    if w.day % DAYS_PER_COMP or w.day // DAYS_PER_COMP >= PER_DOMAIN:
        return
    q = w.day // DAYS_PER_COMP
    L = w.limit()
    ks = [comp(d, q) for d in TAUGHT]
    prep = L[:, ks] / L[:, ks].mean(0)
    A = anchor_strength(w, ks, L)
    encoded = w.rng.random(A.shape) < ENC_FLOOR + (1 - ENC_FLOOR) / (1 + np.exp(-ENC_K * (A - ENC_MID)))
    gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks])
    gain = np.where(encoded, gain, G_UNANCHORED * gain)
    every = np.arange(N_LEARNERS)
    mu = np.column_stack([mis_get(w, every, k, 0) for k in ks])
    hybrid = (mu > A) & (w.rng.random(A.shape) < 1 / (1 + np.exp(-6 * (mu - A))))
    for c, k in enumerate(ks):
        h = every[hybrid[:, c]]
        mis_set(w, h, k, 0, mu[hybrid[:, c], c] + MIS_GROW * (1 - mu[hybrid[:, c], c]))
    w.theta[:, ks] += np.where(hybrid, 0.5 * gain, gain)
    w.half[:, ks] = KC_HALF * np.exp(BETA_LAMBDA * (A - ENC_MID))
    w.last_prac[:, ks] = calendar(w.day)
    w.fam[:, ks] += FAM_LESSON * (1 - w.fam[:, ks])
    w.fam_peak[:, ks] = np.maximum(w.fam_peak[:, ks], w.fam[:, ks])
    w.span[:, ks] += SPAN_CASE * (1 - w.span[:, ks])


def anchor_strength(w: World, ks, L, organiser=False):
    """Coupled knowledge, weighted by how recently each anchor was used (or fully, with an organiser),
    as a share of what the coupled components could hold."""
    cal = calendar(w.day)
    act = np.where(w.last_prac >= 0, np.exp(-(cal - w.last_prac) / ACT_DAYS), 0.0)
    if organiser:
        act = np.ones_like(act)
    Mk = w.M[ks]  # (len ks, K)
    return (w.theta * act) @ Mk.T / np.maximum(L @ Mk.T, 1e-9)


def ability(theta):
    return 1.6 * np.log(np.maximum(theta, 1e-3) / 0.6)


def short_item(w: World, k: np.ndarray) -> np.ndarray:
    """A practice item on each component in k: school-framed items only (v6c2)."""
    return w.practice_items[k, (w.rng.random(len(k)) * w.practice_n[k]).astype(int)]


def fires(w: World, i, k, item, frac):
    """Whether the intuitive fragment answers trap item(s) instead of the schema: a stable readout
    threshold per learner, fragment and framing (v6c2)."""
    ctx = w.item_ctx[item]
    pr = 1 / (1 + np.exp(-MIS_K * (mis_get(w, i, k, ctx) - frac * w.sc[i, k, ctx])))
    j = np.maximum(w.prim_of[k], 0)
    return (w.prim_of[k] >= 0) & (pr > w.readout_u[i, j, ctx])


def composite_item(w: World, e: np.ndarray) -> np.ndarray:
    return K * ITEMS_PER_COMP + e * COMPOSITE_ITEMS + w.rng.integers(0, COMPOSITE_ITEMS, size=len(e))


def effort(w: World, idx: np.ndarray, d: int) -> np.ndarray:
    g = goals(w, idx, d)
    return (0.5 * w.value[idx, d] + 0.4 * w.pi[idx] + w.incentive[w.cls[idx]] + w.state[idx] + w.engage[idx]
            + GOAL_SCALE * (0.2 * g[:, MAP] + 0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV])
            + IDC * w.ident[idx, d] * (1 - w.yesterday_acc[idx, d]) - w.helpless[idx, d]
            + w.rng.normal(scale=DAILY_SD, size=len(idx)))


def elements(w: World, idx, k_short, e_comp, L):
    """Levels and overload for each attempt at the learner's own grain. k_short: component (or -1);
    e_comp: hyperedge index (or -1)."""
    n = len(idx)
    level = np.empty(n)
    n_un = np.zeros(n)
    n_auto = np.zeros(n)
    s = k_short >= 0
    if s.any():
        lv = w.theta[idx[s], k_short[s]]
        level[s] = lv
        frac = lv / L[idx[s], k_short[s]]
        auto = frac > AUTOMATED
        n_auto[s], n_un[s] = auto, np.where(auto, 0, 1 + E_INNER * np.maximum(0, 1 - frac))
    route = np.zeros(n, bool)
    for e in np.unique(e_comp[~s]):
        m = (~s) & (e_comp == e)
        comps = list(w.hyper[e][1])
        th = w.theta[np.ix_(idx[m], comps)]
        ch = w.disc[idx[m], e] & (w.rng.random(m.sum()) < w.pK[idx[m], e])
        route[m] = ch
        level[m] = np.where(ch, th.mean(1) * w.prof[idx[m], e], 0.5 * th.min(1) + 0.5 * th.mean(1))
        frac = th / L[np.ix_(idx[m], comps)]
        auto = frac > AUTOMATED
        inner = np.where(auto, 0, 1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)
        n_auto[m] = np.where(ch, 1, auto.sum(1))
        n_un[m] = np.where(ch, 0, inner)
    return level, n_un, n_auto, route


def readiness(w: World, idx, e, L):
    comps = list(w.hyper[e][1])
    frac = (w.theta[np.ix_(idx, comps)] / L[np.ix_(idx, comps)]).min(1)
    return frac / CHUNK_LEVEL * np.minimum(1.0, w.together[idx, e] / CHUNK_COUNT)


def update_stability(w: World, idx, item, success, p, cal, study=False):
    """Durable item memory: grows with effortful success, halves on failure; restudy grows it a little."""
    S = w.stab[idx, item].astype(float)
    grow = 1 + G_STAB * np.maximum(S, 1e-6) ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1)
    if study:
        new = np.where(S > 0, S * (1 + STUDY_FRAC * (grow - 1)), STUDY_FRAC * S0)
    else:
        new = np.where(success, np.where(S > 0, S * grow, S0), S * FAIL_FRAC)
    w.stab[idx, item] = new
    w.rev_day[idx, item] = cal


def attempt(w: World, idx, d, k_short, e_comp, assist=None, learn=True, log=True, tau=None, support=None,
            help_ok=True, cued=None, fmt=None, sel_hi=None):
    """One attempt per learner in idx. support: per-learner code (NONE, HINT, ANSWER_AI, HINT_AI) imposed
    by a treatment; otherwise a learner may ask for a hint (help_ok). cued: whether the item's component is
    announced (default: the component being taught now); fmt forces 'mc' or 'cr'; sel_hi is the highest
    position in the domain a learner may confuse it with (default: taught so far). Returns correctness."""
    n = len(idx)
    if assist is None:
        assist = np.zeros(n, bool)
    L = w.limit()
    is_short = k_short >= 0
    item = np.where(is_short, short_item(w, np.maximum(k_short, 0)), composite_item(w, np.maximum(e_comp, 0)))
    level, n_un, n_auto, route = elements(w, idx, k_short, e_comp, L)
    n_un = n_un + np.where(route, 0, w.item_ext[item])
    k_c = np.where(is_short, np.maximum(k_short, 0), 0)
    mc = w.item_mc[item] if fmt is None else np.full(n, fmt == "mc") & is_short
    notice = np.where(is_short, 1 / (1 + np.exp(-(NOTICE_K * (w.span[idx, k_c] - w.item_dist[item]) + NOTICE_0))), 1.0)
    fam_f = FAM_REC * w.fam[idx, k_c] * (1 - w.lure[item])
    kn = np.where(is_short, known(w.theta[idx, k_c] / L[idx, k_c]), 0.0)
    cal = calendar(w.day)
    lag = cal - w.last_seen[idx, item]
    R = retrievability(w.stab[idx, item], cal - w.rev_day[idx, item])
    mem = MEM_FAST * np.exp(-lag / MEM_FAST_DAYS) + MEM_DUR * R
    if tau is None:
        tau = effort(w, idx, d)
    cap = w.capacity()[idx]

    def p_of(un, boost=0.0):
        over = np.maximum(0.0, np.where(assist, np.maximum(0, un - 2), un) + 0.3 * n_auto - cap)
        eta = (ability(level) - w.delta_item[item] + mem + w.idio[idx, item] + ZETA * tau - GAMMA_R * over
               + 0.5 * assist + boost)
        q = notice * respond(1 / (1 + np.exp(-eta)), kn)
        return np.where(mc, 0.25 + 0.75 * (q + (1 - q) * fam_f), q), over, q

    p0, _, _ = p_of(n_un)
    support = np.full(n, -1) if support is None else np.asarray(support).copy()
    self_help = support == -1
    support[self_help] = NONE
    peer_boost = np.zeros(n)
    if help_ok and self_help.any():
        g0 = goals(w, idx, d)
        ph = judged(w, idx, d, p0)
        prop = HELP_PROP * np.exp(GOAL_SCALE * (HELP_MAP * g0[:, MAP] - HELP_PAV * g0[:, PAV]))
        ask = self_help & (w.rng.random(n) < np.minimum(1, prop / (1 + np.exp(-3 * (0.5 - ph))))) & (ph < 0.6)
        to_peer = ask & is_short & (w.rng.random(n) < PEER_SHARE)
        support[ask & ~to_peer] = HINT
        if to_peer.any():
            alone = w.friends[idx, 0] < 0
            support[to_peer & alone] = HINT  # no friends: ask the teacher
            to_peer &= ~alone
        if to_peer.any():
            ai, ak = idx[to_peer], k_short[to_peer]
            fr = w.friends[ai]
            has = fr >= 0
            fr0 = np.maximum(fr, 0)
            wgt = np.where(has, np.exp(HELP_SEL * w.theta[fr0, ak[:, None]] / L[fr0, ak[:, None]]), 0.0)
            cum = np.cumsum(wgt, 1)
            pick = (cum < w.rng.random(len(ai))[:, None] * cum[:, -1:]).sum(1)
            best = fr0[np.arange(len(ai)), pick]
            frac_h = w.theta[best, ak] / L[best, ak]
            on_trap = w.item_trap[item[to_peer]]
            ctx_p = w.item_ctx[item[to_peer]]
            passes = on_trap & fires(w, best, ak, item[to_peer], frac_h)
            explains = ~passes & (frac_h > AUTOMATED) & (goals(w, best, d)[:, MAP] > 0)
            answers = ~passes & ~explains
            cur = mis_get(w, ai[passes], ak[passes], ctx_p[passes])
            mis_set(w, ai[passes], ak[passes], ctx_p[passes], cur + MIS_PASS * (1 - cur))
            sub = np.flatnonzero(to_peer)
            support[sub[explains]] = HINT_AI   # knowledge supplied; the asker does the work
            support[sub[answers]] = ANSWER_AI  # the friend gives the answer
            np.add.at(w.help_recv, (ai[explains | answers], d), 1)
            np.add.at(w.help_given, (best[explains | answers], d), 1)
            if learn:
                eb, ek = best[explains], ak[explains]
                w.theta[eb, ek] += EXPLAIN_GAIN * G_PRACTICE * np.maximum(0, 1 - w.theta[eb, ek] / L[eb, ek])
                if w.day >= SUMMER_AT:
                    w.help_edges.append(np.column_stack([best, ai]))
    hinted = (support == HINT) | (support == HINT_AI)
    p, overload, q_rec = p_of(np.where(hinted, np.maximum(0, n_un - HINT_REMOVES), n_un), HINT_BOOST * hinted)
    guess = (tau < -1.8) & (support != ANSWER_AI)
    if help_ok and d in TAUGHT:
        rapid = self_help & (w.rng.random(n) < 1 / (1 + np.exp(-(RG0 + RG_K * (0.4 - judged(w, idx, d, p0))))))
        guess = guess | rapid
        if w.day >= SUMMER_AT:
            np.add.at(w.rapid_n, idx[rapid], 1)
    p = np.where(guess, 0.25, p)
    p = np.where(support == ANSWER_AI, 0.95, p)
    # choosing which component the item calls for (v6a)
    q_now = min(PER_DOMAIN - 1, w.day // DAYS_PER_COMP)
    if cued is None:
        cued = ~is_short | (k_short % PER_DOMAIN == q_now)
    hi = q_now if sel_hi is None else sel_hi
    pos = k_c % PER_DOMAIN
    choose_it = is_short & ~np.asarray(cued) & (support != ANSWER_AI) & ~guess
    has_l, has_r = choose_it & (pos > 0), choose_it & (pos < hi)
    kl = np.maximum(k_c - 1, 0)
    p_l = np.where(has_l, w.sim[kl] / (1 + np.exp(w.discrim[idx, kl])), 0.0)
    p_r = np.where(has_r, w.sim[k_c] / (1 + np.exp(w.discrim[idx, k_c])), 0.0)
    confused = w.rng.random(n) < 1 - (1 - p_l) * (1 - p_r)
    p = np.where(confused, np.where(mc, 0.25, 0.0), p)
    if learn:
        inc = DISC_G * (1 + DISC_ERR * confused)
        np.add.at(w.discrim, (idx[has_l], kl[has_l]), inc[has_l])
        np.add.at(w.discrim, (idx[has_r], k_c[has_r]), inc[has_r])
    # a misconception answers a trap instead of the correct schema
    miserr = np.zeros(n, bool)
    trap = is_short & w.item_trap[item] & (support != ANSWER_AI) & ~guess
    if trap.any():
        i, k = idx[trap], k_short[trap]
        frac = w.theta[i, k] / L[i, k]
        miserr[trap] = fires(w, i, k, item[trap], frac)
    y = (w.rng.random(n) < p) & ~miserr
    pick = is_short & mc & w.item_trap[item] & ~y & ~miserr & ~guess
    if pick.any():
        fr = np.clip(w.theta[idx[pick], k_c[pick]] / L[idx[pick], k_c[pick]], 0, 1)
        miserr[pick] = w.rng.random(pick.sum()) < 1 / 3 + 2 / 3 * fr
    # goal-driven behaviours (v5b), only on ordinary practice
    behav = np.zeros(n, np.int8)
    if help_ok and d in TAUGHT:
        g = goals(w, idx, d)
        free = self_help
        frust = 1 - w.yesterday_acc[idx, d]
        start = w.rng.random(n) < 1 / (1 + np.exp(-(GAME_BASE + w.game_disp[idx] + GOAL_SCALE * (-GAME_VALUE * w.value[idx, d]
                                                       + GAME_FRUST * frust - GAME_PRIOR * prior_z(w, idx, d)))))
        on = (w.gaming[idx, d] > 0) | start
        w.gaming[idx[start], d] = w.rng.geometric(1 / GAME_BURST, size=start.sum())
        w.gaming[idx[on], d] -= 1
        k_c = np.where(is_short, np.maximum(k_short, 0), 0)
        automated = is_short & (w.theta[idx, k_c] / L[idx, k_c] > AUTOMATED)
        careless = ~on & automated & (w.rng.random(n) < CARELESS * np.exp(GOAL_SCALE * CARELESS_PAP * g[:, PAP]))
        harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE + w.harv_disp[idx] + GOAL_SCALE * (HARV_WA * g[:, WA]
                                                                          + HARV_PAP * g[:, PAP] - HARV_MAP * g[:, MAP])))))
        protest = ~on & ~careless & ~harvest & (w.rng.random(n) < 1 / (1 + np.exp(-(PROT_BASE - PROT_K * bel_logit(w)[idx, d]))))
        on, careless, harvest, protest = on & free, careless & free, harvest & free, protest & free
        behav = np.select([on, careless, harvest, protest], [1, 2, 3, 4], 0).astype(np.int8)
        y = y & (behav == 0)
        guess = guess | on | harvest | protest  # no learning, no memory update from these
        if learn:
            own = free & is_short & (behav == 0)
            if own.any():
                attribute(w, idx[own], d, y[own], judged(w, idx[own], d, p0[own]), p[own])
    bottom = hinted & ~y & (support == HINT)
    help_code = np.where(bottom, 2, np.where(hinted, 1, 0))
    help_code = np.where(behav == 1, 2, help_code)  # gaming clicks through to the bottom-out answer
    # response time
    k_for_rt = np.where(is_short, np.maximum(k_short, 0), 0)
    speed = 0.5 + 0.5 * np.exp(-w.prac_n[idx, k_for_rt] / RT_SPEED)
    t_alg = RT_BASE + RT_PER_ELEM * (n_un + 0.3 * n_auto) * speed
    t_route = np.where(route, RT_CHUNK, t_alg)
    rush = 0.6 + 0.4 / (1 + np.exp(-(1.5 + tau)))
    rt = t_route * rush * np.exp(w.rng.normal(scale=RT_SD, size=n)) + RT_HINT * hinted
    rt = np.where(guess, w.rng.uniform(2, 5, size=n), rt)
    rt = np.where(support == ANSWER_AI, w.rng.uniform(5, 15, size=n), rt)
    rt = np.where(behav == 1, w.rng.uniform(2, 6, size=n), rt)
    rt = np.where(behav == 2, 0.6 * rt, rt)
    rt = np.where(behav == 3, w.rng.uniform(2, 4, size=n), rt)
    if learn:
        gen = np.select([support == ANSWER_AI, hinted & ~bottom, bottom], [0.0, HINT_GEN, 0.0], 1.0)
        via_recall = y & (~mc | (w.rng.random(n) < q_rec / np.maximum(q_rec + (1 - q_rec) * fam_f, 1e-9)))
        effort_bonus = (1 + RE_C * (1 - p)) / (1 + RE_C / 2)
        retrieved = np.where(is_short, np.where(via_recall, effort_bonus, FAIL_LEARN), 1.0)
        gain = (G_PRACTICE * rate(w, idx) * (1 / (1 + np.exp(-(1.5 + tau)))) * np.exp(-GAMMA_L * overload)
                * ~guess * gen * retrieved)
        if is_short.any():
            i, k = idx[is_short], k_short[is_short]
            g = gain[is_short] * np.where(assist[is_short], 0.5, 1.0)
            w.theta[i, k] += g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])
            space(w, i, k, cal, y[is_short])
            w.day_tried[i, k] = True
            w.day_succ[i[y[is_short]], k[y[is_short]]] = True
            w.last_prac[i, k] = cal
            w.prac_n[i, k] += 1
            w.fam[i, k] += FAM_G * (1 - w.fam[i, k])
            w.fam_peak[i, k] = np.maximum(w.fam_peak[i, k], w.fam[i, k])
            far = y[is_short] & (w.item_dist[item[is_short]] > 0)
            w.span[i[far], k[far]] += SPAN_G * w.item_dist[item[is_short]][far] * (1 - w.span[i[far], k[far]])
            fix = miserr[is_short]
            if fix.any():
                conf_fix = judged(w, i[fix], d, p0[is_short][fix])
                correct_error(w, i[fix], k[fix], item[is_short][fix], conf_fix, L)
        for e in np.unique(e_comp[~is_short]):
            m = (~is_short) & (e_comp == e)
            comps = list(w.hyper[e][1])
            i = idx[m]
            th, Lm = w.theta[np.ix_(i, comps)], L[np.ix_(i, comps)]
            automated = th / Lm > AUTOMATED
            mult = np.where(assist[m][:, None] & automated, 0.5, 1.0)
            w.theta[np.ix_(i, comps)] = th + 0.7 * gain[m][:, None] * mult * np.maximum(0, 1 - th / Lm)
            w.together[i, e] += 1
            for c_ in comps:
                space(w, i, np.full(len(i), c_), cal, y[m])
            w.last_prac[np.ix_(i, comps)] = cal
            w.prac_n[np.ix_(i, comps)] += 1
            # discovery of the chunked route, and its takeover once discovered
            found = w.disc[i, e]
            ready = readiness(w, i, e, L)
            hazard = DISC_H0 / (1 + np.exp(-DISC_K * (ready - 1))) * (1 + IMPASSE * w.last_fail[i, e])
            new = ~found & (w.rng.random(len(i)) < hazard)
            w.disc[i[new], e] = True
            w.disc_n[i[new], e] = w.together[i[new], e]
            w.pK[i[new], e] = PK0
            w.prof[i[new], e] = PROF0
            old = found
            pk = w.pK[i[old], e]
            w.pK[i[old], e] = pk + TAKEOVER * pk * (1 - pk)
            used = route[m]
            w.prof[i[used], e] += PROF_RATE * (1 - w.prof[i[used], e])
            w.last_fail[i, e] = ~y[m]
        w.last_seen[idx, item] = cal
        update_stability(w, idx[~guess], item[~guess], y[~guess], p[~guess], cal)
    if log:
        for key, val, dt in (("learner", idx, np.int16), ("day", np.full(n, w.day), np.int16), ("item", item, np.int16),
                             ("comp", k_short, np.int8), ("hyper", e_comp, np.int8), ("domain", np.full(n, d), np.int8),
                             ("correct", y, np.bool_), ("assist", assist, np.bool_), ("rt", rt, np.float32),
                             ("help", help_code, np.int8), ("route", route, np.bool_), ("miserr", miserr, np.bool_),
                             ("behav", behav, np.int8)):
            w.log[key].append(np.asarray(val).astype(dt))
    w.week_correct[idx, d] += y
    w.week_n[idx, d] += 1
    return y


def choose(w: World, idx, d, newest_share=0.7, composite_share=0.3):
    q_cur = min(PER_DOMAIN - 1, w.day // DAYS_PER_COMP)
    n = len(idx)
    newest = w.rng.random(n) < newest_share
    q = np.where(newest, q_cur, w.rng.integers(0, q_cur + 1, size=n))
    k_short = comp(d, 0) + q
    avail = [e for e, (dd, comps) in enumerate(w.hyper) if dd == d and max(comps) <= comp(d, q_cur)]
    e_comp = np.full(n, -1)
    if avail:
        use = w.rng.random(n) < composite_share
        e_comp[use] = w.rng.choice(avail, size=use.sum())
        k_short[use] = -1
    return k_short, e_comp


def school_day(w: World, extra=None):
    """One school day of the taught curriculum. extra: optional callback(w) for branch treatments."""
    n = N_LEARNERS
    if TWO_STORE:
        day_start(w, calendar(w.day))
    else:
        decay_to(w, calendar(w.day))
    lessons(w)
    acc_today = np.zeros((n, N_DOMAINS))
    n_today = np.zeros((n, N_DOMAINS))
    for d in TAUGHT:
        base = 2 + 2 * (w.yesterday_acc[:, d] < 0.55)
        g = goals(w, np.arange(n), d)
        p_skip = 1 / (1 + np.exp(-(SKIP_BASE + GOAL_SCALE * (SKIP_WA * g[:, WA] + SKIP_PAV * g[:, PAV] - SKIP_MAP * g[:, MAP])
                                   - BEL_SKIP * (belonging(w)[:, d] - 0.5))))
        skip = w.rng.binomial(base, p_skip)
        w.assigned[:, d] += base
        w.skipped[:, d] += skip
        opt_rate = np.maximum(0.0, 0.6 * w.pi + 0.3) * np.exp(GOAL_SCALE * (0.4 * g[:, MAP] - 0.4 * g[:, WA]))
        if w.board:
            on_board = board_chance(w)
            opt_rate = opt_rate * np.exp(-VIS_COST * w.hide[w.cls] * on_board + VIS_PAP * GOAL_SCALE * g[:, PAP] * (1 - on_board))
        optional = w.rng.poisson(opt_rate)
        count = base - skip + optional
        tau = effort(w, np.arange(n), d)
        own = base - skip
        stopped = np.zeros(n, bool)
        for slot in range(int(count.max())):
            idx = np.flatnonzero((count > slot) & ~stopped)
            k_short, e_comp = choose(w, idx, d)
            homework = (slot >= own[idx]) & (w.parent[idx] > 0) & (w.rng.random(len(idx)) < PARENT_HELP)
            sup = np.where(homework, np.where(w.parent[idx] == 2, ANSWER_AI, HINT_AI), -1)
            w.par_sup[idx[homework & (w.parent[idx] == 1)]] += 1
            w.par_int[idx[homework & (w.parent[idx] == 2)]] += 1
            y = attempt(w, idx, d, k_short, e_comp, tau=tau[idx] - 0.05 * slot, support=sup)
            np.add.at(w.opt_correct, idx[(slot >= own[idx]) & y], 1)
            failed = idx[~y]
            stopped[failed[w.rng.random(len(failed)) < quit_chance(w, failed, d)]] = True
            acc_today[idx, d] += y
            n_today[idx, d] += 1
        w.quit_days[:, d] += stopped
        w.prac_days[:, d] += count > 0
    with np.errstate(invalid="ignore", divide="ignore"):
        w.yesterday_acc = np.where(n_today > 0, acc_today / np.maximum(n_today, 1), w.yesterday_acc)
    if extra is not None:
        extra(w)
    w.helpless *= HELP_DECAY
    if "C" in RIVAL:
        phi_d = 0.5 ** (1 / DRIFT_HALF)
        w.drift = phi_d * w.drift + np.sqrt(1 - phi_d ** 2) * w.rng.normal(scale=DRIFT_SD, size=n)
    phi = 0.5 ** (1 / STATE_HALF_LIFE)
    w.state = phi * w.state + np.sqrt(1 - phi ** 2) * w.rng.normal(scale=STATE_SD, size=n)
    L = w.limit()
    w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / L)
    w.peak = np.maximum(w.peak, w.theta)
    new = (w.pK >= 0.5) & ~w.chunked
    w.chunked |= new
    w.chunk_day[new] = w.day
    if w.day % 5 == 4:
        weekly_beliefs(w)
        weekly_teaching(w, L)
        weekly_task(w)
        phi_e = 0.5 ** (1 / ENGAGE_HALF_LIFE)
        w.engage = phi_e * w.engage + np.sqrt(1 - phi_e ** 2) * w.rng.normal(scale=ENGAGE_SD, size=n)
    if TWO_STORE:
        day_end(w, calendar(w.day))
    w.day += 1


def weekly_teaching(w: World, L):
    """A teacher who knows a taught component's misconception teaches against it once a week."""
    q_cur = min(PER_DOMAIN - 1, w.day // DAYS_PER_COMP)
    for k in w.mis_comps:
        if k % PER_DOMAIN > q_cur:
            continue
        who = np.flatnonzero(w.teacher_knows[w.cls, k])
        frac = w.theta[who, k] / L[who, k]
        for c in (0, 1):  # refutation addresses the intuition in both framings
            pk = w.prim_peak[who, w.prim_of[k], c]
            mis_set(w, who, k, c, np.maximum(MIS_FLOOR * pk, mis_get(w, who, k, c) * (1 - REFUTE * frac)), spill=0.0)
            w.sc[who, k, c] += SC_REF * (SC_MAX - w.sc[who, k, c])


def answer_short(w: World, idx, d, item):
    """Answers to one given short item, without learning: (correct, judged chance of success)."""
    k = item // ITEMS_PER_COMP
    L = w.limit()
    tau = effort(w, idx, d)
    eta = ability(w.theta[idx, k]) - w.delta_item[item] + w.idio[idx, item] + ZETA * tau
    q = respond(1 / (1 + np.exp(-eta)), known(w.theta[idx, k] / L[idx, k]))
    p = np.where(w.item_mc[item], 0.25 + 0.75 * q, q)
    y = w.rng.random(len(idx)) < p
    y = y & ~intuitive_fires(w, idx, item, L)
    return y, judged(w, idx, d, p)


def intuitive_fires(w: World, idx, item, L=None):
    """Whether the intuitive fragment answers a trap item instead of the schema (False on other items)."""
    if not w.item_trap[item]:
        return np.zeros(len(idx), bool)
    L = w.limit() if L is None else L
    k = item // ITEMS_PER_COMP
    return fires(w, idx, np.full(len(idx), k), np.full(len(idx), item), w.theta[idx, k] / L[idx, k])


def answer_kind(w: World, idx, d, item):
    """Answer type to one short item, without learning: 0 right, 1 the intuitive answer, 2 other wrong."""
    k = item // ITEMS_PER_COMP
    L = w.limit()
    eta = ability(w.theta[idx, k]) - w.delta_item[item] + w.idio[idx, item] + ZETA * effort(w, idx, d)
    right = w.rng.random(len(idx)) < respond(1 / (1 + np.exp(-eta)), known(w.theta[idx, k] / L[idx, k]))
    fired = intuitive_fires(w, idx, item, L)
    if w.item_trap[item] and w.item_mc[item]:
        fired |= ~right & (w.rng.random(len(idx)) < 1 / 3 + 2 / 3 * np.clip(w.theta[idx, k] / L[idx, k], 0, 1))
    return np.where(fired, 1, np.where(right, 0, 2))


def reason(w: World, idx, item, y):
    """Strength of the reason a learner can give for their answer to a short item (v5c2)."""
    k = item // ITEMS_PER_COMP
    frac = w.theta[idx, k] / w.limit()[idx, k]
    wrong = MIS_ARG * mis_get(w, idx, k, w.item_ctx[item]) if w.item_trap[item] else 0.0
    return np.where(y, frac, wrong)


def revise(w: World, idx, item, y, c, other_y, other_c):
    """Each learner in idx meets a bare answer (other_y, held with confidence other_c, no reason given)
    to the same short item and keeps or takes it. Learning follows the change. Returns the revised answers."""
    k = item // ITEMS_PER_COMP
    differ = y != other_y
    own = w.theta[idx, k] / w.limit()[idx, k]
    pull = SWITCH_K * (other_c - c) - ARG * own * reason(w, idx, item, y)
    take = differ & (w.rng.random(len(idx)) < 1 / (1 + np.exp(-pull)))
    new = np.where(take, other_y, y)
    _discussion_learning(w, idx, k, item, y, new)
    return new


def discuss_pairs(w: World, a, b, item, y, c):
    """Discussion of one short item in pairs (a[j], b[j]), given every learner's first answer y and
    judged confidence c (indexed by learner). Returns the answers after discussion, for a and b."""
    k = item // ITEMS_PER_COMP
    ya, yb = y[a], y[b]
    follow = 0.5 * (w.theta[a, k] / w.limit()[a, k] + w.theta[b, k] / w.limit()[b, k])  # the pair settles on one answer
    pull = SWITCH_K * (c[b] - c[a]) + ARG * follow * (reason(w, b, item, yb) - reason(w, a, item, ya))
    a_takes = w.rng.random(len(a)) < 1 / (1 + np.exp(-pull))
    na = np.where(ya != yb, np.where(a_takes, yb, ya), ya)
    nb = np.where(ya != yb, np.where(a_takes, yb, ya), yb)
    L = w.limit()
    both_wrong = ~ya & ~yb
    share = 0.5 * (w.theta[a, k] / L[a, k] + w.theta[b, k] / L[b, k])
    together = both_wrong & (w.rng.random(len(a)) < CO_CONSTRUCT * share)
    na, nb = na | together, nb | together
    _discussion_learning(w, a, k, item, ya, na)
    _discussion_learning(w, b, k, item, yb, nb)
    return na, nb


def _discussion_learning(w: World, idx, k, item, before, after):
    L = w.limit()
    up, down = idx[~before & after], idx[before & ~after]
    frac = w.theta[up, k] / L[up, k]
    w.theta[up, k] += G_PRACTICE * np.maximum(0, 1 - frac)
    c = w.item_ctx[item]
    mis_set(w, up, k, c, mis_get(w, up, k, c) * (1 - REFUTE * frac))
    if w.item_trap[item]:
        cur = mis_get(w, down, k, c)
        mis_set(w, down, k, c, cur + MIS_PASS * (1 - cur))


def weekly_task(w: World):
    """One whole task a week, cycling through the task classes: only this raises task-class knowledge."""
    r = (w.day // 5) % N_TASK_CLASSES
    w.psi[:, r] += G_TASK * rate(w)


def weekly_beliefs(w: World):
    have = w.week_n > 0
    acc = np.where(have, w.week_correct / np.maximum(w.week_n, 1), np.nan)
    z = np.full_like(acc, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            for c in np.unique(w.cls):
                m = w.cls == c
                a = acc[m]
                mu, sd = np.nanmean(a, 0), np.nanstd(a, 0) + 1e-6
                z[m] = (a - mu) / sd
    for d in TAUGHT:
        near = FAMILY[d]
        far = [o for o in TAUGHT if o not in (d, near)]
        ok = have[:, d] & have[:, far].all(1) & have[:, near]
        own, other, nb = z[ok, d], z[ok][:, far].mean(1), z[ok, near]
        if w.adol:
            own = own + OPT0 - OPT_SLOPE * (age(w) - 8.5)
        w.beta[ok, d] += RHO_SELF * (own - w.beta[ok, d]) - KAPPA_SELF * (other - own) + KAPPA_NEAR * (nb - own)
    w.value += RHO_VALUE * (w.beta - w.value)
    # goal states: failure, decay, class climate, spread of work avoidance
    gs = w.goal_state
    zz = np.nan_to_num(z)
    fail = np.maximum(0, -zz)
    gs[:, :, MAP] -= GOAL_FAIL * fail
    gs[:, :, PAV] += GOAL_FAIL * fail
    gs *= 1 - GOAL_DECAY
    clim = w.climate[w.cls]
    total = w.goal_trait + gs
    pull = GOAL_CLIMATE * (2 / (1 + np.exp(-2 * w.ident)) - 0.5)  # low identity: away from the climate
    gs[:, :, MAP] += pull * (clim[:, None, 0] - total[:, :, MAP])
    gs[:, :, PAP] += pull * (clim[:, None, 1] - total[:, :, PAP])
    gs[:, :, PAV] += pull * (clim[:, None, 1] - total[:, :, PAV])
    wa = total[:, :, WA]
    class_wa = np.zeros((w.cls.max() + 1, N_DOMAINS))
    np.add.at(class_wa, w.cls, wa)
    class_wa /= np.bincount(w.cls)[:, None]
    gs[:, :, WA] += WA_SPREAD * peer_weight(w)[:, None] * (class_wa[w.cls] - wa)
    if w.adol:
        weekly_adolescence(w, np.nan_to_num(z))
    weekly_belonging(w, np.nan_to_num(z))
    w.week_correct[:] = 0
    w.week_n[:] = 0


def weekly_belonging(w: World, z):
    """Appraisal, identity, teacher support and agentic engagement, once a week (v5d)."""
    low = np.maximum(0, -z)
    if RELATIONAL:
        nf = (w.friends >= 0).sum(1).astype(float)
        given = w.help_given - w.help_given.mean(0)
        peer = 0.5 * ((nf - nf.mean()) / (nf.std() + 1e-6))[:, None] + 0.5 * given / (given.std(0) + 1e-6)
    else:
        recv = w.help_recv - w.help_recv.mean(0)
        peer = recv / (recv.std(0) + 1e-6)
    target = BS_TEACH * w.tsup[:, None] + BS_PEER * peer + BS_REC * z - BS_STEREO * w.stereo * low
    w.app_state += RHO_APP * (target - w.app_state)
    w.ident += RHO_ID * (bel_logit(w) + ID_REC * z - w.ident)
    w.help_recv_year += w.help_recv
    w.help_recv[:] = 0
    w.help_given_year += w.help_given
    w.help_given[:] = 0
    g_map = (w.goal_trait + w.goal_state)[:, list(TAUGHT), MAP].mean(1)
    ae_now = 0.5 * g_map + 0.5 * bel_logit(w)[:, list(TAUGHT)].mean(1) + w.rng.normal(scale=0.5, size=N_LEARNERS)
    w.weekly_ae.append((w.ae.copy(), w.tsup.copy()))
    w.tsup += RHO_TS * (w.warmth[w.cls] + TS_AE * w.ae - w.tsup)  # responds to last week's engagement
    w.ae = ae_now


def age(w: World):
    return 8.5 + 2 * w.cycle + w.day / 180


def puberty(w: World):
    return 1 / (1 + np.exp(-(age(w) - w.onset) / P_WIDTH)) if w.adol else np.zeros(N_LEARNERS)


def peer_weight(w: World):
    if not w.adol:
        return np.ones(N_LEARNERS)
    return (1 + puberty(w)) * max(0.0, 1 - RESIST_SLOPE * max(0.0, age(w) - 14))


def weekly_adolescence(w: World, z):
    """Stage-environment fit, teacher support and friends' pull on value, once a week (v7b)."""
    T = list(TAUGHT)
    gap = np.maximum(0, AUT_NEED0 + AUT_P * puberty(w) - w.aut_offer[w.cls])
    w.value[:, T] -= FIT_V * gap[:, None]
    w.goal_state[:, T, MAP] -= FIT_G * gap[:, None]
    low = np.maximum(0, -z[:, T])
    w.value[:, T] += TV_W * w.tsup[:, None] * (1 + LOW_W * low)
    fr = w.friends
    has = fr >= 0
    fv = np.where(has[:, :, None], w.value[np.maximum(fr, 0)], 0.0).sum(1) / np.maximum(has.sum(1), 1)[:, None]
    some = has.any(1)
    w.value[some] += FRIEND_V * peer_weight(w)[some, None] * (fv[some] - w.value[some])


def make_friends(w: World, rng):
    n = N_LEARNERS
    L = w.limit()
    lvl = (w.theta / L).mean(1)
    sociable = rng.normal(scale=SOC_SD, size=n)
    tie = np.zeros((n, n), bool)
    for c in np.unique(w.cls):
        members = np.flatnonzero(w.cls == c)
        for i_ in members:
            others = members[members != i_]
            wgt = np.exp(-np.abs(lvl[others] - lvl[i_]) / lvl.std())
            m = min(len(others), rng.poisson(N_FRIENDS / 2 * np.exp(sociable[i_] - SOC_SD ** 2 / 2)))
            tie[i_, rng.choice(others, m, replace=False, p=wgt / wgt.sum())] = True
    tie |= tie.T
    w.friends = np.full((n, F_MAX), -1)
    for i_ in range(n):
        f = np.flatnonzero(tie[i_])[:F_MAX]
        w.friends[i_, :len(f)] = f


def start_adolescence(w: World, seed: int):
    w.adol = True
    r = np.random.default_rng(seed + 7101)
    w.onset = r.normal(ONSET_MEAN, ONSET_SD, size=N_LEARNERS)
    w.aut_offer = np.full(w.cls.max() + 1, AUT_ELEM)
    w.theta_start = w.theta.copy()


def new_cycle(w: World):
    """The next two grades: a new curriculum on the same structure, starting from a level set by the last
    cycle's attainment; everything about the learner other than knowledge of the old content carries."""
    n = N_LEARNERS
    L = w.limit()
    att = (w.theta[:, :PER_DOMAIN * len(TAUGHT)] / L[:, :PER_DOMAIN * len(TAUGHT)]).mean(1)
    zt = (att - att.mean()) / att.std()
    w.theta = w.theta_start * np.exp(CARRY * zt)[:, None]
    w.peak, w.theta0 = w.theta.copy(), w.theta.copy()
    w.last_prac[:] = -1
    w.half[:] = KC_HALF
    w.prac_n[:] = 0
    w.fam = np.clip(w.theta / w.limit(), 0, 1)
    w.fam_peak = w.fam.copy()
    w.span[:] = SPAN0
    w.discrim[:] = 0
    w.last_seen[:] = -999
    w.stab[:] = 0
    w.rev_day[:] = 0
    for a in (w.chunked, w.disc, w.last_fail):
        a[:] = False
    for a in (w.together, w.pK, w.prof):
        a[:] = 0
    w.chunk_day[:] = -1
    w.disc_n[:] = -1
    w.day, w.decay_cal = 0, 0
    w.cycle += 1
    init_stores(w)
    w.log = {k: [] for k in w.log}
    w.help_edges = []
    w.weekly_ae = []


def to_middle_school(w: World, seed: int):
    """Entering a middle school: classes re-formed by level, new friends, new teachers (v7b)."""
    r = np.random.default_rng(seed + 7102)
    n = N_LEARNERS
    L = w.limit()
    lvl = (w.theta / L).mean(1)
    noise = r.normal(scale=lvl.std(), size=n)
    order = np.argsort(noise if os.environ.get("MS_CLASSES") == "random" else lvl + noise)
    w.cls = np.empty(n, int)
    w.cls[order] = np.arange(n) // CLASS_SIZE
    n_cls = w.cls.max() + 1
    w.warmth = r.normal(-WARM_DROP, 0.5, size=n_cls)
    w.tsup = w.warmth[w.cls].copy()
    w.aut_offer = np.full(n_cls, AUT_MS)
    w.climate = r.normal(scale=0.5, size=(n_cls, 2)) + np.array([-CLIM_SHIFT, CLIM_SHIFT])
    w.teacher_knows = r.random((n_cls, K)) < TEACHER_KNOWS
    make_friends(w, r)


def board_chance(w: World):
    """Chance of appearing on a board of the class's BOARD_TOP best answerers, from last week's standing."""
    acc = w.yesterday_acc[:, list(TAUGHT)].mean(1)
    pct = np.zeros(N_LEARNERS)
    for c in np.unique(w.cls):
        m = np.flatnonzero(w.cls == c)
        pct[m] = np.argsort(np.argsort(acc[m])) / max(len(m) - 1, 1)
    cut = 1 - BOARD_TOP / CLASS_SIZE
    return 1 / (1 + np.exp(-20 * (pct - cut)))


def attribute(w: World, idx, d, y, conf, p):
    """How each learner in idx explains an outcome (v6b): 0 ability, 1 effort or strategy, 2 external."""
    ms = w.mindset[idx]
    stab = STAB_W * np.where(y, conf - 0.5, 0.5 - conf)  # an expected outcome gets a stable cause
    s = np.column_stack([AB0 + w.style[idx, d] - MS_W * ms + stab + np.where(y, 0.5 + SSB, 0.0),
                         EF0 + 0.5 * MS_W * ms + CLIM_W * w.errclim[w.cls[idx]],
                         EX0 + np.where(y, -SSB, SSB) + TASK_W * (0.5 - p)])
    pr = np.exp(s - s.max(1, keepdims=True))
    pr /= pr.sum(1, keepdims=True)
    cat = (pr.cumsum(1) < w.rng.random(len(idx))[:, None]).sum(1)
    np.add.at(w.attr_counts, (idx, d, y.astype(int), cat), 1)
    fail = ~y
    ab, ef, ex = idx[fail & (cat == 0)], idx[fail & (cat == 1)], idx[fail & (cat == 2)]
    w.beta[ab, d] -= AB_BETA
    w.goal_state[ab, d, PAV] += AB_PAV
    w.helpless[ab, d] += HELP_TAU
    w.helpless[ef, d] -= EFF_TAU
    w.value[ex, d] -= EXT_VAL
    w.last_attr[idx] = np.where(fail, cat + 1, 0)
    w.err_run[idx, d] = np.where(y, 0, w.err_run[idx, d] + 1)
    return cat


def quit_chance(w: World, idx, d):
    g = goals(w, idx, d)
    return 1 / (1 + np.exp(-(Q0 + Q_RUN * w.err_run[idx, d] + Q_AB * (w.last_attr[idx] == 1) - Q_PI * w.pi[idx]
                              - GOAL_SCALE * Q_MAP * g[:, MAP] - Q_CLIM * w.errclim[w.cls[idx]])))


def practice_game(w: World, committed_share: float, days: int = 40, rng=None):
    """A class practice (0 settled) against a committed minority using 1 (Centola et al. 2018). Each day
    learners meet a random classmate and record their practice; a learner updates to the more frequent
    practice in memory with probability rising with identity with the class. Returns the share of the
    uncommitted using 1 at the end."""
    rng = rng or np.random.default_rng(0)
    n = N_LEARNERS
    ident = w.ident[:, list(TAUGHT)].mean(1)
    conform = 1 / (1 + np.exp(-2 * ident))
    committed = np.zeros(n, bool)
    for c in np.unique(w.cls):
        m = np.flatnonzero(w.cls == c)
        committed[rng.choice(m, int(round(committed_share * len(m))), replace=False)] = True
    use = committed.astype(int)
    mem = np.zeros((n, MEMORY), int)
    for t in range(days * 4):
        partner = np.empty(n, int)
        for c in np.unique(w.cls):
            m = rng.permutation(np.flatnonzero(w.cls == c))
            partner[m] = np.roll(m, 1)
        mem[:, t % MEMORY] = use[partner]
        share = mem.mean(1)
        update = ~committed & (rng.random(n) < conform)
        flip = np.where(share > 0.5, 1, np.where(share < 0.5, 0, use))
        use = np.where(update, flip, use)
    return float(use[~committed].mean())


def test_score(w: World, d: int, n_items: int = 40, upto: int | None = None, form: int | None = None,
               fmt: str = "cr", dist: float = 0.0, comps=None, select: bool = True, raw: bool = False):
    """A test of fresh items on the components taught so far (or comps); no learning, no memory. With form
    set, every learner gets the same items, and the same form can be given twice. fmt 'mc' or 'cr'; dist:
    distance from the taught context; select: items do not announce their component (v6a)."""
    q_hi = min(PER_DOMAIN - 1, w.day // DAYS_PER_COMP) if upto is None else upto
    pool = np.arange(comp(d, 0), comp(d, q_hi) + 1) if comps is None else np.asarray(comps)
    n = N_LEARNERS
    if form is None:
        k = pool[w.rng.integers(0, len(pool), size=(n, n_items))]
        delta = w.rng.normal(scale=0.3, size=K)[k] + w.rng.normal(scale=0.6, size=(n, n_items))
    else:
        f = np.random.default_rng(form)
        k1 = pool[f.integers(0, len(pool), size=n_items)]
        k = np.broadcast_to(k1, (n, n_items))
        delta = np.broadcast_to(f.normal(scale=0.3, size=K)[k1] + f.normal(scale=0.6, size=n_items), (n, n_items))
    th = np.take_along_axis(w.theta, k, 1)
    tau = (0.5 * w.value[:, d] + 0.4 * w.pi + w.incentive[w.cls])[:, None] + w.rng.normal(scale=0.6, size=(n, n_items))
    if "A" in RIVAL:
        tau = tau + (w.state + w.engage + w.rng.normal(scale=TEST_SD, size=n))[:, None]
    if "B" in RIVAL and dist == 0.0:
        dist = TEST_DIST
    span = np.take_along_axis(w.span, k, 1)
    eta = ability(th) - delta + ZETA * tau + w.rng.normal(scale=IDIO_SD, size=(n, n_items))
    Lk = np.take_along_axis(w.limit(), k, 1)
    q = respond(1 / (1 + np.exp(-eta)), known(th / Lk)) / (1 + np.exp(-(NOTICE_K * (span - dist) + NOTICE_0)))
    lure = (np.random.default_rng(form) if form is not None else w.rng).random(n_items)
    p = 0.25 + 0.75 * (q + (1 - q) * FAM_REC * np.take_along_axis(w.fam, k, 1) * (1 - lure)) if fmt == "mc" else q
    p = np.where(tau < -1.8, 0.25, p)
    if select:
        in_pool = np.zeros(K + 1, bool)
        in_pool[pool] = True
        pos = k % PER_DOMAIN
        kl = np.maximum(k - 1, 0)
        p_l = np.where((pos > 0) & in_pool[kl], w.sim[kl] / (1 + np.exp(np.take_along_axis(w.discrim, kl, 1))), 0.0)
        p_r = np.where((pos < PER_DOMAIN - 1) & in_pool[np.minimum(k + 1, K)],
                       w.sim[k] / (1 + np.exp(np.take_along_axis(w.discrim, k, 1))), 0.0)
        confused = w.rng.random((n, n_items)) < 1 - (1 - p_l) * (1 - p_r)
        p = np.where(confused, 0.25 if fmt == "mc" else 0.0, p)
    y = w.rng.random((n, n_items)) < p
    return (y, k) if raw else y.mean(1)


def case_lesson(w: World, idx, k: int, kind: str):
    """A lesson on component k for learners idx (v6a experiments): 'tell' (one case), 'separate' (two cases
    studied apart), 'compare' (two cases compared) or 'invent' (inventing with contrasting cases, then told).
    The same knowledge gain; they differ in how far they widen the span."""
    L = w.limit()
    w.theta[idx, k] += G_LESSON * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])
    add = {"tell": SPAN_CASE, "separate": 2 * SPAN_CASE, "compare": SPAN_CMP, "invent": SPAN_INV}[kind]
    w.span[idx, k] += add * (1 - w.span[idx, k])
    w.fam[idx, k] += FAM_LESSON * (1 - w.fam[idx, k])
    w.fam_peak[idx, k] = np.maximum(w.fam_peak[idx, k], w.fam[idx, k])
    w.last_prac[idx, k] = calendar(w.day)


def restudy(w: World, idx, k: int):
    """Re-exposure to component k without retrieval: familiarity, and the gain of feedback without a
    successful retrieval."""
    L = w.limit()
    w.theta[idx, k] += FAIL_LEARN * G_PRACTICE * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])
    w.fam[idx, k] += FAM_G * (1 - w.fam[idx, k])
    w.fam_peak[idx, k] = np.maximum(w.fam_peak[idx, k], w.fam[idx, k])
    w.last_prac[idx, k] = calendar(w.day)


def rich_score(w: World, idx, task_comps, context, support=False, task_class=None):
    """A rich task scored on a continuous scale by a rater: elements across domains, a setting the
    learner may know from outside school, overload, state that day, rater error."""
    L = w.limit()
    th = w.theta[np.ix_(idx, task_comps)]
    for e, (_, comps) in enumerate(w.hyper):
        if set(comps) <= set(task_comps):
            pos = [task_comps.index(c) for c in comps]
            ch = w.chunked[idx, e]
            th[np.ix_(ch, pos)] = th[np.ix_(ch, pos)].mean(1, keepdims=True)
    level = 0.5 * th.min(1) + 0.5 * th.mean(1)
    frac = th / L[np.ix_(idx, task_comps)]
    automated = frac > AUTOMATED
    n_auto = automated.sum(1)
    n_un = np.where(automated, 0, 1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)
    if task_class is not None:
        # Knowing how to do this kind of whole task is a chunked schema for it: it scales the
        # unautomated elements the task poses by 2 * sigmoid(-psi), 1 for an average learner (v3b).
        n_un = n_un * 2 / (1 + np.exp(w.psi[idx, task_class]))
    un_eff = np.maximum(0, n_un - 2) if support else n_un
    overload = np.maximum(0.0, un_eff + 0.3 * n_auto - w.capacity()[idx])
    tau = (0.5 * w.value[idx][:, list({c // PER_DOMAIN for c in task_comps})].mean(1) + 0.4 * w.pi[idx] + w.state[idx]
           + w.rng.normal(scale=DAILY_SD, size=len(idx)))
    eta = (ability(level) - GAMMA_R * overload + ZETA * tau + CONTEXT_SD * w.x[idx, context]
           + SUPPORT * support)
    if task_class is not None:
        wrong_turn = w.rng.random(len(idx)) < 1 / (1 + np.exp(eta))
        eta = eta - CASCADE * wrong_turn
    return eta + w.rng.normal(scale=0.3, size=len(idx))


def logs(w: World) -> dict:
    return {k: np.concatenate(v) if v else np.array([]) for k, v in w.log.items()}


def branch(w: World) -> World:
    return copy.deepcopy(w)
