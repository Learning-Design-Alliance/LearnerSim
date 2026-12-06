# Panel review: computational lens (bugs, arithmetic ties, statistic artifacts)

Question: is the FLOOR_FRAC / AUTOMATED / G_PRACTICE clash between KPb_strong, KPb_weak_e, LB_ratio, G1_map,
G1_pav, G4_skip, D1_interactivity and P5_rich_pt produced by code or arithmetic rather than by the model?

## 1. The eight statistics are one statistic: mean attainment (main finding)

Across the 360 history-matching runs (`history.load`), all eight correlate |r| = .72–.99 with each other and
|r| = .84–.98 with SIG_routine (mean routine test score at year end). A quadratic in LB_recall alone explains
R² = [sealed] (KPb_strong), [sealed] (KPb_weak_e), [sealed] (LB_ratio), [sealed] (G1_map), [sealed] (G4_skip), [sealed] (D1), [sealed] (G1_pav),
.66 (P5). Mapping each band through a quadratic fit on SIG_routine (base .344; runs span .12–.70):

| Statistic | In band only when SIG_routine is | Residual SD around the curve |
|---|---|---|
| KPb_strong | ≥ .55 | .030 |
| KPb_weak_e | .47–.67 | .025 |
| D1_interactivity | ≥ [sealed] | [sealed] |
| G4_skip | ≤ [sealed] | [sealed] |
| P5_rich_pt | ≤ [sealed] | [sealed] |
| LB_ratio | ≤ .28 | .087 |
| G1_map | ≤ [sealed] | [sealed] |
| G1_pav | ≤ .16 | .051 |

The intervals are disjoint. The scatter around the curve is too small to bridge the gap, so the clash is a
single inequality on attainment, not a three-way trade-off. FLOOR_FRAC, AUTOMATED and G_PRACTICE are named
because they move attainment most, not because they carry separate mechanisms. `known()` (world.py:898–900)
uses AUTOMATED both as a response threshold (test_score world.py:1806, answer_kind world.py:1440) and as the
learning/overload threshold (world.py:1053, 1064, 1858). So one constant sets the level that every one of these
harnesses reads.

The ties are model mechanisms, not shared counts. Each harness reads its own draws: KPb comes from expert share in
`density` (patterns.py:878–884), LB from mc/cr after `decay_to` (patterns.py:621–626), G1/G4 from correlations
with `post`, D1 from first-attempt difficulty and P5 from a two-way ANOVA. I found no double counting and no
reused intermediate. One arithmetic tie exists. MC p = .25 + .75(q + (1−q)·FAM_REC·fam·(1−lure)) (world.py:1807),
so LB_ratio = mc/cr falls mechanically as recall q rises, and ≥ 2 needs cr ≲ .3. Whether the source band uses
guess-uncorrected recognition is a question for the target lens (I could not check the source).

## 2. MANIFOLD.md's "20 directions / 20.3 SD outside" is uninformative (reporting artifact)

- history.py:381: `eff = sum(sv > 1)` = 20 = the number of constants. The smallest singular value is 1.2, so J
  has full column rank and "effective dimension 20" just restates the design.
- history.py:385–388: the share of ‖need‖² outside the span is .34. A random vector would give 12/32 = .375 (or
  .47 ± .14 with the same 16-statistic support). So "outside the span" is chance-level: it reflects 32 > 20.
- `need` pins passing statistics at exactly 0 (history.py:385) when they may move anywhere inside their band
  ([sealed] of perp² is on them, e.g. H1_top, P13, LF_rt). I re-solved with interval targets on the same J0. Without
  limits on the constants, the residual drops from 20.3 to **5.3 SD**, but only with log-moves of ~10. Confined to
  the 0.5–1.5× box it is **22.5 SD**. Read correctly: the move is mostly in the span but needs constants far outside
  the box, which is section 1's attainment gap again.
- history.py:418–419: "pulled apart by" ranks constants by gaₖ·gbₖ. When both gradients lie along one direction
  this always returns that direction's largest loadings. The failing gradients' first singular value is 53, next
  19.9, and the first direction loads AUTOMATED .51, G_PRACTICE .45, MC_SHARE .38, FLOOR_FRAC .36. That is why the
  same three constants appear for every pair. With that direction removed, the clashes remain for KPb–LB (−.87),
  G1_map–KPb (−[sealed]) and G4–KPb (−[sealed]), but weaken for D1–G1_map (−[sealed]) and KPb–P5 (−[sealed]).

The conclusion "not jointly reachable in this box" survives. The stated reason ("a direction the constants
lack") does not; the reason is the disjoint attainment requirements.

## 3. Bug: constructed-response tests get a 0.25 guessing floor

world.py:1808, `p = np.where(tau < -1.8, 0.25, p)`, applies to `fmt="cr"` as well as MC. Ten lines later the
confusion branch does distinguish formats (world.py:1818, `0.25 if fmt == "mc" else 0.0`), as practice does
(world.py:1191), so the floor looks unintended: a disengaged learner cannot guess a recalled answer at 25%. The experiment patched only the CR case
(`0.25 if fmt == "mc" else 0.0`); the patch consumes no random numbers. Seed 0 at N = 500, unpatched, matched the
stored wt500-base exactly. The patched run's shifts, in seed SDs:
LB_ratio 1.762 → 1.867 (+1.8; LB_recall .304 → .287), G1_pav −.403 → −.426 (−0.7, worse),
G4_skip −[sealed] → −[sealed] (−[sealed], worse), G1_map [sealed] (worse). KPb, D1 and P5 are unchanged (their harnesses don't
use test_score). Elsewhere: **P2_achievement .830 → .788, now inside .55–.80** (−3.3 SD: the floor put a shared
disengagement factor into both the maths and verbal post tests), TF_ratio [sealed] → [sealed], TG_ratio [sealed] → [sealed],
LA_diff [sealed]. The practice floor at world.py:1177 has the same issue for CR practice items; I did not test it.
The fix helps LB and P2 but does not resolve the clash: LB stays < 2 and the G1/G4 statistics move slightly away.

## Also checked, nothing found

- No module-level copies of the 20 varied constants: OVERRIDE is read at call time (world.py:1893–1907).
- No world.py model changes since the base runs (only the override refactor). Base reproduces bit-exactly.
- D1's `i*10000+it` key does not collide (≈1,000 items).
- P5's variance components are correct for a two-way design without replication (patterns.py:1205–1209).
- KPb's `density` diagonal is the mean category share.
- The cosine is invariant to per-statistic SD scaling.
- The form/lure RNG reuse (world.py:1806, same seed as form) correlates only weakly with item component
  (r ≈ −.07 to −.16).
- SL1_err and R1 use W.AUTOMATED as a harness threshold (patterns.py:545, 985), so their definition moves with the
  constant. Neither is in this clash.

## Verdict

**BUG FOUND, but it is not the cause of the clash; the clash is a single-latent artifact of the targets' joint
demands, not of the code.** Fix world.py:1808 to `0.25 if fmt == "mc" else 0.0` (and review world.py:1177),
then re-run base and history: P2_achievement and LB_ratio improve. Rewrite MANIFOLD.md's diagnosis: the
"20 directions" and "20 SD outside the span" are design artifacts. The real finding is that all eight statistics
are ~one function of mean attainment, with KPb/D1 needing it ≥ .37–.55 and LB/G1/G4/P5 needing it ≤ .16–.35. The
next step is to ask whether those bands come from populations at comparable attainment, or to add a mechanism
that separates trap-item conceptual accuracy from general recall level.
