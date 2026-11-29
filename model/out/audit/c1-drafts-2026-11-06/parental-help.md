# C1 draft: parental-help (Parental help with homework)

Drafted 2026-11-06 by an agent (claude/unspecified), for the certainty ladder in PLAYBOOK §5b (C1 = rivals and a null
named, a falsification signature against each rival, conditions written). This is a draft. It does not change
`mechanisms.yaml`, and the rung stays C0 until a reviewer accepts a specification and the record is updated.

**Verdict: C1-READY DRAFT.** The decisive signature (a lagged design, prior achievement → later help) names an
observable and a direction. It has a published candidate source, but that source is **not read**. It must be read
before the row is registered. The cross-sectional row PA1 is not a signature for this form, for the reasons in §4.

## 0. What was read, and what was not

- **Read:** `mechanisms.yaml` (this record); PLAYBOOK.md lines 200–230 and 314–360; `world.py`, code only
  (lines 990–1003, parent assignment; 1925–1960, the optional-practice loop with parent help; the `COPY_NO_RETRIEVAL`
  lines); K49 §6, the PA1/PA2 rows and the corrections of 2 Nov; `K50-review/REVIEW-PA1-SM1-RS1-DS1.md` (PA1 section);
  J2 §5; K23 §1.5; DATASETS.md (dataset list).
- **No model output was looked at while these signatures were written.** I opened no file under `out/` except to
  create this folder. I ran no simulator and opened no score or discrimination file. One thing was seen in passing:
  the `performance` block of this record, which says H1 and P4 are failing. No signature below uses it. Nothing under
  a `` directory was read.

## 1. The in-world form, as the code states it

- At entry, a learner has a helping parent with probability sigmoid(0.5 h), where h is home resources. If so, the
  parent is intrusive (type 2) with probability sigmoid(−0.8 z(prior level)), otherwise supportive (type 1). **The
  type is a fixed trait.** It never responds to how the child is doing later.
- Help occurs only on **optional** attempts (slots after the learner's own assigned ones), each with probability
  `PARENT_HELP` = .5. Intrusive help hands over the answer (`ANSWER_AI`), which is not a retrieval under
  `COPY_NO_RETRIEVAL`, so that attempt teaches nothing. Supportive help gives a hint (`HINT_AI`).
- The form therefore says three things:
  - (F1) help is not evoked by struggle;
  - (F2) the kind of help, not its amount, carries the effect: supportive help is positive or neutral, intrusive help
    is negative;
  - (F3) help happens only where the learner chose to practise more.

## 2. Rivals and the null

| id | Mechanism | Source |
|---|---|---|
| **selection** (evocation) | Parents help more *when and because* the child struggles. The negative frequency–achievement correlation is reverse causation. | Barger et al. 2019 (authors' reading); Hill & Tyson 2009; Moroni et al. 2015; Silinskas et al. 2013 (title only, not read); Pomerantz & Eaton 2001 (cited, not read) |
| **frequency-harm** (added here) | Help harms in proportion to its amount, whatever its kind (dependence, less own retrieval). | Moroni et al. 2015 (frequency negative beside the quality terms); Patall et al. 2008 (direct aid not negative, which is against it) |
| **no-parents** (null) | No parental help. | PARSIMONY |

`frequency-harm` is not in `mechanisms.yaml`. It is proposed here because Moroni's frequency term is negative even
with quality in the model, and the current form cannot produce that except through intrusive help.

## 3. Falsification signatures

### 3a. Against `selection`: the lagged evocation path (the decisive one)

- **Observable.** Two waves, a year apart, ages ≈ 9–14. Regress help frequency at t2 on maths achievement at t1,
  controlling for help at t1. The statistic is the standardised path prior achievement → later help.
- **What the form predicts.** Exactly 0 for the help *rate*. Presence and type are fixed at entry, and the per-attempt
  rate is the constant `PARENT_HELP`. For a help *count* the form predicts a path ≥ 0: higher achievers do more
  optional practice, through conscientiousness and mastery goals.
- **What the rival predicts.** A negative path.
- **What sinks the form.** A path of β ≤ −.10 whose CI excludes 0, in an in-band sample, on the rate or on
  survey-reported frequency. That result favours `selection`. The .10 threshold is a judgement: it is the size at
  which a lagged survey path of this kind is usually treated as substantive. It is stated here before any source was
  read for it.
- **Where it could be observed.**
  - Silinskas et al. 2013, "Children's poor academic performance evokes parental homework assistance". The title
    states the rival's result. The paper is **not read**: its sample, ages, statistic and size are unknown here. If it
    reports a negative lagged path at ages 9–14, it is expected to **sink this form as written**. That is a result,
    not a reason to withhold C1.
  - Moroni et al. 2015 (Grade 6, N 1,685, longitudinal; ABS only). It may carry the lagged path.
  - ECLS-K:2011 parent homework-help items across grades 1–5, beside the spring maths thetas: a registrable target at
    ages 7–11. DATASETS.md marks the items **unverified**. Check the codebook first.
- **Second half of the same design.** The path help(t1) → achievement(t2), with achievement(t1) controlled.
  - Under `selection`, about 0 or small.
  - Under the form, its sign depends on the parent type mix: intrusive help negative, supportive help positive.
  - This half separates the form from `frequency-harm` (3c), not from `selection`.

### 3b. Against the null `no-parents`: an experiment that raises supportive help

- **Observable.** A randomised parent-training trial that raises supportive homework help, with maths achievement as
  the outcome.
- **What the form predicts.** d > 0. Under (F2) a hint turns an optional attempt into a better-encoded retrieval.
- **What the null predicts.** d ≈ 0.
- **What would count.** A pooled d whose CI excludes 0 on the positive side favours the form. A CI whose upper bound
  is below +.10 favours the null.
- **Existing data.** Patall et al. 2008: parent-training experiments d = .11 [−.06, .27] (k 5). That CI spans both
  readings, so this source is **undecidable**. No school-age maths trial with a tighter CI was found in the strands
  read.
- **A weaker observational signature.** PA2 / `ph_parents`, with prior level controlled: supportive help → later
  achievement > 0, intrusive < 0 (Moroni 2015; Dumont 2012, two grade-8 samples).
  - The form predicts both signs.
  - The null predicts neither, since it has no help.
  - The rival `selection` alone predicts both coefficients ≤ 0 after control, because struggle evokes both kinds.
  - What sinks the form: a supportive-help coefficient ≤ 0 (CI excluding positive values) with prior achievement
    controlled. Sizes in Moroni and Dumont are **not read**, so no size band is set here.

### 3c. Against `frequency-harm`

- **Observable.** In a model of later achievement with both help quality (supportive, intrusive) and help frequency,
  prior achievement controlled: the frequency coefficient.
- **What the form predicts.** About 0. All the harm runs through the intrusive type.
- **What the rival predicts.** A negative coefficient.
- **What sinks the form.** A reliably negative frequency coefficient with quality held constant. Moroni et al. 2015's
  abstract reports this pattern: frequency negative alongside a positive supportive and a negative intrusive term.
  That favours either `frequency-harm` or `selection`, and the lagged design in 3a is what tells those two apart.
  - On the abstract alone, this signature **may already sink (F2) as the only harm route**.
  - Its size and its CI are not read.

## 4. Why PA1 (cross-sectional r(help frequency, achievement)) is not a signature for this form

Here is what the rung blocker "PA1 candidate pending review" resolves to. The blind review (K50-review) already says
most of this, and its findings carry over:
- **Construct.** The sources measure the reported frequency of help on **assigned** homework, which every child has.
  The model has help only on optional work.
  - As a count, the statistic measures optional-practice volume.
  - As a rate, it reduces to r(has a parent, score).
  - Neither is the source's construct (B-PA1-3).
- **The sign does not discriminate.** Under this form, intrusive help that is fixed to low prior level gives r < 0
  with no evocation (B-PA1-5). So a negative cross-sectional r is predicted by both the form and `selection`.
- **The sign is unstable in band.** Patall reports grades 1–6 at +.06 and direct aid at +.10. Barger's SD_ρ of .20
  implies an 80% credibility interval of about [−.33, +.19].

So PA1 can stay report-only. Whatever review it gets, it does not move this mechanism to C1. The signatures in §3 do.

**The construct gap is a finding.** For the form to be checked like for like against any survey source, the world
needs help that can occur on **assigned** work, at a per-learner rate. Until then, the 3a signature is computable in
the world only as a structural zero. It is a test of (F1), not a fitted comparison.

## 5. Conditions

| Field | Value |
|---|---|
| assessment_support | Survey-reported (child or parent) frequency and perceived quality of homework help. Standardised or IRT maths achievement. One meta-analysis pooled over ages 3–18 (Barger 2019), two overlapping syntheses (Patall 2008, Hill & Tyson 2009), and longitudinal primary samples (Moroni 2015, Dumont 2012, Silinskas 2013; abstracts only or unread). |
| performance_regime | Typical (home homework, no stakes manipulation). |
| measurement_assumptions | Self- or parent-report of help. The model counts events. Help "quality" is the child's perception in the sources and a fixed parent type in the model. |
| temporal_scope | Concurrent (PA1); one school year lagged (3a, 3c); a training trial of weeks to months (3b). |
| population_context | Ages ≈ 9–14, school maths. Sources are mostly US, Swiss, German and Finnish. The in-band evidence is thin: middle school k 2–6, grades 1–6 of mixed sign. |
| claim_support | Associational, except 3b (randomised). The form makes a causal claim (F2), and only 3b tests it causally. |

## 6. What the record would need, if this draft is accepted

- Rivals: add `frequency-harm`, or record why it is excluded.
- `discriminating_prediction` for `selection`: replace "r(help, achievement) < 0 with no harm from help" with the 3a
  lagged path. The cross-sectional sign is predicted by the form too.
- `next_step`:
  - read Silinskas et al. 2013 and Moroni et al. 2015 in full, and check the ECLS-K:2011 homework-help items;
  - horizon *now* for the reading, *weeks* for ECLS-K:2011.
- Note for C4 (not C1): a world in which help can be offered on assigned work is needed before any survey-based
  signature can be compared on magnitude.

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `parental-help` record, world.py (parent assignment l.998–1000, homework help l.1952–1955, PARENT_HELP l.555), K49
§6 and the PA1/PA2 rows and corrections, K49's notes on Patall 2008 and Hill & Tyson 2009, J2 5.3 (Dumont 2012, Moroni
2015). No model output was opened and the simulator was not run.

**Verified.**
- The form matches the code:
  - helps with probability σ(.5 h);
  - intrusive with probability σ(−.8 z(level)), fixed at entry;
  - help only on optional slots, at PARENT_HELP .5;
  - intrusive help gives ANSWER_AI and supportive help gives HINT_AI.
- The figures match the sources:
  - Patall: grades 1–6 +.06, direct aid +.10, parent-training d .11 [−.06, .27];
  - the SD_ρ .20 credibility interval of about [−.33, +.19];
  - Moroni's abstract: frequency negative, supportive positive, intrusive negative.
- Silinskas 2013 is correctly marked as not read.
- The null is stated. There are signatures against `selection` (3a), the null (3b) and the added `frequency-harm`
  (3c). Each is observable and directional, and each separates:
  - 3a: a lagged rate path of exactly 0 in the form, negative under selection;
  - 3b: a training-trial d, and its observational partner;
  - 3c: the frequency coefficient at fixed quality.
- The conditions are written. The blocker ("PA1 candidate pending review") is answered: §4 shows correctly that PA1's
  sign is predicted by both the form and `selection`, so PA1 cannot move C1.

**Verdict: PASS.** It meets C1 as drafted. Notes to carry when it is applied:
1. 3a's world-side value is a structural zero, and the sources measure help on assigned homework. The draft says so,
   and it is a finding for C4: no magnitude comparison is possible until help can occur on assigned work.
2. Read Silinskas 2013 and Moroni 2015 in full before 3a and 3c are registered. Both may already sink (F1) or (F2),
   which the draft states openly.
