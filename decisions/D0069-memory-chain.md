# D0069 G9 M1 gains a memory chain (G9_TT 1, G9_TT_MU .03) and G9_M1_S1 moves to 7 days (proposed for the release base)

Recorded 6 Dec 2026. Proposed and tested by an agent for the maintainer. **Proposed, not adopted**: the pull request that
records it is a draft, and it waits on a shared retention check (below). Three constants change their defaults in
`model/world.py`, and `model/release_base.py` follows them (D0026):

| constant | 1.1.0 base (D0064) | proposed | source |
|---|---|---|---|
| `G9_TT` | 0 (M1 alone) | 1 (CHAIN) | the memory chain: Murre, Chessa & Meeter 2013, *Front. Psychol.* 4:76; Murre & Dros 2015, *PLOS ONE* 10(7), p. 18 (the two-store form) |
| `G9_TT_MU` | (unused) | .03 per day | **fitted** on the registered grid {.01, .03}. No source prints the transfer rate for school learning: Murre & Dros's store-2 lifetimes are 12-145 days for nonsense syllables (Table 5, p. 17) and do not transfer |
| `G9_M1_S1` | 33.6053 days | 7 days | **fitted** on the registered grid {7, 10, 15, 33.6} |

**Why.** Under M1 (G9 5, D0062, D0063) the whole taught gain enters the labile trace, whose retrievability is
exp(-t / S), and a first success sets S to `G9_M1_S1`. On the 1.1.0 base one lesson's taught gain is kept at .47 at 30
days, .12 at 90 days and nothing at 180 days. Course-retention sources keep 81-92% at 1-4 weeks (Semb & Ellis 1994,
Fig. 3 p. 271), 53-89% at about 12 weeks and 42-81% at 16-44 weeks (Table 2 p. 265), and about 90% after 1-2 years of a
year-long course (Bahrick & Hall 1991, Fig. 2 p. 26). The step to this collapse is D0063's switch from F1 to M1; under
M1 more instruction does not make a gain more durable, because S after the first success is set by `G9_M1_S1` whatever
the dose.

**What CHAIN does.** Of each fall of M1's labile trace, a share c = min(1, `G9_TT_MU` x S) stays in theta as durable
component knowledge (store 1 drains at 1 / S in all, of which `G9_TT_MU` per day is transfer to store 2). The durable
part then follows the component decay (half-life and floor) as it always has. No draws. Closed form:
`checks/test_g9_tt.py`.

**Evidence.** A two-trace memory study registered before its fresh seeds (its rule, bands, floor and verdict strings
written before any fresh seed), read on ten fresh seeds at the battery's source level, with first-success-stability's
per-seed dose. Verdict ADOPT S7-CH0.03:
- B2 rises from g .25 to 1.13 [1.00, 1.25], inside its band [.40, 1.50];
- no battery row is worse than at the release;
- Rohrer & Taylor's short gap (2007, Exp. 1, p. 489) is .644 massed and .930 spaced, against bands [.34, .86] and
  [.66, 1.00];
- a seven-week distributed course keeps .799, .693 and .579 of its gain at 90, 180 and 365 days, against Semb & Ellis's
  pretest-adjusted ranges [.53, .86], [.49, .81] and [.42, .70] (1994, Table 2 p. 265). The release keeps .544, .374
  and .208, so it is out at 180 and 365 days.

Paired against the release on the same seeds, B1 falls from 3.22 to 1.91 [1.83, 1.99] and B7 from 2.01 to 1.30 [1.18,
1.43]; both remain PASS. B1_0d, B6_novice, B6_reversal and B8 fail at the release and still fail here, with no row worse
beyond 2 paired SE (B6_novice .05 lower, g -.08).

**Rivals that also met the registered rule (disclosed).** Tie-break: summed squared band-normalised distance of the five
retention readouts from their band midpoints, then B2's g nearest .62.

| arm | distance | B2 g | short gap massed / spaced | course kept 90 / 180 / 365 d |
|---|---|---|---|---|
| **S7-CH0.03** (proposed) | 0.216 | 1.13 [1.00, 1.25] | .644 / .930 | .799 / .693 / .579 |
| S15-DL0.3 (`G9_DL` 1, φ .3, S1 15: the degree-of-learning floor) | 0.221 | 0.66 [0.58, 0.73] | .735 / .920 | .645 / .626 / .626 |
| S15-CH0.01 (CHAIN, μ .01, S1 15) | 0.309 | 0.60 [0.55, 0.65] | .775 / .943 | .786 / .679 / .565 |

The tie-break between S7-CH0.03 and S15-DL0.3 is close (0.216 against 0.221). On the secondary criterion the two rivals'
B2 g sit nearer the published .62: a reviewer who weighs B2's level over the retention midpoints would take S15-CH0.01 or
S15-DL0.3. The registered rule takes S7-CH0.03, and this record follows it. The degree-of-learning floor's long gap is
flat past 180 days, because its floor is reached (the shape of Bahrick's permastore); the course sources at 70 and 108
weeks (Johnson: .25, .23) lie below it, but no registered band reaches that far. On the tuned targets at full size (the
study's reading, on the registry before D0067's prediction-interval bands) the floor arm put RE2 out of its band (+.035,
se .005) and the μ .01 arm put G1R_pap out; the proposed arm moved no tuned row out beyond 2 paired SE (*Full tier*
below). `G9_DL` stays off and available.

**Not tested (deferred rivals).** MCM (Mozer et al. 2009); ACT-R decay (Pavlik & Anderson 2005); PPE (Walsh et al.
2018); single-trace fragility (Wickelgren 1974; Wixted 2004); cascades (Fusi et al. 2005; Benna & Fusi 2016); Körding et
al. 2007; SAM (Raaijmakers 2003); this repository's TWO_STORE, MEM_FLOOR, INTF, SAV, R30_LAB and G9 form 6; the
combinations CHAIN + floor and SPLIT + floor.

**Fast tier.** **It fails on the proposed base.** RULE, BASE, IDENTITY and PLANTS pass; TARGETS fails on
KPbT_strong: .785 at seed 0 against [.55, .75], 2.95 seed SDs above; in band on 0 of 16 spent seeds (15 of 16 on the
D0064 base; mean .722 to .772). KPbT_weak_e is a near miss (.709 against [.40, .70]; mean .642 to .692, in band on 12 of
16). Both rise because the chain keeps more of what the course taught; KPb_before, read before the course, does not
move. P13_summer_loss falls (mean .340 to .255) and stays in band. No band is touched (band review below).

**Full tier.** Four spent seeds at N 1500 (the tuned targets' readout), paired against the D0064 base on this tree.
Tuned rows in band: 33 of 34 under the D0064 base, 32 under the proposed base. V8E_r_value_pre leaves (.269 to .276
against [.168, .271]; +.007, se .007, not beyond 2 paired SE); no tuned row leaves on a real move. The largest real moves
on tuned rows are P13_summer_loss -.082 (se .012) and H1_top -.035 (se .002), both staying in band. At full size
KPbT_strong rises from .725 to .776 (+.050, se .002), out of its band, as in the fast tier.

**Waits on.** A shared retention check, owned by another study: the four memory arms (the D0064 base, the proposed
arm and the two rivals) read against a pooled retention band referenced at one day. It has run, and **every arm fails at
7 and 14 days, the D0064 base included**; the arms are within .008 of one another, so the failure is shared and not the
memory form's. Its cause is being diagnosed. This record is not adopted, and the pull request does not merge, before that
diagnosis and the maintainer's decision, which also has KPbT_strong to settle (above). A change to the base is then the
release session's (CONTRIBUTING.md, *Monthly validation*).

**Unsourced and fitted values, disclosed.** `G9_TT_MU` and `G9_M1_S1` are fitted, not sourced. 7 days is the lower edge
of the registered S1 grid. `G9_M1_S1` was fitted to P13_summer_loss without the chain (D0062, D0064); with it, P13 is
read as a guard, not refitted. `KC_HALF`, `G9_R102_AS` and `G9_T1` are carried unchanged, as in D0063.

**Reference.** The fast tier's reference and seed SDs (`checks/reference/`, `checks/fast-targets-sd.json`) are remade on
this base (band review `model/reviews/2026-12-06-band-review-memory-chain.md`). `checks/fast_tier.py` keeps the base
as D0064 left it reachable as `TT_OFF`, and `PRACTICE_OFF` and `FORMS_OFF` include it (G9_TT is built on G9 5 only), so
the state-estimator smoke still reads the 1.0 base.
