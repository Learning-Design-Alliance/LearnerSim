# Panel review: mathematical lens — the FLOOR_FRAC / AUTOMATED / G_PRACTICE clash

Probe: history.py's emulators, run in-process (rounds 1–2, 32 trusted statistics, seed-SD units, log constants).
No files in out/ written.

## 1. The constraint: three constants, one knob

Restricted to {FLOOR_FRAC, AUTOMATED, G_PRACTICE}, the Jacobian of the nine clashing statistics (region mean)
has singular values **48.9, 4.4, 1.4**: rank one. Its direction is (−0.63, +0.58, −0.52) in (log F, log A, log G),
i.e. the single index

    s = log G_PRACTICE + log FLOOR_FRAC − log AUTOMATED   ("headroom above the automation threshold").

Share of each statistic's 3-constant gradient that lies on s: G1_map, G1_pav, G4_skip [sealed]; KPb_strong, KPb_weak_e,
D1_interactivity [sealed]; LB_ratio [sealed]; KPa_diff [sealed]; P5_rich_pt [sealed]. Over all 32 statistics, s carries ≥ [sealed] for [sealed]
The three constants are one parameter to these statistics, so the "clash" is two statistics asking for opposite
signs of ds. At the least-bad point: KPb_weak_e, LB_ratio, G1_map, G1_pav, G4_skip, P5_rich_pt want s down;
KPa_diff wants s up; region-averaged, KPb wants s up (base .32 vs .55–.75) and LB_ratio wants it down.

**Why one channel.** Every route in world.py reads knowledge as frac = θ/L compared with AUTOMATED:
`known(frac) = σ(KN_K (frac − AUTOMATED))` (every short item, test_score, answer_kind → KPb, LA, LB, post → G1, G4);
`frac > AUTOMATED` counts elements (elements(), rich_score() → D1, P5) and gates careless and peer explanation.
With KN_K = 12 the known-state is close to a step, so these statistics are moments of the fraction of
learner × component cells with frac/AUTOMATED > 1 (the step is nearly scale-invariant in frac/AUTOMATED).
G_PRACTICE scales peak frac; FLOOR_FRAC sets frac after disuse (`floor = max(θ0, FLOOR_FRAC·peak)`); AUTOMATED
divides. All three move log(frac/AUTOMATED) by a constant, at every time and for every learner alike.

**Why the needed move is not in the span.** The statistics need *different* parts of the distribution of
frac/AUTOMATED: KPb its level at end of year on trap components; LB_ratio its level a year after use stops, in
recall but not recognition; G1/G4 its *slope* (how strongly practice volume moves post); P5 its spread across
components within a person; KPa_diff its dependence on framing. The current forms let constants shift only the
level, by the same amount everywhere: (a) one threshold for response, load and behaviour; (b) one floor and one
half-life for in-school retention and a year of disuse, and the same FLOOR_FRAC for θ and fam; (c) a fixed
threshold slope (KN_K, and A·KN_K changes with A, a second tie); (d) framing enters trap firing only as
frac·sc, a product that grows only with frac. Each is a missing direction, not a wrong number.

Two linear-algebra caveats on MANIFOLD.md. (i) "Effective dimension 20" is full column rank (20 constants;
smallest singular value 1.2–1.3 > the cut of 1), so 12 of 32 dimensions are unreachable by counting alone; the
20.3 SD "outside" is the projection on that left null space. (ii) The "reachable" 28.1 SD is not reachable in
the box: its minimum-norm log move at the least-bad point is 5.6 log units (ARG +4.6 ≈ ×100, SOC_SD −2.2), the box
is ±0.4. Report a box-constrained residual (bounded least squares on the linearised move) beside the span split.
D1_interactivity's tiny seed SD ([sealed]) gives it a 39-SD-per-log-unit row; it dominates cosines and norms.

## 2. Structures that add the missing direction (one switch each)

**S1. Retrieval strength separate from storage (two time scales; Bjork's new theory of disuse).**
Per component, r[i,k] ∈ (0,1]: set to 1 by any practice, lesson or retrieval of k; while unused,
r = (1 + t/RS_HALF)^−1 with RS_HALF ≈ 30–90 days. Recall uses access, recognition does not:
`known(r·frac)` and the logistic term `ability(θ) + RS_W·log r` in test_score/answer_kind for CR;
MC keeps `fam` (its own floor, FAM_FLOOR, split from FLOOR_FRAC). Params: RS_HALF, RS_W (FAM_FLOOR optional).
Decouples KPb vs LB_ratio: KPb is measured in school where review keeps r ≈ 1; LB's year of disuse drives r → small
for CR only, so LB_ratio rises with no change in s. Risks to watch: P13_summer_loss (84 days), LA_diff.
Evidence it works: RS_HALF's column in the 9 × 4 sub-Jacobian has cosine < .5 with s; LB_ratio's perpendicular
part shrinks and KPb–LB cosine moves from −.97 toward 0.

**S2. Split the threshold by role.** AUTOMATED → AUTO_KNOW (known-state) and AUTO_LOAD (element counts in
elements() and rich_score(), carelessness). One parameter. Decouples P5_rich_pt and D1_interactivity from
KPb/LB/G1: P5 wants a higher load threshold (its row loads +9.9 on AUTOMATED vs −4.8/−6.0 on F/G — the second
singular value, [sealed], is mostly this), while KPb wants a lower response threshold. Evidence: P5_rich_pt's
perpendicular part (+3.4) and the KPb–P5 cosine (−.86) shrink; the sub-Jacobian's second singular value grows.

**S3. Free the slope of the known-state link (heterogeneous thresholds).** Reparametrise
`known = σ((frac/AUTO_ik − 1)/T)` with AUTO_ik = AUTOMATED·exp(AUTO_SD·z_ik), z_ik ~ N(0,1) drawn once
(a continuous latent-class mixture over learners × components). Params: T (replaces KN_K·AUTOMATED), AUTO_SD.
The mean of s fixes the share known (KPb level); AUTO_SD and T set d(known)/d(frac), the gain from practice
volume to post, which is what G1_map, G1_pav and G4_skip measure (all too strong: [sealed], −[sealed], −[sealed]). A wider
mixture weakens them with the share known unchanged. It also raises within-person, between-component
variance (P5_rich_pt up). Cheapest first check: add KN_K to the history-match constants; it is fixed at 12 now.
Evidence: G1/G4 gradients acquire a component orthogonal to s; G1_map–KPb cosine (−[sealed]) moves toward [sealed]

**S4. Framing-specific known state (classical context variable).** In answer_kind/attempt on trap items,
`known(frac·c_ctx)` with c_school = 1, c_every = KN_EVERY < 1 (transfer distance acts on the known state, not only
through the fragment's priority). One parameter. KPa_diff (acc_school − acc_everyday, base .04 vs .20–.45) then
grows with 1 − KN_EVERY instead of with frac, decoupling it from the s-down group; school-framed statistics
(LB, G1, G4) are untouched. KPa_diff carries +8.6 SD of the unreachable part. No classical bound is violated,
so no quantum-like model is needed here.

Order: S3's KN_K check (no code), then S1 (largest clash, KPb vs LB), S2, S4. Screen each as a switch with its
parameters added to a round; it earns a registration only if (i) the 9 × (3 + new) sub-Jacobian gains a singular
value ≥ 5 SD per log unit, (ii) the perpendicular norm (20.3) and the box-constrained residual both fall, and
(iii) passing statistics stay compatible (share of box ≥ the round-2 0.61%).
