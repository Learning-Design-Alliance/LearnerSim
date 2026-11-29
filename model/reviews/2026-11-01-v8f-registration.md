# v8f: value as trait + state, test effort from test importance (registration, before any seed 32–36 run)

## Stub and design
`reviews/2026-11-01-v8f-r2-design-and-stub.md` + amendment 1 (achievement share c_A, r(value, pre)
row) + amendment 2 (test-importance trait, b_V natural zero, TE1/TE3/PF2), each committed alone before the
exploration it governs. Design review (REDESIGN → r2). Disclosed: the design review's toy shaped the form.

## Change (switch V8F on the stack V8E2 + V8E4 + VALUE_UNITS + V8E5; default 0)
Value = SIG0 [√h ẑ(T) + c_S ẑ(resid(β_sv | β̄)) + c_P ẑ(P − P̄_class) + c_A ẑ(β_ach) + √(1 − h − c_S² − c_P² − c_A²) ẑ(S)];
T = w_T ẑ(β̄) + w_C C + √(1 − w_T² − w_C²) e; β_sv = β − β_ach (draw-free accuracy-only shadow); β̄, C exponential
averages at H = 42 updates (K40); S weekly AR(1), white innovations, 12-week summer step. Test-sitting effort motive =
b_V ẑ(value) + b_I m (m a fixed test-importance trait). Practice effort reads value at V8F_AV. Streams 7800–7802.

## Calibration (pooled {0, 1, 2, 3, 4, 9}, full size)
History matching r2 (33 pts: none compatible), r3 (30: 0.005%), r4 (40 pts × seeds 0–1, `out/HM-V8F-R4.md`: 11.5% of
the box compatible). Six-seed confirmation of three points (`reviews/v8e5-calc/v8fc-p{1,2,3}-*`); **P2 is the only one
with every row in band** (registered selection rule: all rows in band first): h .50, w_T .76, w_C .12, c_P .30, c_S
.20, φ_S .82, a_V .35, c_A .25, b_V .05, b_I .15 (H 42 held). Rows: EY1 .633, stability .608, C2 .509, r(P, value)
within .258, EY4 .361, VS6 .190, ach → value .097, r(SC, pre) .392, BF1 −.189, BF2 −.469, effort on value | SC .276, RE2
(explore) .051 / (self-concept file) .071, r(effort, pre) .294, r(value, pre) .285, TE1 .133, TE3 .073, PF2 .025;
self-concept rows DC1 .065, DC2 −.064 / gap .129, DC3 near .141 (≤ .150; max seed .187), far −.136, DC4 .229, DV1 .199,
BF1 −.174, BF2 −.411, RE1 .116, RE4 .532 / .605, P2-SC .222. world.py defaults reproduce P2 exactly (seed 0).
**Edges:** every constant interior to its registered range except **b_V .05, one step from its natural zero**: the
near-null rule runs the zero arm `v8f-bv0` on every counted seed and the verdict must match.
**Replication risk (disclosed):** rows near an edge with 5-seed SE: ach → value .097 (P ≈ .84 in band), BF2 (≈ .94), VS6
.190 and EY4 .361 (edge-near but tight), DC3 near .141; joint ≈ .73 under independence. Accepted; no re-test declared
(it would not raise the odds and adds seed-shopping, per the v8e6 review).

## Verdict rule (t = 0)
`score_v8f.py`: ADOPTED (calibration and no-harm only) iff every calibration row replicates pooled over 32–36, no
carried pattern is harmed (section10 as amended), and the bv0 arm gives the same verdict. Else NOT ADOPTABLE
(calibration) or NOT ADOPTED. The v8e5 configuration is the attribution null; harms it shares are inherited.
Expected: AT4 and NW-h not harmed (mindset's route through β_sv's attribution hits is kept); G3 may dilute toward −.12.

## Seeds
Read 0–31; counted 32–36 (no output exists; the job stops if any does).

## Review (reviews/2026-11-01-v8f-review.md): REJECT as drafted; changes being applied
- **B1 → go/no-go screen** on spent seeds 0–4 (v8f and the v8e5 configuration at full size, harness on, tags
  `screen-v8f`, `screen-v8e5`, against the W1b base re-run on 0–4): every V8E2-stack version raised C4S_bottom by
  .15–.16 and the base sits at .382 ± .018 (edge .41). The screen decides only whether 32–36 are spent; it is not a
  verdict and is reported as such.
- **B2, risk restated:** joint replication probability ≈ .38 (not .73): DC3 near (.141; P ≈ .66) was omitted, and the
  per-row figures ignored the calibration mean's own error. Points confirmed (six seeds each): P1 h .55, w_T .84, w_C .12,
  c_P .20, c_S .35, φ_S .90, a_V .30, c_A .30, b_V .05, b_I .20 (three rows out); P2 as registered (all in band); P3 h .55,
  w_T .80, w_C .12, c_P .25, c_S .30, φ_S .88, a_V .35, c_A .30, b_V .05, b_I .20 (ach → value .083, r(value, pre) .331 out).
- **B5, labels:** r3 (c_A) and r4 (test-importance trait) were each added after history matching showed the rows they
  fit missing; r4's lever was first located by a probe on the candidate (seeds 0–1) before K42 was commissioned, and
  K42 leaves subject value → test effort unsized. **Counterfactual verdict without r3 and r4: NOT ADOPTABLE (no
  compatible setting in HM r2).** With t = 0, adoption certifies fit to the calibration rows and no harm, nothing more.
- B3 (H 30 / 78 sensitivity arms) and B4 (the zero arm's comparison includes calibration replication): to be added to
  the job and scorer if the screen clears.
