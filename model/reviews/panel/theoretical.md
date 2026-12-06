# Panel note: theoretical lens on the FLOOR_FRAC / AUTOMATED / G_PRACTICE clash

Sources read: world.py (`limit`, `known`, `elements`, `fires`, `answer_kind`, `decay_to`, `lessons`,
`test_score`, `rich_score`), patterns.py (`kp_end`, `lb_year`, `v5b_patterns`, `d1_item_difficulty`,
`p5_p6_rich`), out/HISTORY.md, out/MANIFOLD.md, [PREREGISTRATION.md](../../PREREGISTRATION.md) target rows, PHASE2-QUESTIONS.md.

## Why one axis serves them all in the model: "maturity monism"
One scalar per learner and component, `frac = theta / limit`, does six jobs at once:
- the known state, `known(frac)` (accuracy), with a step at AUTOMATED;
- automation, `frac > AUTOMATED`, which sets load in `elements` and `rich_score`;
- the schema's side of the fragment contest, `frac * sc` in `fires`;
- elimination on MC traps, the reason strength in `reason`, and how far feedback corrects (`MIS_CORRECT * frac`);
- what survives disuse: `FLOOR_FRAC * peak`, applied to `theta` *and* to familiarity `fam` (`decay_to`).
G_PRACTICE raises frac, AUTOMATED lowers the bar and FLOOR_FRAC keeps frac above it, so all three
are knobs on one quantity: how far the cohort's frac sits above AUTOMATED, and for how long
("maturity"). Reading the gradients (needed move against the clash sign):
- KPb_strong, KPb_weak_e and D1_interactivity want more maturity (more expert trap answers, fewer unautomated elements);
- LB_ratio, G1_map, G1_pav, G4_skip and P5_rich_pt want less (recall collapsing after a year, weaker
  leverage from goals to outcome, more person-by-task variance from unautomated elements).
No constant moves one group without the other. In learners these readings come apart, and so do the
populations behind the targets: KPb comes from Bao & Redish (university physics conceptual items),
LB from Conway et al. 1991 (declarative course knowledge, years later), G1 from Van Yperen et al. 2014
(self-reported goals). Each candidate below cuts one of those links.

**E0 (cheap, do first).** Log a maturity index per run: the cohort mean of `known(frac)` at year end
over taught components, and the same a year later. Across the 720 runs, regress each clashing statistic on
it. If it explains ≥ 85% of each one's emulator-explained variance, monism is confirmed as the
mechanism of the clash, and the candidates below are the right kind of fix. If not, the clash runs through
something else (for example effort and goals) and the ranking changes.

## Candidates, ranked by expected value (plausibility × clashes broken ÷ cost)

**1. LB measures the wrong knowledge type (harness grain).** Conway 1991 measured declarative course
knowledge (names and concepts); `lb_year` measures maths skill components that share `theta` with KPb.
The model already has a separate item memory (FSRS stability, `facts.py`). *Breaks:* every LB clash
(KPb ×2, D1, KPa), the largest set. *Falsifiable now:* run `lb_year` on fact items after a year,
with the constants left alone. If LB reaches ≥ 2 on facts while the skill-component version stays
~1.7, the clash with KPb was a grain mismatch (as already found for SP1/LD/LE). If facts also give
< 2, LB is a genuine retention-model failure; go to 2.

**2. Storage and retrieval strength share one floor** (Bjork & Bjork's new theory of disuse; named).
FLOOR_FRAC floors both `theta` (recall) and `fam` (recognition), so lowering it to make recall
collapse also takes away recognition. *Breaks:* KPb–LB, D1–LB. *Switch (2 params):* FAM_FLOOR separate from
FLOOR_FRAC; RS_SPLIT: recall reads a retrieval strength that decays fully, while storage keeps the
floor and governs relearning savings and the end-of-course KPb state. *Data:* in platform logs,
relearning savings after long gaps should exceed first-attempt recall. With no split, savings track
first-attempt accuracy one-for-one.

**3. Omitted levers: KPb is forced through the global axis.** KPb's natural constants (SC_REF,
REFUTE, SC_MAX, TEACHER_KNOWS) are outside the 20-constant box, so the emulator can only raise expert
density by raising maturity. *Breaks:* KPb against LB, G1, G4 and P5 (8 of 15 pairs). *Falsifiable
now:* add SC_REF, REFUTE and SC_MAX at 0.5–1.5× to the next round. If the KPb–LB cosine rises above
−0.3, the clash was an artefact of the box.

**4. Accuracy threshold = automation threshold.** One AUTOMATED gates `known()` (accuracy) and
element count (load). In learners, accurate-but-slow precedes fast and load-free (Anderson; Logan),
and the point where a component automates varies by learner and component. *Breaks:* KPb–P5 and
D1–G1/LB: raise the known state without automating, which keeps rich tasks loaded and person-by-task
variance high. *Switch (2 params):* KNOWN_AT ≠ AUTO_AT, and AUTO_SD (a lognormal threshold per
learner and component). *Data:* in platform logs, per learner and skill, the accuracy plateau should
come before the RT knee, with a lag that varies. The same point for both rejects the split.

**5. Correlations from true scores against observed-score targets (attenuation).** G1 and G4 correlate
latent goals with a model test; Van Yperen correlates self-reports (reliability ~.75–.85) with noisy
grades. Shrinking a correlation is a direction no constant supplies, which fits MANIFOLD's finding that
G1_map/G1_pav load on the unreachable part. *Breaks:* part of G1/G4 against KPb (×[sealed] fixes G1_map at
most; G1_pav needs ×0.5, so this is not enough alone). *Switch (1 param):* GOAL_REL, measurement
noise on reported goals. *Falsifiable now.*

**6. NEW — Uptake bandwidth.** *Definition:* a per-learner cap on the gain a component can
consolidate per day. Attempts beyond it add only item memory, not component strength. It separates
the gain per attempt (G_PRACTICE, which KPb needs) from the leverage of goal-driven practice volume
(which G1 and G4 penalise): motivated learners hit the cap. *Breaks:* G1_map/G1_pav/G4 against KPb.
*Switch (2 params):* CAP (share of the remaining gap per day), CAP_SD. *Data:* the daily gain on a skill
(next-day first-attempt accuracy) against attempts that day should show a knee at a learner-specific
volume. Gains that keep rising linearly into the top decile of volume falsify it.

**7. NEW — Cue tethering.** *Definition:* the share of a component's strength that is reachable only
when the cues present at encoding are present again: school framing, the component announced, the
option set shown. It grows with cued, blocked practice and is paid off by uncued, everyday-framed or
interleaved retrieval. Tethered strength counts in full on MC and school-framed items and is
discounted on CR, everyday-framed and uncued items. *Breaks:* LB (recognition holds while untethered
recall decays) together with the structural KPa_diff, without lowering year-end KPb (school-framed
traps). This is the one candidate that also enters the unreachable KPa direction.
*Switch (3 params):* TETHER_GROW, TETHER_PAY, TETHER_DISC. *Data:* within learners,
across components, the MC−CR gap and the school−everyday gap should correlate positively (one latent).
A null correlation with adequate reliability falsifies it.

**8. NEW — Dwell credit.** *Definition:* the permanent floor is earned by the calendar days a
component spent above AUTOMATED, not set as a fixed share of its peak: floor = FLOOR_MAX ×
(1 − exp(−dwell / DWELL_T)). Components mastered late in a course reach a high peak (KPb) but keep
little a year later (LB). Components mastered early keep a lot. This is close to Bahrick's permastore
but per component and earned. *Breaks:* KPb–LB, D1–LB. *Switch (2 params).* *Data:* in logs with long
gaps, retention after the gap should be predicted by days at mastery, controlling for peak level.
No such incremental effect falsifies it.

**9. NEW — Resolution lock.** *Definition:* once the schema has beaten the fragment in both framings
on enough separate days, the contest is settled. The fragment is demoted for good, independent of
`theta`, so expert answers on traps no longer track maturity. *Breaks:* KPb against everything,
by moving KPb off the axis. *Risk:* it contradicts coexistence (Shtulman & Valcarcel 2012:
interference RTs persist in experts), so its prior is low. *Switch (2 params):* LOCK_WINS, LOCK_DAYS.
*Data:* Eedi misconception-tagged questions met weeks apart. The rate of falling back into the same
misconception should drop to near zero after repeated correct answers in both framings while general
accuracy still declines. A fall-back rate that keeps tracking general accuracy falsifies it.

## Not currently falsifiable (named so they are not forgotten)
- **Target-population mixing as a whole:** no single cohort produces Bao–Redish, Conway and Van
  Yperen statistics at once. This only becomes testable if each harness is run at its source
  population's maturity (KPb after a prior-year cycle; LB on adults).
- **Theta is not one dimension in learners at all** (knowledge in pieces at the component level).
  Candidates 2, 4 and 7 are its testable fragments. As a whole it has no single test.

## Recommended round
- E0 and candidates 1, 3 and 5 cost no new mechanism. Run them first: together they decide whether the
  clash is model structure or measurement and box.
- Then add 2, 4 and 7 as switches in one history-matching round: 7 parameters, each at 0 or 0.5–1.5×.
  Re-run MANIFOLD and keep a switch only if it raises effective dimension and turns a clash cosine
  above −0.3.
