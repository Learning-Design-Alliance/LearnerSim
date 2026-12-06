# V1 triage of the fix list (20 Nov 2026)

Triage of every open row of [a working note not in this repository](a working note not in this repository) section 0 for the V1 release, against: each open row is FIXED before the freeze (about 25-26 Nov), shipped with a written DISCLOSURE (to go into `out/release/disclosures-draft.md`), or PARKED for after V1 with its reason. **Proposal only: the work queue file and the disclosures are unchanged until David approves the park list.** Rows the parallel session holds (row 208's pre-freeze order, rows 240-243, and rows that are their direct dependencies) are marked OWNED-BY-PARALLEL with their current plan and are not re-decided. Rows already settled or disclosed for V1 in their own text count as DISCLOSE. "Open" means a status cell that begins "open"; rows with other states (patch ready, pre-freeze, partly settled) are not triaged here.

## Summary

- Open rows triaged: **160**.
- FIX: **12**
- DISCLOSE: **41**
- PARK: **88**
- OWNED-BY-PARALLEL: **19**
- Total FIX effort: **16.4 h** over 11 rows (row 247, the checks.py test fix this session already owns, is extra).
- FIX rows in suggested order (close-outs first, then release-gate tooling, then the two that wait on heavy batch 1, then the licence wording once David settles the route):
  1. row 176: Settings whose primary was not read (0.1 h; this session)
  2. row 184: H2 application decisions (slots, product_safe) (0.1 h; this session)
  3. row 186: HELP_SPLIT decision for five patterns statistics (0.2 h; this session)
  4. row 224: mechanism_map.yaml stale (35 failures; release reproduce step fails) (4 h; this session)
  5. row 226: miserr counts misconceptions and option elimination (2 h; this session)
  6. row 232: clone_lab readout_ka ignores population settings (1 h; this session)
  7. row 199: evaluate.py aggregate fails on retired STATUS.md (1 h; this session)
  8. row 165: rival_screen.readout_ka is a second copy of the battery code (1 h; this session)
  9. row 220: FORGET may not stop G9's forgetting (2 h; either)
  10. row 221: Release records cite the old arms' z (4 h; either)
  11. row 159: EdNet licence wording ('no model training' is not a term) (1 h; either)
- New disclosure sentences drafted: 34 (the rest are already in disclosures-draft or covered by another row's sentence).
- **Moved 23 Nov:** the 34 new disclosure sentences and U1 are now in `out/release/disclosures-draft.md` section 24, grouped by mechanism, each with its row number; rows 239, 216 and 245 carry notes there where a later decision changed them.
- Suggested umbrella disclosure **U1**, for the parked rival rows marked "U1" (62, 64, 65, 71, 74, 75, 76, 77, 78, 79, 87, 97, 99, 116, 117, 118, 119, 120, 121, 122, 124, 126, 144, 145, 146, 147, 148, 150, 151, 153, 154, 155, 156, 192, 197, 198, 205, 235): *"Rival forms the audit wrote but V1 could not build, express or separate from the base are untested, so V1's verdicts do not exclude them."* David may prefer U1 to listing each park.

## Table

| row | title | verdict | effort / disclosure sentence / park reason | owner |
|---|---|---|---|---|
| 2 | C_COUPLING = 0 arms also switch off anchor encoding | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Ablation arms with C_COUPLING = 0 also switch off anchor encoding, so V1's common-cause (coupling) evidence cannot be separated from anchoring. | either |
| 13 | Anxiety has no state or output | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The simulator has no anxiety state, so it shows no effect of timed or high-stakes work. | either |
| 15 | Calibration treats hazy tuned bands as hard constraints | DISCLOSE | Already drafted: disclosures-draft section 5 (settled rule). The soft-band refit is after V1. | either |
| 17 | OPT0, OPT_SLOPE claim a calibration with no record | DISCLOSE | Already drafted: disclosures-draft section 3 (settled rule). | either |
| 18 | SP_FAIL .85 shortens half-life after a failure with feedback | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | A failed retrieval with the answer shown shortens the component's half-life (SP_FAIL .85) instead of acting at least as a study, so the effective half-life is about 20 days against about 6.5 months in the literature; the corrective patch (R18_FB) is staged in H1 and off. | either |
| 19 | G_STAB 3.0 is 2-20x below the FSRS slot | OWNED-BY-PARALLEL | Row 208: 'if time'. | parallel |
| 20 | FAIL_FRAC .5 vs FSRS post-lapse share .1-.3 | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | After a lapse an item keeps half its stability (FAIL_FRAC .5), against a post-lapse share of .1-.3 in FSRS, so lapses are milder than in that model. | either |
| 21 | STATE_HALF_LIFE 10 school days vs within-session carry-over | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The effort state carries over with a half-life of 10 school days, while the published carry-over halves within one session, so effort states persist longer than observed. | either |
| 22 | One weekly AR(1) value state cannot carry two time scales | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Value is one weekly AR(1) state, so it cannot carry day-scale and month-scale within-person variation at once (VS6 sits at its floor). | either |
| 23 | GOAL_SCALE cannot reach G1/G1R | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Goals barely move at any setting of GOAL_SCALE, so the simulator does not reach the goal-change targets G1 and G1R. | either |
| 24 | V8E2_A cannot move the DC far rows | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Self-concept's constant V8E2_A cannot move the far rows of the DC targets at any value from .15 to .40. | either |
| 25 | FLOOR_FRAC keeps a share of the peak, sources a share of the gain | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The forgetting floor keeps a share of the peak level, whereas every source measures a share of the gain above prior knowledge. | either |
| 26 | Influential constants with no published estimate | DISCLOSE | Already drafted: disclosures-draft section 4 (settled rule). | either |
| 27 | ANSWER_AI_P split (AI, friend, parent) | OWNED-BY-PARALLEL | Patch ready in H1 (h1_row50_splits.patch); lands with heavy batch 1 (row 208). | parallel |
| 61 | Rival screen of the 42 class-A rivals (umbrella) | PARK | Umbrella row; its children (62-82) carry the work. Unpark: the post-V1 rival programme. | either |
| 62 | Missing switch self-concept/suppression-artefact, not expressible | PARK | Switch needs a rebuild to express its rival (structural). Rival programme after V1 (U1 covers it). | either |
| 63 | Missing switch value/R4-reliability: reading decision | PARK | A reading decision, not a V1 defect; with row 97. Unpark: the R4 read on timss2023-longitudinal-g45. | either |
| 64 | Missing switch peers/nominations-not-help | PARK | Rival reading, needs a target (row 156). Rival programme after V1 (U1 covers it). | either |
| 65 | Missing switch summer/measurement-artefact, not expressible | PARK | Needs a scale model or test-dating piece (structural). Rival programme after V1 (U1 covers it). | either |
| 66 | E3 class prior (estimator form) | PARK | Gain +.0008 nats on the base world, no clear case; needs a real corpus with class ids (row 98). Unpark: that replication. | either |
| 67 | E3 per-learner practice slope (candidate fix) | PARK | Gain +.0005 nats; an estimator-form change is structural for V1. Unpark: the E3 v2 estimator revision. | either |
| 68 | E3 non-linear link (candidate fix) | PARK | Gain +.0002 nats and k at the grid edge; needs a wider grid. Unpark: the E3 v2 estimator revision. | either |
| 69 | E3 day state vs low-dimensional state | PARK | Estimator-form comparison, not needed for V1. Unpark: the E3 v2 estimator revision. | either |
| 71 | belonging/standing-only switch not expressible | PARK | Switch fix needs a redesign (moves against its own prediction). Rival programme after V1 (U1 covers it). | either |
| 74 | belonging/none switch not expressible | PARK | Another path carries belonging; needs a structural switch. Rival programme after V1 (U1 covers it). | either |
| 75 | effort/short-day-state switch not expressible | PARK | Switch or readout redesign. Rival programme after V1 (U1 covers it). | either |
| 76 | observation/2pl-items switch not expressible | PARK | Readout or switch redesign. Rival programme after V1 (U1 covers it). | either |
| 77 | memory/interference switch not expressible | PARK | Switch redesign. Rival programme after V1 (U1 covers it). | either |
| 78 | response/common-rate switch not expressible | PARK | Readout or switch redesign. Rival programme after V1 (U1 covers it). | either |
| 79 | value/R3-realism-rises switch not expressible | PARK | Switch redesign. Rival programme after V1 (U1 covers it). | either |
| 86 | Knowledge-tracing models as rival mechanisms (umbrella) | PARK | Pre-registered designed study with new state (rows 132-142). Unpark: the KT rival build after V1. | either |
| 87 | Rival coupling/no-intrinsic-growth needs a design | PARK | Needs a design. Rival programme after V1 (U1 covers it). | either |
| 89 | Rival summer/use (settled for V1 by disclosure) | OWNED-BY-PARALLEL | Row 208 /; spread in row 243. | parallel |
| 90 | Rival lesson/curriculum-ceiling needs a joint fit | PARK | Needs a weighted joint fit; says no weighted reading for V1. Unpark: the post-V1 weighted ensemble. | either |
| 92 | Rival discrimination/spacing-only (cannot settle; waits on B10) | OWNED-BY-PARALLEL | Row 208; waits on row 229. | parallel |
| 93 | Rival discrimination/none (cannot settle; similarity readout) | OWNED-BY-PARALLEL | Row 208; waits on row 240. | parallel |
| 94 | Rival options/misconception-only; base fails C4S_gap | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The release base misses the option-share gap by attainment (C4S_gap .094 against a band of at least .15). (The rival's target work is after V1.) 24 Nov: re-read and diagnosed (C4S_gap +.129 on the current base, cause R5's lower bottom-third guessing); MISVAR tested as the fix and not adopted (C4S_top out, EE1 2 of 4); disclosures-draft row 94 updated. | either |
| 96 | Rival discussion/confidence-only; base fails M1_asymmetry | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The release base misses the discussion asymmetry target (M1_asymmetry 2.18 against a band of at least 5). (The rival's target work is after V1.) | either |
| 97 | Rival value/R4-reliability needs a target | PARK | Needs a target read on a corpus (after row 63). Rival programme after V1 (U1 covers it). | either |
| 98 | Rival estimation/class-prior needs a target | PARK | Needs a real corpus with class ids. Unpark: that replication. | either |
| 99 | Rival known-state/logistic-only candidate needs a joint fit | PARK | Joint fit across B8 and H1_bottom; says no weighted reading for V1. Rival programme after V1 (U1 covers it). | either |
| 100 | B9 order mechanism has no build | PARK | New mechanism in the fact paradigm (structural). Unpark: the post-V1 known-answer build list. | either |
| 106 | Seven known-answer candidates not expressible | PARK | Each needs a new lever or world piece (structural). Unpark: the post-V1 known-answer build list. | either |
| 109 | Emulator run 4 dropped 12 inputs incl. G_STAB, S0 | OWNED-BY-PARALLEL | Row 208: ships OPEN if it does not fit. | parallel |
| 110 | KC_HALF, V8F_H never varied; GAME_BASE grid excludes its base | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | KC_HALF and V8F_H were never varied in the emulator, and GAME_BASE's grid leaves out its base value, so the spread across worlds does not include them. | either |
| 111 | DC2/DC3 targets excluded from every emulator run | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Four transfer targets (DC2_far, DC2_gap, DC3_far_ratio, DC3_near_ratio) are left out of matching because their configuration is not established. | either |
| 112 | 112 module constants never screened | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | 112 module constants that act only behind a switch or a stack were not screened, so their influence on advice is unmeasured. | either |
| 114 | 104 constants called insensitive from one seed | DISCLOSE | Already drafted: disclosures-draft section 6 (settled rule). | either |
| 115 | 44 evaluator and spec defaults never screened for advice | OWNED-BY-PARALLEL | Row 208: ships OPEN if it does not fit. | parallel |
| 116 | 30 class-B rivals unbuilt | PARK | Equation changes on clones, a build programme. Rival programme after V1 (U1 covers it). | either |
| 117 | Gap G1 within-attempt process has no build | PARK | New state (structural). Rival programme after V1 (U1 covers it). | either |
| 118 | Gap G5 learner-specific process parameters | PARK | New per-learner draws (structural). Rival programme after V1 (U1 covers it). | either |
| 119 | Gap G6 shared opportunity inputs | PARK | New input (structural). Rival programme after V1 (U1 covers it). | either |
| 120 | Gap G10 observers as entities | PARK | New observation model (structural). Rival programme after V1 (U1 covers it). | either |
| 121 | Gap G11 transfer representation | PARK | New representation (structural). Rival programme after V1 (U1 covers it). | either |
| 122 | Gap G12 stage-like change | PARK | New rival build (structural). Rival programme after V1 (U1 covers it). | either |
| 123 | Gap G13 system-frame layers untestable | PARK | Needs data no corpus has yet. Unpark: the data-expert names an observation. | either |
| 124 | Gap G14 cross-domain edges | PARK | New edges (structural); advice change 'unlikely'. Rival programme after V1 (U1 covers it). | either |
| 125 | 20 candidate targets without corpus | PARK | Needs new data. Unpark: the data-expert search. | either |
| 126 | No rival written for GOAL_SCALE, V8E2_A limits | PARK | The limits themselves are disclosed (rows 23, 24); writing rivals is after V1. Rival programme after V1 (U1 covers it). | either |
| 127 | Attribution gate has no targets | DISCLOSE | Already drafted: disclosures-draft section 7 (settled rule). | either |
| 128 | Subgroup and relative-age invariance out of scope | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The simulator has no learner groups, so it says nothing about subgroup or relative-age differences. | either |
| 129 | Week-scale effort untestable | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Week-scale effort dynamics are untested, because no corpus to hand records weekly effort at the target ages. | either |
| 130 | Policy loop after the state-estimator benchmark | PARK | David's sequencing: the loop closes after the benchmark. Unpark: David. | either |
| 132 | KT K1+K2 discrete mastery state absent | PARK | New state (structural; row 86). Unpark: the KT rival build. | either |
| 133 | KT K4 logit linear in opportunities partial | PARK | Response-form change (structural; row 86). Unpark: the KT rival build. | either |
| 134 | KT K3 failure-only credit KT_FAIL_CREDIT | OWNED-BY-PARALLEL | Patch ready in H1 (h1_row50_splits.patch); lands with heavy batch 1 (row 208). Its rival reading is after V1 (row 86). | parallel |
| 135 | KT K5b within-day forgetting absent | PARK | New time state (structural; row 86). Unpark: the KT rival build. | either |
| 136 | KT K6b similarity-weighted forgetting absent | PARK | New edge (structural; row 86). Unpark: the KT rival build. | either |
| 137 | KT K7 cross-effects partial | PARK | New edge (structural; row 86). Unpark: the KT rival build. | either |
| 138 | KT K8 soft item loading absent | PARK | New state (structural; row 86). Unpark: the KT rival build. | either |
| 139 | KT readouts not built | PARK | Only useful with rows 132-138. Unpark: the KT rival build. | either |
| 140 | KT latent remainder probe | PARK | Designed probe (row 86 part e). Unpark: the KT rival build. | either |
| 141 | KT recovery matrix | PARK | Designed multi-model fit study (row 86 part d). Unpark: the KT rival build. | either |
| 142 | KT benchmark margins as a target | PARK | New target from the benchmark (row 86 part d). Unpark: the KT rival build. | either |
| 144 | Joint fit 16 seeds: discrimination/none | PARK | Rival state; data-limited. Covered by row 93 (parallel). Rival programme after V1 (U1 covers it). | either |
| 145 | Joint fit 16 seeds: options/misconception-only | PARK | Rival state; needs a target (row 94). Rival programme after V1 (U1 covers it). | either |
| 146 | Joint fit 16 seeds: attribution/error-run-quitting | PARK | Rival state; the re-screen is row 244 (after freeze). Rival programme after V1 (U1 covers it). | either |
| 147 | Joint fit 16 seeds: goals/no-harvest-link | PARK | Needs a construct-matched band no source gives (row 193). Rival programme after V1 (U1 covers it). | either |
| 148 | Joint fit 16 seeds: coupling/no-intrinsic-growth | PARK | Rival state; needs a design (row 87). Rival programme after V1 (U1 covers it). | either |
| 149 | Joint fit 16 seeds: summer/use | PARK | Rival state; carried as an ensemble member after the freeze (rows 243, 246). | either |
| 150 | Joint fit 16 seeds: transfer/no-span | PARK | Needs a construct-matched band no source gives (row 194). Rival programme after V1 (U1 covers it). | either |
| 151 | Joint fit 16 seeds: lesson/curriculum-ceiling | PARK | Rival state; needs a weighted joint fit (row 90). Rival programme after V1 (U1 covers it). | either |
| 153 | Joint fit 16 seeds: discrimination/spacing-only | PARK | Rival state; covered by row 92 (parallel). Rival programme after V1 (U1 covers it). | either |
| 154 | Joint fit 16 seeds: discussion/confidence-only | PARK | Rival state; needs a target (row 96). Rival programme after V1 (U1 covers it). | either |
| 155 | Joint fit 16 seeds: value/R4-reliability | PARK | Rival state; identifiability needs a target (row 97). Rival programme after V1 (U1 covers it). | either |
| 156 | Joint fit 16 seeds: peers/nominations-not-help | PARK | Rival state; needs a target (row 64). Rival programme after V1 (U1 covers it). | either |
| 157 | Joint fit 16 seeds: estimation/class-prior | PARK | Rival state; needs a corpus (row 98). | either |
| 159 | EdNet licence wording ('no model training' is not a term) | FIX | 1 h. Correct the wording in V1's own release files only, once David settles the route (disclosures-draft section 1, row 158); other papers wait (David: 'later, not urgent'). | either |
| 160 | Sealed-data hold | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | V1 uses no sealed or reserved data; ECLS-K half B is untouched. | either |
| 161 | Memory: forgetting between practice and return (community study) | PARK | Needs a target or a designed study. Unpark: a target or design for floor vs interference. | either |
| 162 | Latent vs mechanistic learner models (via row 86) | PARK | Folded into row 86. Unpark: the KT rival build. | either |
| 163 | Kang & Pashler 2012 Exp 1 known answer (needs row 229) | OWNED-BY-PARALLEL | Row 208: 'if time'. | parallel |
| 165 | rival_screen.readout_ka is a second copy of the battery code | FIX | 1 h. Make readout_ka import Readout.ka from lab/clone_lab.py; check rival_screen output bit-identical on one seed. | this session |
| 166 | Wolf: reading-media/depth-of-processing | PARK | Missing edge and input (structural, gap G15). Unpark: the Wolf test-bed build. | either |
| 167 | Wolf: reading-media/interruptions | PARK | Missing state and input (structural, gap G3). Unpark: the Wolf test-bed build. | either |
| 168 | Wolf: reading-media/time-pressure-genre | PARK | Missing inputs (structural, gap G15). Unpark: the Wolf test-bed build. | either |
| 169 | Wolf: reading-media/calibration | PARK | Missing edges (structural, gap G15). Unpark: the Wolf test-bed build. | either |
| 170 | Wolf: offloading/source-evaluation-disuse | PARK | Missing state and edges (structural, gap G16). Unpark: the Wolf test-bed build. | either |
| 171 | Wolf: memory/whole-skill-disuse | PARK | Missing state (structural, gap G9). Unpark: the Wolf test-bed build. | either |
| 172 | Wolf: reading/composite-grows-by-reading | PARK | Missing state and edges (structural). Unpark: the Wolf test-bed build. | either |
| 173 | Wolf: reading-media/screen-design combination | PARK | Needs rows 166-169's switches first. Unpark: those switches. | either |
| 174 | Wolf: wolf/theory combination | PARK | Needs targets for every part. Unpark: rows 166-173. | either |
| 176 | Settings whose primary was not read | FIX | 0.1 h. Close-out only: the row records DONE 17 Nov (52 of 52 claims checked); mark the status done. | this session |
| 177 | Targets in the claims register's form | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Not every target with a published source is yet recorded in the claims register with a primary-source check and its location. | either |
| 178 | Element -> mechanism table, generated | PARK | An instrument V1 does not need. Unpark: the design-spec work (row 181). | either |
| 179 | Wiki update at model release | PARK | Happens only after the lift (export_release). Unpark: the V1 lift. | either |
| 181 | Preload the simulator for course designs | PARK | After the release by David's decision (17 Nov). | either |
| 182 | Joint-fit term V8F_EY4_within_r SE too narrow | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | One joint-fit term (V8F_EY4_within_r) had too narrow a resampling SE at 16 seeds; its noise was scaled by sqrt(6.0), which changed no label. | either |
| 183 | Context schema framed by the model | PARK | Ontology design work V1 does not need. Unpark: the ontology and design-spec mapping after V1. | either |
| 184 | H2 application decisions (slots, product_safe) | FIX | 0.1 h. Close-out: (a, b) IMPLEMENTED 19 Nov, (c, d) settled by; confirm QC_GAMMA/QC_KSTEP are not adopted (QUIT_CURVE 0) and mark done. | this session |
| 185 | Quit rule stops only after a failure | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The quit rule stops learners only after a failure, while the stopping-hazard study finds stopping after a correct answer rises with sitting length about as much, so advice carried by quitting rests on half the measured process. | either |
| 186 | HELP_SPLIT decision for five patterns statistics | FIX | [sealed] h. Close-out: IMPLEMENTED 19 Nov ('no hints' only); confirm the IL1_d1 re-read is recorded and mark done. | this session |
| 187 | Stopping position targets SH1, SH2 (disclosure kept) | DISCLOSE | Already disclosed: disclosures-draft section 9 ('disclosure kept'; settled rule). | either |
| 191 | Categorical kernel for three-form rivals | PARK |: low priority, V1 needs no three-level switch. Unpark: a three-form rival entering the ensemble. | either |
| 192 | Drift rival not expressible at its value | PARK | Rival not testable at v7a's SD. Rival programme after V1 (U1 covers it). | either |
| 193 | goals/no-harvest-link: construct-matched band | PARK | Sources read: no construct-matched band exists; needs new data. Unpark: a source measuring work-avoidance goals. | either |
| 194 | transfer/no-span: on-age known answer | PARK | Sources read: no on-age far-transfer contrast exists; needs new data. Unpark: such a source. | either |
| 195 | attribution/error-run-quitting (disclosed for V1) | OWNED-BY-PARALLEL | Row 208 /: disclosed; David's three decisions. | parallel |
| 197 | spacing/forgetting-only readout: base has no spacing advantage | PARK | Rival weight via row 53; the base's spacing result is already disclosed (section 9). Rival programme after V1 (U1 covers it). | either |
| 198 | Row 80 follow-ups (memory/storage-retrieval etc.) | PARK | Re-read after the base's G1R fix; needs a target. Rival programme after V1 (U1 covers it). | either |
| 199 | evaluate.py aggregate fails on retired STATUS.md | FIX | 1 h. Point principles/check_alignment.py at the registries that replaced STATUS.md (or drop the states evaluate.alignment discards) and regenerate HOLES.md and [evaluator/out](evaluator/out). | this session |
| 200 | Vocabulary or fact domain build | PARK | New domain and new corpus calibration (structural, new data). Unpark: an open spaced-repetition log at target ages. | either |
| 201 | Judgement-screen candidates from H3 | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Constants made settable by the H1 and H3 patches (e.g. START_SCALE, START_H, KT_FAIL_CREDIT, REC_LEARN) were not screened. (One sentence for rows 201 and 211.) | either |
| 202 | H3 application decisions | OWNED-BY-PARALLEL | Part of heavy batch 1 (H3, row 208). | parallel |
| 203 | 159 numeric literals not screened | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Numeric literals in world.py beyond the listed constants (159, most of them random-stream seeds) were not screened. | either |
| 204 | Goal and gaming readouts from row 193 sources | OWNED-BY-PARALLEL | Row 208: 'if time'. | parallel |
| 205 | transfer/no-span: on-age TG anchor as a difference | PARK | Readout on a pinned statistic for a rival weight. Rival programme after V1 (U1 covers it). | either |
| 207 | The release article and its report | OWNED-BY-PARALLEL | Row 208: report writing is handled separately. | parallel |
| 211 | Judgement-screen candidates from H1 row 50 | DISCLOSE | Covered by row 201's sentence. | either |
| 212 | B1_0d cannot be read (retrieval arm gives feedback) | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | B1_0d is reported only and decides nothing: the evaluator's retrieval arm gives feedback, unlike the no-feedback test its source used. | either |
| 213 | B6's sizes are adult and same-session | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | B6's expected sizes come from adult, same-session studies while B6 checks ages 8-11 at 7 days, so B6 is reported outside the known-answer score. | either |
| 214 | B8 has no size | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | B8 is checked for sign only, because its source's on-age subgroup prints an interval that excludes its own point estimate. | either |
| 215 | B2 does not move on any G9 F1 setting | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Spacing at equal dose (B2) is not reached at any of 35 settings of G9 F1's mapping: a miss of the model's form, not of its tuning. | parallel |
| 216 | Row 102's G9 fit stopped at its round budget | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The G9 fit stopped at its round budget with its objective still falling, so B1 remains short of its size (z -1.75). | parallel |
| 217 | Row 102's C3 rule refused three lower-J points | PARK | Changing the constraint rule needs a registration. Unpark: the next registration (row 102's owner). | parallel |
| 218 | Records folders over the 5 MB KEEP limit | PARK | Housekeeping, not needed for V1. Unpark: the next clone_lab change (decide where large record folders are listed). | either |
| 220 | FORGET may not stop G9's forgetting | FIX | 2 h. After H1 and H4 land: re-run H4's SIG readout on the stack with G9 on; forget_drop and forget_test must be 0, else gate G9's event time term under FORGET 0. | either |
| 221 | Release records cite the old arms' z | FIX | 4 h (mostly compute). After H4 lands: rebuild out/discrimination-v2/result.json on the patched arms (135 runs), regenerate the board rows, fix belonging's row. | either |
| 223 | Eight arms with no held-out fingerprint | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Eight ablation arms (no_forgetting, no_task_class and six others) have no held-out fingerprint, so V1 makes no single-mechanism claim for them. | either |
| 224 | mechanism_map.yaml stale (35 failures; release reproduce step fails) | FIX | 4 h. Give owners to the unowned constants (incl. H1/H2 additions), refresh read_in, classify the 5 functions, credit H4's arms in mechanisms.yaml; --check at 0. | this session |
| 225 | Arms that still bundle or leak paths | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Some ablation arms switch off several paths at once (no_peers, path_sc, no_state, no_attribution, no_belonging), so their results speak to a mechanism, not to one path. | either |
| 226 | miserr counts misconceptions and option elimination | FIX | 2 h. Split the log (fragment vs elimination), list the statistics that read it, and point misconception statistics at the fragment count. | this session |
| 228 | B5's practice-accuracy signature unread | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The model cannot express 'procedures mastered, choice not': blocked practice accuracy stays .25-.43 against .99 in Taylor & Rohrer 2010. | either |
| 229 | B10 missing switch (Kang & Pashler) | OWNED-BY-PARALLEL | Dependency of rows 92 and 163 (row 208: 'if time'). | parallel |
| 231 | Interleaving form and simulator statistic (rows 227, 190) | OWNED-BY-PARALLEL | Row 190's next action (row 208); row 190 is already disclosed. | parallel |
| 232 | clone_lab readout_ka ignores population settings | FIX | 1 h. Refuse a design setting content_vs_grade or prior_attainment in readout_ka (or apply them as run_component does), with a test; no committed number changes. | this session |
| 233 | Advice margin .05 SD is a judgement | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The advice rule's material-difference margin (.05 SD) is a judgement, and two of run 4's four comparisons settle only because of it. | either |
| 234 | Advice settled on one world only | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | Advice was settled on one world (the release base, seed spread only); leans across rival worlds are reported beside the unweighted ensemble, not as weights. | either |
| 235 | R231 learned-choice rival not expressible | PARK | Rival not expressible at B5's start. Rival programme after V1 (U1 covers it). | either |
| 236 | G9 form question on IL1R | PARK | Report-only form question. Unpark: the post-V1 G9 form refit. | either |
| 239 | OCC_retest_drop below its report-only band | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | OCC_retest_drop sits below its report-only band (+.008 against .03-.08) because the occasion SD is 0 in the release base. | either |
| 240 | Similarity gradient readout | OWNED-BY-PARALLEL | Running now (row 208). | parallel |
| 241 | B2 on its source's design | OWNED-BY-PARALLEL | Running now (row 208). | parallel |
| 242 | Refit spacing rivals v7f and m1f on G9 | OWNED-BY-PARALLEL | Running now (row 208). | parallel |
| 243 | Summer spread (disclosed, ensemble member after freeze) | OWNED-BY-PARALLEL | Running now (row 208). | parallel |
| 244 | Re-screen attribution/error-run-quitting as redefined | PARK | After the freeze by decision. Unpark: the freeze. | either |
| 245 | Release base barely shows split attention | DISCLOSE (moved 23 Nov: disclosures-draft section 24) | The release base barely shows split attention (SA1 g +.012 against Ginns 2006's .78). The (a)/(b) decision stays after the freeze. | either |
| 246 | Summer use as an ensemble member | PARK | After the freeze by decision. Unpark: the freeze. | either |
| 247 | checks.py CopyNoRetrieval mutant no longer matches | FIX | Owned by this session (test fix; caller's plan). Not counted in the FIX hours below. | this session |

## Park list for David's approval

Each row below leaves V1 open, with the reason and what would unpark it. Approve, or move a row to FIX or DISCLOSE.

| row | title | reason and unpark condition |
|---|---|---|
| 61 | Rival screen of the 42 class-A rivals (umbrella) | Umbrella row; its children (62-82) carry the work. Unpark: the post-V1 rival programme. |
| 62 | Missing switch self-concept/suppression-artefact, not expressible | Switch needs a rebuild to express its rival (structural). Rival programme after V1 (U1 covers it). |
| 63 | Missing switch value/R4-reliability: reading decision | A reading decision, not a V1 defect; with row 97. Unpark: the R4 read on timss2023-longitudinal-g45. |
| 64 | Missing switch peers/nominations-not-help | Rival reading, needs a target (row 156). Rival programme after V1 (U1 covers it). |
| 65 | Missing switch summer/measurement-artefact, not expressible | Needs a scale model or test-dating piece (structural). Rival programme after V1 (U1 covers it). |
| 66 | E3 class prior (estimator form) | Gain +.0008 nats on the base world, no clear case; needs a real corpus with class ids (row 98). Unpark: that replication. |
| 67 | E3 per-learner practice slope (candidate fix) | Gain +.0005 nats; an estimator-form change is structural for V1. Unpark: the E3 v2 estimator revision. |
| 68 | E3 non-linear link (candidate fix) | Gain +.0002 nats and k at the grid edge; needs a wider grid. Unpark: the E3 v2 estimator revision. |
| 69 | E3 day state vs low-dimensional state | Estimator-form comparison, not needed for V1. Unpark: the E3 v2 estimator revision. |
| 71 | belonging/standing-only switch not expressible | Switch fix needs a redesign (moves against its own prediction). Rival programme after V1 (U1 covers it). |
| 74 | belonging/none switch not expressible | Another path carries belonging; needs a structural switch. Rival programme after V1 (U1 covers it). |
| 75 | effort/short-day-state switch not expressible | Switch or readout redesign. Rival programme after V1 (U1 covers it). |
| 76 | observation/2pl-items switch not expressible | Readout or switch redesign. Rival programme after V1 (U1 covers it). |
| 77 | memory/interference switch not expressible | Switch redesign. Rival programme after V1 (U1 covers it). |
| 78 | response/common-rate switch not expressible | Readout or switch redesign. Rival programme after V1 (U1 covers it). |
| 79 | value/R3-realism-rises switch not expressible | Switch redesign. Rival programme after V1 (U1 covers it). |
| 86 | Knowledge-tracing models as rival mechanisms (umbrella) | Pre-registered designed study with new state (rows 132-142). Unpark: the KT rival build after V1. |
| 87 | Rival coupling/no-intrinsic-growth needs a design | Needs a design. Rival programme after V1 (U1 covers it). |
| 90 | Rival lesson/curriculum-ceiling needs a joint fit | Needs a weighted joint fit; says no weighted reading for V1. Unpark: the post-V1 weighted ensemble. |
| 97 | Rival value/R4-reliability needs a target | Needs a target read on a corpus (after row 63). Rival programme after V1 (U1 covers it). |
| 98 | Rival estimation/class-prior needs a target | Needs a real corpus with class ids. Unpark: that replication. |
| 99 | Rival known-state/logistic-only candidate needs a joint fit | Joint fit across B8 and H1_bottom; says no weighted reading for V1. Rival programme after V1 (U1 covers it). |
| 100 | B9 order mechanism has no build | New mechanism in the fact paradigm (structural). Unpark: the post-V1 known-answer build list. |
| 106 | Seven known-answer candidates not expressible | Each needs a new lever or world piece (structural). Unpark: the post-V1 known-answer build list. |
| 116 | 30 class-B rivals unbuilt | Equation changes on clones, a build programme. Rival programme after V1 (U1 covers it). |
| 117 | Gap G1 within-attempt process has no build | New state (structural). Rival programme after V1 (U1 covers it). |
| 118 | Gap G5 learner-specific process parameters | New per-learner draws (structural). Rival programme after V1 (U1 covers it). |
| 119 | Gap G6 shared opportunity inputs | New input (structural). Rival programme after V1 (U1 covers it). |
| 120 | Gap G10 observers as entities | New observation model (structural). Rival programme after V1 (U1 covers it). |
| 121 | Gap G11 transfer representation | New representation (structural). Rival programme after V1 (U1 covers it). |
| 122 | Gap G12 stage-like change | New rival build (structural). Rival programme after V1 (U1 covers it). |
| 123 | Gap G13 system-frame layers untestable | Needs data no corpus has yet. Unpark: the data-expert names an observation. |
| 124 | Gap G14 cross-domain edges | New edges (structural); advice change 'unlikely'. Rival programme after V1 (U1 covers it). |
| 125 | 20 candidate targets without corpus | Needs new data. Unpark: the data-expert search. |
| 126 | No rival written for GOAL_SCALE, V8E2_A limits | The limits themselves are disclosed (rows 23, 24); writing rivals is after V1. Rival programme after V1 (U1 covers it). |
| 130 | Policy loop after the state-estimator benchmark | David's sequencing: the loop closes after the benchmark. Unpark: David. |
| 132 | KT K1+K2 discrete mastery state absent | New state (structural; row 86). Unpark: the KT rival build. |
| 133 | KT K4 logit linear in opportunities partial | Response-form change (structural; row 86). Unpark: the KT rival build. |
| 135 | KT K5b within-day forgetting absent | New time state (structural; row 86). Unpark: the KT rival build. |
| 136 | KT K6b similarity-weighted forgetting absent | New edge (structural; row 86). Unpark: the KT rival build. |
| 137 | KT K7 cross-effects partial | New edge (structural; row 86). Unpark: the KT rival build. |
| 138 | KT K8 soft item loading absent | New state (structural; row 86). Unpark: the KT rival build. |
| 139 | KT readouts not built | Only useful with rows 132-138. Unpark: the KT rival build. |
| 140 | KT latent remainder probe | Designed probe (row 86 part e). Unpark: the KT rival build. |
| 141 | KT recovery matrix | Designed multi-model fit study (row 86 part d). Unpark: the KT rival build. |
| 142 | KT benchmark margins as a target | New target from the benchmark (row 86 part d). Unpark: the KT rival build. |
| 144 | Joint fit 16 seeds: discrimination/none | Rival state; data-limited. Covered by row 93 (parallel). Rival programme after V1 (U1 covers it). |
| 145 | Joint fit 16 seeds: options/misconception-only | Rival state; needs a target (row 94). Rival programme after V1 (U1 covers it). |
| 146 | Joint fit 16 seeds: attribution/error-run-quitting | Rival state; the re-screen is row 244 (after freeze). Rival programme after V1 (U1 covers it). |
| 147 | Joint fit 16 seeds: goals/no-harvest-link | Needs a construct-matched band no source gives (row 193). Rival programme after V1 (U1 covers it). |
| 148 | Joint fit 16 seeds: coupling/no-intrinsic-growth | Rival state; needs a design (row 87). Rival programme after V1 (U1 covers it). |
| 149 | Joint fit 16 seeds: summer/use | Rival state; carried as an ensemble member after the freeze (rows 243, 246). |
| 150 | Joint fit 16 seeds: transfer/no-span | Needs a construct-matched band no source gives (row 194). Rival programme after V1 (U1 covers it). |
| 151 | Joint fit 16 seeds: lesson/curriculum-ceiling | Rival state; needs a weighted joint fit (row 90). Rival programme after V1 (U1 covers it). |
| 153 | Joint fit 16 seeds: discrimination/spacing-only | Rival state; covered by row 92 (parallel). Rival programme after V1 (U1 covers it). |
| 154 | Joint fit 16 seeds: discussion/confidence-only | Rival state; needs a target (row 96). Rival programme after V1 (U1 covers it). |
| 155 | Joint fit 16 seeds: value/R4-reliability | Rival state; identifiability needs a target (row 97). Rival programme after V1 (U1 covers it). |
| 156 | Joint fit 16 seeds: peers/nominations-not-help | Rival state; needs a target (row 64). Rival programme after V1 (U1 covers it). |
| 157 | Joint fit 16 seeds: estimation/class-prior | Rival state; needs a corpus (row 98). |
| 161 | Memory: forgetting between practice and return (community study) | Needs a target or a designed study. Unpark: a target or design for floor vs interference. |
| 162 | Latent vs mechanistic learner models (via row 86) | Folded into row 86. Unpark: the KT rival build. |
| 166 | Wolf: reading-media/depth-of-processing | Missing edge and input (structural, gap G15). Unpark: the Wolf test-bed build. |
| 167 | Wolf: reading-media/interruptions | Missing state and input (structural, gap G3). Unpark: the Wolf test-bed build. |
| 168 | Wolf: reading-media/time-pressure-genre | Missing inputs (structural, gap G15). Unpark: the Wolf test-bed build. |
| 169 | Wolf: reading-media/calibration | Missing edges (structural, gap G15). Unpark: the Wolf test-bed build. |
| 170 | Wolf: offloading/source-evaluation-disuse | Missing state and edges (structural, gap G16). Unpark: the Wolf test-bed build. |
| 171 | Wolf: memory/whole-skill-disuse | Missing state (structural, gap G9). Unpark: the Wolf test-bed build. |
| 172 | Wolf: reading/composite-grows-by-reading | Missing state and edges (structural). Unpark: the Wolf test-bed build. |
| 173 | Wolf: reading-media/screen-design combination | Needs rows 166-169's switches first. Unpark: those switches. |
| 174 | Wolf: wolf/theory combination | Needs targets for every part. Unpark: rows 166-173. |
| 178 | Element -> mechanism table, generated | An instrument V1 does not need. Unpark: the design-spec work (row 181). |
| 179 | Wiki update at model release | Happens only after the lift (export_release). Unpark: the V1 lift. |
| 181 | Preload the simulator for course designs | After the release by David's decision (17 Nov). |
| 183 | Context schema framed by the model | Ontology design work V1 does not need. Unpark: the ontology and design-spec mapping after V1. |
| 191 | Categorical kernel for three-form rivals |: low priority, V1 needs no three-level switch. Unpark: a three-form rival entering the ensemble. |
| 192 | Drift rival not expressible at its value | Rival not testable at v7a's SD. Rival programme after V1 (U1 covers it). |
| 193 | goals/no-harvest-link: construct-matched band | Sources read: no construct-matched band exists; needs new data. Unpark: a source measuring work-avoidance goals. |
| 194 | transfer/no-span: on-age known answer | Sources read: no on-age far-transfer contrast exists; needs new data. Unpark: such a source. |
| 197 | spacing/forgetting-only readout: base has no spacing advantage | Rival weight via row 53; the base's spacing result is already disclosed (section 9). Rival programme after V1 (U1 covers it). |
| 198 | Row 80 follow-ups (memory/storage-retrieval etc.) | Re-read after the base's G1R fix; needs a target. Rival programme after V1 (U1 covers it). |
| 200 | Vocabulary or fact domain build | New domain and new corpus calibration (structural, new data). Unpark: an open spaced-repetition log at target ages. |
| 205 | transfer/no-span: on-age TG anchor as a difference | Readout on a pinned statistic for a rival weight. Rival programme after V1 (U1 covers it). |
| 217 | Row 102's C3 rule refused three lower-J points | Changing the constraint rule needs a registration. Unpark: the next registration (row 102's owner). |
| 218 | Records folders over the 5 MB KEEP limit | Housekeeping, not needed for V1. Unpark: the next clone_lab change (decide where large record folders are listed). |
| 235 | R231 learned-choice rival not expressible | Rival not expressible at B5's start. Rival programme after V1 (U1 covers it). |
| 236 | G9 form question on IL1R | Report-only form question. Unpark: the post-V1 G9 form refit. |
| 244 | Re-screen attribution/error-run-quitting as redefined | After the freeze by decision. Unpark: the freeze. |
| 246 | Summer use as an ensemble member | After the freeze by decision. Unpark: the freeze. |
