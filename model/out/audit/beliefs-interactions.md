# Beliefs: interactions with the other areas (4 Nov 2026; for out/AUDIT-INTERACTIONS.md)

Source: out/audit/beliefs.md (sections 1.3 and 5), from a trace on spent seeds 0–3 at N 500 (exploration; the script is
in the beliefs lead's working copy, to be committed as `traces/beliefs_far_contrast.py`). Nothing was changed in the model.

## 1. Statistics SC10 would move

SC10 stage A (a directed comparison map W in place of `FAMILY`, plus ψ's groups) changes β, and everything that reads β.

| Statistic | Why it moves | Direction expected |
|---|---|---|
| DC1–DC4, DV1, P2-SC (`explore_selfconcept`) | the map and ψ define them | re-defined; DC4 down (ψ off the old pairs) |
| BF1, BF2 | λ unchanged, but the contrast enters the own-standing weight (row sum S) | small; guard |
| RE1–RE4, r(SC, pre) | about half of β's matching path on tests is the reverse route (isolation arm .49 → .25) | guard; may need σ, τ refit |
| v8f's 14 value rows, TE1/TE3, AT4 | value reads β through T (β − f_bach averaged), c_S and c_A z(f_bach); f_bach carries the contrast | re-check; c_A carries W into value's cross-domain structure |
| AT rows, quitting, helplessness | attribution's cue is sigmoid(β); quitting reads β (V8E5_QS .17) | small, domain-specific |
| P2_achievement (maths–verbal test r) | the reverse route raises domain-specific accuracy where β is high; a contrast in β adds domain-specific effort | slightly down, if anything |
| DC far rows on tests | carried by the reverse route on the r5 stack, not by A | any change to β's downstream routes moves them |

Stage B (perceived performance from graded events) would also move every row that reads practice accuracy as
self-concept's input, and needs the teacher-grade object first (K52), which touches value (grade stakes) and effort.

## 2. Shared mechanisms

**Coupling (general factor) and memory (failure shrink) drive the DC rows through self-concept's input.**
- Practice accuracy correlates .86–.89 across domains in every arm traced (GENERAL-FACTOR-TRACE; this trace), above the
  model's own tests (.79–.83) and above the latent age-10 test correlations it should sit below (Guo et al. 2018
  plausible values .770–.854; the model's latent level .955, DC3-NEAR-TRACE).
- Because the input is that general, the own − far difference self-concept compares correlates only .46–.51 with the
  test difference. So the formation contrast is close to invisible on tests (positive far ratio on tests with the reverse
  route frozen), and the other tests leak own accuracy into the cross paths (+.15 to +.30).
- **Coupling** (M, L, mutualism, the shared learner factor `general` / k_tilde): any change that lowers the cross-domain
  generality of practice accuracy raises the test-visibility of the self-concept contrast. Expect the DC far rows on tests
  to move toward negative and DC3 near to fall. Re-read DC1–DC4 after any coupling change.
- **Memory** (SP_FAIL, failure shrink): SP_FAIL = 1 lowered the test r .82 → .70 but left practice-accuracy r at .86–.88
  and DC3 near on tests *rose* (pre-escalation review). So memory changes move the test side of the DC regression, not
  self-concept's input. A memory change can move DC3 near on tests with no change in self-concept's structure. Re-read
  the DC rows after any memory change, and do not read the move as evidence about beliefs.
- **Ordering advice:** SC10's stage A rule-8 arithmetic depends on the input's generality. If coupling or memory changes
  that generality, run them first and redo SC10's rule 8 after; if they do not, SC10 stage A is independent of them.

**Value decoupling (v8f r5).**
- β enters value three ways (T, c_S, c_A); the c_A route carries the dimensional contrast into value.
- The reverse route that carries the DC far rows on tests runs through value (T, c_S) and through quitting and the
  attribution cue. So v8f's settings move the DC rows (b_V .05 → 0 moved DC3 near .146 → .154), as already recorded.
- David's r5 options: option 1 (SC rows report-only) lets r5 be judged before SC10; option 2 makes r5 wait for SC10, and
  then needs its value rows recalibrated after SC10; option 3 is incompatible with SC10 (beliefs.md §5).

**Chunking:** no direct coupling found. Practice accuracy on composite items feeds week_correct, so a chunking change
that moves composite accuracy moves self-concept's input; small, not traced.

## 3. One correction for the orchestrator's merge

Section 8 of out/EQUATION-AUDIT.md says "effort reads self-concept (V8E2_AS .4/SD under the value stack)". On the r5
stack V8E4 removes self-concept from effort (`v8e2_motive`, world.py 1279–1280). β's live roles there are value,
the attribution cue and quitting. And a working note not in this repository line 88's "beta ≈ 90% accuracy" is the base model: on the r5 stack the
achievement shadow is about 15% of β's variance.
