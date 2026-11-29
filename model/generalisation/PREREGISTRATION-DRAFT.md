# Generalisation study: pre-registration (DRAFT)

**Status: draft, not registered.** Written 18 Nov 2026, while flight 2's G5 rehearsal ran and before any flight 2
result existed (step a). No flight 2 output, no half-B row and no row of either test corpus was read to write
it. It becomes the registration only when David accepts it and the open items in section 9 are closed; until then
every threshold here may change, and any change is made before any half-B or test-corpus row is read.

Decisions it rests on: (the study), (comparison set, order), (test corpora).

## 1. Question

Production never has a large dataset for the items it must serve. So: **when E3 is trained only on spent corpora,
does adding the rivals' best mechanisms make it predict better on learners and items it has never seen, and by how
much against the benchmark line?**

Two questions, reported separately and never pooled:

- **Level 1, new learners, same items:** train on algebra0607 half A, score all of half B.
- **Level 2, new learners, new items, new dataset:** train on spent corpora only, score MATHia 2019-20 Course 2 once
  (primary) and slepemapy once (secondary, far transfer).

Not claimed: that a mechanism that helps prediction is how learners learn. A gain in log loss shows a structure is
useful for prediction, not that it is true.

## 2. Training data (spent only)

algebra0607 half A, bridge06 and assist17, as already registered in `data/data-sources.json`. Nothing in this study
reads half B before flight 2's `--read` and `--read-secondaries` are committed. Nothing reads either test corpus
before the level 2 plan is committed with every configuration frozen.

## 3. Arms

| Arm | What it is | Fixed by |
|---|---|---|
| Best-LR | the benchmark line, as in flight 2 | flight 2's registered config |
| E3 | flight 2's E3 (E3-A12), unchanged | flight 2's registered config |
| Deep rival 1, deep rival 2 | the two deep rivals (from DKT, AKT, simpleKT, IEKT, LPKT) with the highest point estimate on flight 2's registered rival measure, as `--read-secondaries` prints it | rule, applied mechanically after that read; ties broken by the second registered measure, then alphabetically |
| E3+M*k*, one per mechanism | E3 with one rival mechanism added | built and frozen on spent data (section 4) |
| E3+best | the best combination of the mechanisms that passed their floor | chosen on spent data only (section 4.3) |

The mechanisms, from:

1. **cross-skill transfer:** practice on one skill moves the estimate for related skills (from the attention and
   graph rivals);
2. **forgetting between attempts:** the state decays with the time since the last attempt on that skill;
3. **attention over history:** a past attempt's weight depends on its similarity to the current item;
4. **per-attempt learning gain:** the gain from an attempt depends on its outcome and on the hints used;
5. **difficulty matching:** the gain depends on how far item difficulty is from the learner's state;
6. **fatigue:** within a sitting, accuracy falls with the position of the answer.

Each mechanism is a switch on E3 that is off by default, so with every switch off the model is E3, bit for bit. One
added parameter set per mechanism, fitted on spent data.

**First-seen items (level 2).** Each arm names its route before level 2 is opened:

- a shared skill tag (MATHia's Single-KC);
- item features (Problem Hierarchy unit and section; slepemapy's place type, map and option count);
- a cold-start default: the training-set mean difficulty.

Which arm can use which route is part of the finding. A rival that learns one parameter per item and has no route
gets the default and is reported with it.

## 4. Building on spent data (now, step a)

### 4.1 Detection floor for each mechanism

Before any real number is read, for each mechanism:

- **Planted world.** Synthetic data shaped like each training corpus: its learner counts, attempts per learner and
  gap distribution. The mechanism is planted at the smallest size of interest (4.4). E3+M*k* has to recover it:
  the log-loss gain's 95% interval excludes 0 on at least 4 of 5 seeds.
- **Null world.** The same world with the mechanism absent. E3+M*k* must not show a gain: the interval includes 0 on
  at least 4 of 5 seeds.
- **Slopes and strata.** Wherever the statistic is a slope across time or sittings, each stratum (learner cohort and
  term) gets its own slope, and the floor world lets the slope vary by stratum.

A mechanism that fails either check is dropped and reported as "not detectable at this size". It is not reported as
a null.

### 4.2 Controls

- **Matched controls, deranged.** Each mechanism has a control of the same size and form: the same parameter count,
  fed a deranged input. For forgetting, the gaps are deranged within each learner. For cross-skill transfer, the skill
  graph is deranged within its own family. For attention, the similarity matrix is deranged within each skill.
- **Size check.** The control must move predictions by at least as much as the treatment does, measured as the mean
  absolute change in predicted probability. `shared/controls.py` asserts this.
- **Permutation unit.** Permutation is by learner, the unit the data comes in. Rows are never shuffled.
- **Null centre.** A null not centred near 0 on public data is reported and stops that mechanism's reading.

### 4.3 Choosing E3+best

A greedy forward search on spent data only, scored by learner-clustered 5-fold cross-validation across the three
training corpora:

- At each step, add the passing mechanism with the largest mean log-loss gain.
- Stop when the gain from adding another is under the smallest size of interest.

The resulting configuration is frozen and its hash committed before level 1. Level 1's result changes nothing in
level 2.

### 4.4 Smallest size of interest

**0.005 nats per response** in mean log loss, against E3. This is a proposal: see section 9, item 1.

## 5. Positivity, before fitting

Each mechanism can only be tested if the data holds the cases it acts on. If a check fails, that mechanism's
contrast reads "unanswerable" on that corpus, not "null".

- **Forgetting:** at least 10% of attempts come after a gap of a day or more since the last attempt on the same
  skill. Checked on the training corpora now, and on each test corpus from its gap field alone (timestamps only),
  as part of that corpus's opening plan.
- **Cross-skill transfer:** at least 20% of first attempts at a skill come after practice on a related skill.
- **Fatigue:** at least 30% of sittings run to 20 or more answers.
  - On MATHia this uses Session Id.
  - slepemapy has no sessions field. A session there is a run with no gap over 30 minutes, derived from `inserted`.
    That boundary is inferred, and is stated as inferred.
- **Attention and difficulty matching:** at least 50 learners with 50 or more attempts each.

## 6. Endpoints

### 6.1 Primary (level 2, MATHia Course 2)

- **Measure:** the per-learner mean log-loss difference, E3+best minus E3, on every scored response in MATHia
  2019-20 Course 2 (ds4841 + ds4843).
- **Uncertainty:** a learner-clustered bootstrap (10,000 resamples) gives a 95% interval.
- **Prespecified prediction:** E3+best predicts better than E3. The interval lies wholly below −0.005 nats.
- **Disconfirming result:** the interval includes −0.005 or anything above it.
  - If the interval lies wholly above 0, the rivals' mechanisms make E3 *worse* on unseen items.
  - Either outcome is reported as the result.
- **Direction check:** the contrast is signed. The verdict is computed from the signed difference and its interval,
  never from an absolute value.

Verdict strings, fixed now:

- `GENERALISES: rival mechanisms improve E3 on an unseen corpus`
- `NO GAIN: rival mechanisms do not improve E3 on an unseen corpus`
- `HARMS: rival mechanisms make E3 worse on an unseen corpus`
- `UNANSWERABLE: <reason>`

### 6.2 Secondary (reported, not verdicts)

1. The same contrast on slepemapy (far transfer).
2. Each E3+M*k* against E3, on each test corpus.
3. Each arm against Best-LR, the benchmark line, with AUC and log loss.
4. The two deep rivals against E3 and against E3+best.
5. Level 1: the same contrasts on all of half B. They are reported beside, never pooled with, level 2.
6. First-seen items only, and items seen in training only, as split by each arm's item route.
7. The drop from training cross-validation to the test corpus, for each arm.

### 6.3 Ceiling

Each test corpus's own reliability is reported beside the scores: a split-half correlation of learner accuracy
within a skill. No accuracy number is printed without it.

## 7. Order and access

1. **Now:** this draft, then the mechanisms built and floor-checked on spent data, then the E3+best configuration
   frozen. No half-B or test-corpus row is read.
2. **After flight 2's `--read` and `--read-secondaries` are committed:**
   - apply the deep-rival rule;
   - reserve MATHia and slepemapy in `holdout.yaml`. placed this reservation right after `--write-manifest`;
     it is deferred until after the read so as not to touch flight 2's fit-code pins, and the change goes in the
     next decision.
3. **Level 1:**
   - its plan is committed first;
   - half B is reopened under flight 2's access rules;
   - training is on half A and scoring on all of half B.
4. **Level 2:**
   - its opening plan is committed, with every configuration hash and each arm's item route;
   - each test corpus is opened once;
   - the positivity checks run, then the scoring, once;
   - raw rows stay in the working copy, and only aggregates are committed.

**Compute.** Before any job of more than an hour, the placement table required by `-
LESSONS.md` section 11 is committed, giving each job's measured time and peak memory per device.

## 8. What this design cannot show

- With about 150 learners on MATHia Course 2, small effects may be undetectable. The power check (section 9) states
  the detectable size before registration.
- MATHia shares a tutor lineage with the training corpora, so it tests near transfer only. slepemapy is far
  transfer, but it chooses items adaptively and pulls accuracy towards about 75%, which compresses log-loss
  differences.
- A gain on prediction is not evidence that a mechanism is the true one.

## 9. Open before registration

1. **Smallest size of interest:** 0.005 nats is proposed. David to confirm, or set another value.
2. **Carnegie Learning's terms** for ds4841/4843/4844/4845/4855: unread. OPEN.
3. **KC-name overlap** between MATHia and the spent corpora: to be counted from KC names only, no outcome rows.
   OPEN.
4. **Course 2 headers** (ds4841, ds4843): unverified, inferred from ds4845's. To be read, header line only. OPEN.
5. **Power check** at about 150 full-year learners: the planted-effect floor on a world shaped like Course 2, from
   its metadata. This states the smallest detectable gain. If that exceeds 0.005 nats, the primary is either
   re-scoped to the unit sets (ds4844/4845/4855, 500 learners each) or registered with the larger size, and David
   decides which. OPEN.
6. **Do the Course 2 samples share learners?** Unverified. If they do, learners are de-duplicated before scoring.
   OPEN.
7. **Reserving the corpora in `holdout.yaml`:** after flight 2's reads (section 7). OPEN.
8. **Junyi ds1198 and KDD Cup 2008-09:** each needs David's sign-in. They are not part of this design unless he
   adds them.
