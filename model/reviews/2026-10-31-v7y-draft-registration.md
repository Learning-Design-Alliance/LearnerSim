# v7y: help beyond friends (draft, before any run)

**Pre-check outcome, stated first.** Under the registered M4 nomination harness, v7y has **no counted test**. Every K17 statistic is one of four kinds:
- implied by the source-fixed friendship reciprocity plus the one calibration;
- set by the harness: the share rule names nearly every candidate, and never more than 7;
- instrument-dependent (share against count rule);
- already passed by the null.

This draft therefore registers v7y as a **diagnostic run**: registered predictions that test the diagnosis, a no-harm panel, and no adoption claim. The reviewer is asked to block this framing if any statistic below is in fact open.

## Problem
- **M4 is "absent, out of reach"** (0/9 base seeds; `STATUS.md`). `M4_downhill` is in doubt.
- **Nomination harness on the full-size null** (`patterns.m4_nominations`, seed 0, N = 1,500; N = 500 values from PREREGISTRATION "M4 nomination harness" in brackets): q_fit .1343 (the value to freeze as `M4_Q`); reciprocity .620 [.676] against .30–.60 (source 43.5–49.1%); count-matched friend null .643 [.696]; named SD 1.08 [1.19] (source 2.73); naming nobody .038 [.056] (source .185–.219).
- **Reciprocity sits on its candidate-set null**, so it is a check (target corrections, item 4).
- **New: the model's friend nominations are almost never returned.**
  - Before the union (`world.py:759`) the class-averaged arc reciprocity is .104 [.090]; mutual nominations are 5.6% of friend pairs (161 of about 2,900).
  - Source friendship: 62.4–64.8% (van Rijsewijk et al. 2020, Table 2; K17 1.1).
  - The model's friendship is reciprocal only through `tie |= tie.T`.

## Cause
- **Friends** (`build`, `world.py:750–763`):
  - each learner nominates Poisson(N_FRIENDS/2 · e^(s − SOC_SD²/2)) classmates by level similarity (out-degree 2.03, SD 2.21; 24.7% name none);
  - `friends` is the union of these (degree 3.85; 2.9% none), capped at F_MAX.
- **Routing** (`attempt`, `world.py:1146–1181`): a peer with probability PEER_SHARE; a union friend drawn with weight exp(HELP_SEL · θ/L); with no friends, the teacher. Year-2 events go to `help_edges`.
- **Predicted directions under v7y:** reciprocity falls to the composition value (A2); non-friend arcs go from 0 to the calibrated share; in-degree concentrates on competent learners; named SD, the zero share and the share of friend pairs carrying help barely move (A1, A3).

## Sources and design match
- **Sources.** K17 §1.1 (van Rijsewijk et al. 2020, FULL: strata, reciprocity by stratum, pair shares, degree SDs); K16 §1.1–1.3 (outdegree, zeros, reciprocity); K17 §2.2 (Ryan, Patrick & Shim 2005: the 22/65/13 mix); K17 §1.4 (Araya & Gormaz 2021: "two or three" tutors); K17 §1.2 (Shin 2023: in-degree direction only).
- **Match.** Within-class help; strata are friendship in either direction, as in Tables 3–4; stratum and pair counts are pooled ("summed over classrooms"); overall reciprocity is per class, then averaged (Table 2 footnote).
- **Mismatches (disclosed).**
  - General help, recalled ("helps you with problems"), against practice-help events over four taught domains scored by a share threshold.
  - Age 12.7 against about 10.
  - Broader source friendship (5.1 named, density 25%) against the model's union degree 3.85.
  - No same-sex selection (83–86% of help in the source): the model has no sex.
  - The direction of a one-sided friendship relative to the help arc is unreported (K17, Unverified), so only the pooled one-sided stratum is compared.

## Change (three switches, default 0; all off reproduces the model exactly)
1. **`HB_DIRECTED`: own nominations, with reciprocity fixed from the source.**
   - The pre-union nominations are kept as `w.fnom` (no draws).
   - Each one-sided union pair becomes mutual with probability p_up = (μ* − μ0)/(1 − μ0): μ* = F_RECIP/(2 − F_RECIP), with F_RECIP = .63 (source 62.4–64.8%), and μ0 is the world's mutual share. Stream seed + 7740.
   - Seed 0 gives p_up .428, own out-degree 2.80, and 9.3% with no own nomination.
   - **`w.friends` (the union) is unchanged**, so belonging, friends' value pull and every other reader stay identical.
   - Peer asks go to `fnom`; an empty set goes to the teacher.
   - Without reciprocation, part 1 is degenerate: the candidate-set null reciprocity is .087.
2. **`HB_KNOW`: "who knows" ties.**
   - Each learner draws KNOW_K = 2 classmates they did not nominate, with weight exp(REP_BETA · z_j) (REP_BETA = 0.5, the middle of K17's .25–.8). Stream seed + 7741.
   - z_j is the class-standardised initial maths level (θ/L over maths components at build).
   - A peer ask goes to the know set with probability P_OUT (stream seed + 7743), otherwise to `fnom`.
3. **`HB_AVOID`: help-avoidance types.**
   - Avoidant, appropriate and dependent learners, in shares .22, .65 and .13 (stream seed + 7742).
   - Multiplier m = 0.1, 1 and 2.5 on PEER_SHARE (the 2.5 cap keeps PEER_SHARE · m ≤ 1). The rest of each ask goes to the teacher.
   - **Removed from the tested change by A3**: run as a reported arm only.

**Exact restatement.**
- The HELP_SEL weighted draw becomes one function, `pick_helper(w, ai, ak, cand)`, which both routes call.
- The `to_peer` draw keeps its count (n uniforms against PEER_SHARE · m). The pick uniforms change count once routing differs, so arms are paired by seed, not draw by draw (disclosed).
- `checks.py`:
  - switches off reproduce the N = 500 seed-0 reference exactly;
  - lemma: the union is identical under `HB_DIRECTED`, and `fnom`'s class reciprocity is within .02 of .63;
  - the strata classifier is checked on a hand-built graph.
- The exploration below recomputed nominations outside `m4_nominations` and matched its reciprocity exactly. Its in-process run reproduced the base file's M4 statistics exactly (density .151, reciprocity .942, 5,436 ties).

## New harness statistics (every run, base included; `M4_Q` frozen at .1343)
An arc is (helper, asker) in the year-2 nominations. Its **stratum** is read from `fnom` (base: pre-union): **mutual** (both nominated), **one-sided** (exactly one), **none**. "Pooled" means summed over classes.

| Statistic | Definition |
|---|---|
| `M4N_frecip` | Share of `fnom` arcs returned, per class, averaged |
| `M4N_s_{mut,one,none}` | Share of help arcs in each stratum (pooled) |
| `M4N_r_{mut,one,none}` | Share of that stratum's help arcs whose reverse exists (pooled) |
| `M4N_mut_any`, `M4N_mut_both` | Unordered mutual pairs with a help arc in at least one direction, and in both (pooled) |
| `M4N_null_cand` | As `M4N_null_reciprocity`, drawn from the asker's own candidate set (`fnom` ∪ know ties; base: the union) |
| `M4N_in_sd`, `M4N_out_sd`, `M4N_inout` | Per-class SD of in-degree and of out-degree, averaged; and in/out |
| `M4N_never` | Share never named |
| `M4N_skew_mean`, `M4N_skew_pos` | Per-class skewness of named count: mean, and share of classes > 0 |
| `M4N_r_in_z` | Correlation of in-degree with class-standardised end-of-year maths level |
| `M4N_teacher_share` | Share of asks answered by the teacher (new counters; no draws) |

## Null and pre-checks (seed 0, N = 1,500; exploration of the null only; no v7y code exists)
| Statistic | Band (source) | Null | v7y expected (A1–A4) | Status |
|---|---|---|---|---|
| Reciprocity (HN1) | .30–.60 (.435–.491) | .620 | .36–.52 | **check**: composition (A2) |
| Reciprocity − `null_cand` (HN8) | > 0 (RSiena help reciprocity .30) | −.023 | −.06 to +.04 | prediction: v7y has no return-help rule |
| `frecip` | .62–.65 (2020 Table 2) | .104 | .63 | construction (fixed) |
| `s_none` | .09–.13 (.109–.111) | 0 | .11 | **calibration** |
| `s_mut` / `s_one` | .55–.70 / .15–.30 | .052 / .948 | .50–.60 / .28–.38 | implied by F_RECIP (A2) |
| `r_mut` | .55–.70 (.61–.64) | .642 (raw mutual, 5% of arcs) | .65–.85 | ≈ naming probability p (A1) |
| `r_one` / `r_none` | .10–.30 / ≤ .15 | .615 / — | .00–.08 / .00–.05 | implied by calibration and KNOW_K (A2) |
| `mut_any` / `mut_both` (HN6) | .60–.75 / .25–.35 | .886 / .391 (reciprocated pairs); .814 / .385 (raw) | .85–.96 / .45–.65 | fails under both rules (A1, A4) |
| Named SD (HN4) | 2.2–3.2 | 1.08 | 0.9–1.3 | harness cap (A1) |
| Naming nobody (HN4) | .15–.25 | .038 | .02–.06 (.03–.08 with avoidance) | instrument-dependent (A3, A4) |
| Skew mean / positive (HN5a) | ≈ 1 / ≥ .90 | −.18 / .30 | ≈ .2 / ≈ .7 | instrument-dependent (A4) |
| In/out SD ratio (HN5b) | .50–.80 (.59–.60) | 1.91 (1.95 / 1.02) | ≥ 1.4 | harness caps out-SD (A1) |
| `never` (HN5b) | .05–.15 (.081–.100) | .131 | .06–.14 | null passes: side effect |
| `r_in_z` (HN7) | > 0 | .30 | > 0 | null passes: side effect |

**A1. Saturation, in the harness's metric.**
- Year-2 peer events: median 63 per learner (10th percentile 6), 11 per helper–asker pair.
- A candidate is named when it gave a share of at least .134. Named count by union size 1, 2, 3, 4, 6, 8: 0.99, 1.91, 2.71, 3.01, 3.16, 2.77. So nearly every candidate is named up to about 3, never more than ⌊1/q⌋ = 7 (source maximum 14).
- Applying these naming fractions to v7y's own sets (mean 2.80, SD 2.27, skew 1.82) predicts:
  - named SD 1.0–1.2 whatever the candidate set;
  - in/out ratio above 1.4: in-degree SD is already 1.95, and REP_BETA concentrates it further;
  - mutual pairs carrying help: any .94, both .58 (independence approximation).
- Under independence, r_mut equals p, and smaller sets raise p.

**A2. Is reciprocity implied by calibrating P_OUT on `s_none`? Yes, jointly with F_RECIP and A1.**
- R = s_mut·r_mut + s_one·r_one + s_none·r_none, where:
  - s_none = .11 (fitted);
  - s_mut ≈ F_RECIP · (1 − s_none) ≈ .56 (fixed);
  - r_one ≈ 2νκ/(1 + νκ) ≈ .03, with κ = P(asker in the helper's know set) ≈ KNOW_K/22 × its competence weight ≈ .09–.15, and ν = the share of know ties named, which the calibration sets (≈ .11 · 2.47 / 2 ≈ .14).
- So R ≈ .56 r_mut + .01: .40–.48 for r_mut .72–.85, inside the source's 43.5–49.1% by construction.
- Random names from the reciprocated own sets give .469 before any know ties are added.
- **So M4N reciprocity stays a check** under the item-4 rule (within two between-seed SDs of `null_cand`). A pass shows the candidate set is now sourced, not that the help rule is right.

**A3. Avoidance cannot be tested on M4.**
- Zeros are learners with no peer event. Thinning the null's events predicts zeros of .028 for the mix at m = .1 (.015 at m = .3), and .040 for Gamma shape 1.2 (.032 for 1.5).
- The share rule ignores volume: with the mix, named SD is 1.16 (at q = .125).
- K17's mix rates (§2.2) and Gamma shape 1.2 (§2.1) were derived from HN4's own mean, SD and zeros, so HN4 cannot test them. At m → 0, zeros would equal the fixed 22%: built in.

**A4. Instrument dependence.** The same null events re-scored by a count rule (j named at ≥ c = 7 events; c set for 2.47 named):

| Statistic | Count rule |
|---|---|
| Zeros | .173 (in band) |
| Skew; classes positive | .32; 80% |
| Named SD | 1.79 |
| In/out ratio | 1.05 |
| Reciprocity | .567 |
| HN6 any / both | .91 / .37 |

- **Zeros and skew change verdict with the instrument**, so they test no mechanism until a harness review picks the rule. Under the count rule the "6% name nobody" gap that motivated part 3 disappears in the null.
- SD, in/out and HN6 fail under both rules.

## Calibration (seed 0, N = 1,500; fitted, not tested)
- **P_OUT only**, on `M4N_s_none` = .11 ± .02 (source 10.9–11.1%).
  - Procedure: bisection over [.01, .50], at most 8 runs, HB_AVOID off.
  - Bracketing by algebra: the 9.3% with no own nomination route every peer ask to know ties, so s_none is about .07 at P_OUT = .01. Know ties cross q at P_OUT/2 ≳ .13, giving about .4 at .50. The crossing is steep, so the tolerance may be unreachable.
- **Fixed:** F_RECIP .63; KNOW_K 2 (two or three tutors, K17 1.4; bound 1–2); REP_BETA 0.5 (bound .25–.8); the type shares and m (A3); q = .1343 (the instrument, frozen at base).
- **Bounds.** P_OUT ≤ .50: more would put most peer help outside friendship, against the source's 89% inside it. A `checks.py` lemma requires p_up ∈ [0, 1].
- **Failure rule.** If no P_OUT gives .09–.13, v7y is not run. The record states that the share rule makes the non-friend share discontinuous, and the harness review comes next.

## Tests (seeds 1–4, N = 1,500; base re-run on seeds 1–4 with the same harness version)
- **Counted tests of v7y: none** (the reasons are in the table).
- **Registered predictions**, testing the diagnosis, not v7y. Each holds if its mean over seeds 1–4 lies in its interval from the table. The 10 rows: reciprocity, HN8, `s_mut`, `s_one`, `r_mut`, `r_one`, `mut_any`, `mut_both`, named SD, in/out.
  - A miss on `mut_any`, named SD or in/out falsifies saturation (A1).
  - A miss on reciprocity, `s_mut` or `r_one` falsifies the composition account (A2).
- **Checks:** `frecip` .62–.65; `s_none` .09–.13 on the test seeds; the base fails `mut_any` and in/out on seeds 1–4.
- **Verdict string:**
  `v7y: DIAGNOSTIC (no counted test) | P_OUT=<fit> | predictions held k/10 (A1 a/5, A2 b/5) | harm: <IDs|none> | adoption: not decided by M4`

## No-harm and side effects (seeds 0–4, paired with `patterns-v7k-ee-base-seed{0..4}`)
- **Carried IDs (15; `STATUS.md`):** H1, P13, TF, AT3, AT4, EE1, IL3, KP-g, TG, TK, B2r, LF, N1, P3, S1.
- **Harm:** a pattern passing on ≤ 2 of 5 seeds. An edge-sitting pattern is harmed by a paired shift of more than two base SDs toward its edge.
- **Route to harm.** Help now reaches competent non-friends and the teacher more often, which moves `help_given` (belonging), EXPLAIN_GAIN, ANSWER_AI and MIS_PASS.
- **Side-effect panel (reported limits):** P2_achievement within ±.05 of the base; `M4N_never` .05–.15; `M4N_r_in_z` > 0; `M4N_teacher_share` reported.
- **Excluded:** M1, M2, M3, EE2, SP1, LD, LE, P6, P9, C4m; KPa_diff, T1_pass_share, M4_downhill.
- **M4 is counted once**, from its latest statistics; the `M4N_*` statistics belong to it.

## Reported, not counted
- **Further arms on seeds 1–4:** v7y with HB_AVOID; REP_BETA at .25 and at .8; KNOW_K = 1.
- **`s_one` and `r_one` split by direction**, which the source does not report.
- **Answer share (`ANSWER_AI`) in non-friend against friend help.** K17 1.3 (abstract only) links asking non-friends with expedient help. The model's explain rule (competent helpers explain) predicts the opposite. Design mismatch: the source measures the asker's orientation.
- **Every pattern's pass count, and the total**, against the base.

## Failure, and what happens then
- **Calibration fails:** no run; the harness review comes first.
- **Predictions hold (expected).** M4 reciprocity is then reproduced by source-fixed friendship reciprocity, as a check. `fnom` with F_RECIP becomes a precondition for any directed routing. Next:
  - (a) a **harness review**: the share or count instrument, and the cap of 7;
  - (b) a registration of **selective help ties**: help that concentrates on a few partners and persists or is returned (the source's mutual-friend premium η .92; help reciprocity .30; Jaccard .36–.39). Its counted tests would be `mut_any` and `mut_both` (null .886 / .391), which nothing in v7y reaches.
- **Predictions miss:** the diagnosis named by the miss is wrong. It is recorded, and the null re-read before any design.
- **Harm:** recorded with its route. Adoption is not decided here in any case.

## Known caveats
- **z is noiseless and maths-only**, so selection is sharper than reputation, while help covers four domains.
- **The N = 500 values in PREREGISTRATION differ** (reciprocity .676 against .620; q .125 against .134). Only full-size values are used here.
- **The exploration script** (`null_v7y.py`) captures the pre-union nominations with a line tracer and wraps `m4_nominations`. It ran from the working copy and is to be committed as `explore_m4_null.py` with the implementation. No `out/` file was kept.
- **A4's instrument variants were looked at on seed 0** (null only). They inform the harness review and choose nothing in v7y.
