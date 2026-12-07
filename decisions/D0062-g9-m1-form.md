# D0062 G9 form 5, M1 multiplicative stability (off)

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer. A new G9 form, selected by `G9 = 5`. The
release keeps `G9 = 1` (F1), so every output is unchanged. `checks/test_g9_m1.py` checks the form against its closed
form, event by event.

**Why.** The release's F1 gives no review-gap (lag) effect in the learner state:
- A review at full retrievability stores as much as a late one, floored at `G9_F1_RBAR` x ret.
- So the KAP-R contrast (an 8-day against a 1-day review gap) is negative at every retention interval.

M1 stores by how far the trace has fallen. That is the spacing rule of the stability models (FSRS, and the "desirable
difficulty" reading of Bjork & Bjork 1992), at the component's labile level.

**The rule.** Per learner and component, ret(t) = exp(-(t - t_ev) / S). On each event:
- The first successful retrieval sets S = max(S, S1).
- A later success multiplies S by 1 + (m - 1)(1 - R) / (1 - e^-1), where R is the trace's ret at that moment. A review
  at R 1 adds nothing; one at R = e^-1 multiplies S by m.
- A failure followed by the answer, a lesson or a restudy adds F1's study storage.
- Every event sets ret to 1.

**Constants.**
- `G9_M1_M` 5 is a judgement: it was set from B2's closed form, not from a reading.
- `G9_M1_S1` 30 days is FITTED: P13_summer_loss nearest .20, on spent seeds 0-3 at N 1500, with `G9_GFIX` 1 on the
  shipped base.
- S1 values tried, with their results:

  | S1 | GFIX | result | detail |
  |---|---|---|---|
  | 7 | off | P13 broken | |
  | 30 | off | P13 broken | |
  | 90 | off | no lag effect | |
  | 180 | off | no lag effect | |
  | 20 | on | fast tier failed | P13 .304, D35 +.0097 |
  | 30 | on | every guard held | P13 .292, D35 +.0067 |
  | 45 | on | every guard held | P13 .292, D35 +.0030; B2 paired -.028 |
  | 90 | on | no lag effect; B2 worse | |

  P13 barely separates 30 from 45. The tie went to the value nearer the reference S1 of 7 days.

**Evidence: eight fresh seeds** (shipped base, N 1500; memory-form study, registered before the run). M1 with
`G9_GFIX` 1, S1 30:
- **Lag effect:**
  - latent gap-8 minus gap-1 at RI 35: +.0068 [+.0051, +.0084];
  - at RI 70: +.0095;
  - at RI 1: -.0106 (a crossover);
  - growth with RI: +.0201 [+.0181, +.0220];
  - KAP-R d .078.
- **Guards held:**
  - P13 .301 [.281, .320] (R5 off: .205);
  - the testing effect's sign is +;
  - B2 paired against the release: -.015 [-.061, +.030];
  - no retention-by-gap bin is worse;
  - no fast target newly out of band;
  - the fast tier passes: on the shipped base as D0061 reads it (R5 on), with 3 near misses (P2_achievement,
    PH_supportive, C4S_top); with R5 off, as before D0061, with 4 (the same and C4S_gap).
- **Readings beside it:**
  - the release: no lag effect (-.0059 at RI 35);
  - `G9_GFIX` alone: no lag effect;
  - MCM's cascade (form 4 in the study): a lag effect, but the testing effect's sign reverses at every time scale.

The effect is small: KAP-R d sits at the floor of its band [.06, .66].

**Rivals, not adopted.**
- MCM's cascade and ACT-R's activation decay (F2): both give the lag effect and reverse the testing effect (row 189's
  finding, again).
- A two-rate model (Smith et al. 2006): gives the lag only with a fast store of days. The published curves read have
  none (Cepeda et al. 2008, Fig. 4: the zero-gap e-fold is about 43 days; Averell & Heathcote 2011, Table 4: decay
  within hours), so it is consistent with the data but unsourced.
- F1 with `G9_F1_RBAR` .85, .9 or 1.0: no lag effect, or P13 broken.

**Why off.** It is built on `G9_GFIX` 1 (D0060). Turning either on is a release decision. The constants fitted with F1
and the double count in place would need a refit first: `G9_R102_AR`, `G9_R102_AS`, `G9_T1` and `KC_HALF` (D0060).
