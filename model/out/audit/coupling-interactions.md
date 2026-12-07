# Coupling: interactions of the XFER stub draft (coupling lead, 4 Nov 2026)

The change is shared-element gain transfer, Δθ_A += τ·S_AB·Δθ_B⁺·(1 − θ_A/L_A), with S taken from HYPER and τ = 1
(out/audit/coupling.md §2.2). The trace numbers below come from seed 0 at N 500 and a 10-day dose; they are directions,
not scored values.

## Statistics the change would move

| Statistic | Expected move | Why (trace or code) | Also moved by |
|---|---|---|---|
| **K55-a / K55-b / K55-b′** (new) | .002 → .395 / ≈ 0 / ≈ 0 | the counted test and its guards | — |
| **P8_pre_post** | up (taught levels [sealed] by day 100: [sealed] → [sealed]) | co-taught partners pass gains to one another: (0,1), (1,2,3) | memory (failure shrink, forgetting floor), beliefs (effort through value) |
| **P13_summer_loss** | likely down. Higher peaks raise the floor .5·peak, and transferred gains on components never practised never decay (`decay_to`: used = last_prac ≥ 0) | world.py 1174–1189; parsimony: coupling moves P13 by 12.9 z | **memory**: decay_to, FLOOR_FRAC, half-life. Its lead must decide whether a transferred gain stamps last_prac |
| **P2_achievement** (cross-subject r) | small. S is within domain; cross-domain routes (M0, the science/maths and history/verbal Ω overlaps) are unchanged | — | general factor (k̃), beliefs (value tracking attainment, COUPLING-TRACE), test τ (measurement share) |
| **P2_self_concept, DC rows** | indirect. Weekly practice accuracy rises, so class-referenced z changes only through spread; cohort z shifts | weekly_beliefs reads practice accuracy | **beliefs** (β update, the DC rows blocking v8f r5). They share the input |
| **LA** (spread and diff) | spread likely changes, because transfer saturates by (1 − θ/L) and helps low-θ receivers more | the additive form has no θ_A factor | memory (spacing), chunking |
| **G3** | possible; G3 is a "needed" guard under spacing | via taught levels | memory (spacing) |
| **P10 spurt, T1 dip** | chunks form earlier. Readiness needs every hyperedge member past CHUNK_LEVEL of L, and transfer raises co-members together | world.py 1305–1340; S is built from HYPER | **chunking**. The two areas reuse one structure, so their results are not independent |
| **LE** (far transfer) | ≈ unchanged. LE is span-gated, and no_coupling leaves it ≈ 0 | QUEUE 0d | chunking (span) |
| **KP-b / KP-c, C4, misconception firing** | small. frac θ/L enters known(), fires() and mis_which(); untaught components are unchanged | 1375, 1474–1489 | the C4 / PSTATE work |
| **Lesson encoding (anchors, organiser)** | anchor_strength reads θ·act; transferred θ raises a neighbour's anchor | 1225–1233 | (coupling itself: anchor_strength reuses M) |
| **P8b, value–attainment r** | slightly up through attainment → β → value | COUPLING-TRACE chain | **beliefs** |
| **Erbeli γ proxy** | negative in every arm (base −.07, XFER −.95). The harness needs auditing before it is read | the γ proxy in the trace | — |

## Mechanisms in other areas that share these statistics
- **Memory.** P13, P8_pre_post, G3 and LA. Its fix decides the fate of transferred gains, which never decay at
  present. **Order: memory's last_prac/floor rule should land before XFER**, or XFER's stub must state it.
- **Beliefs.** The DC rows, P2_self_concept and P8b move through practice accuracy and attainment. XFER only moves them
  indirectly. Land beliefs' DC fix first, so XFER is scored against a settled DC base.
- **Chunking.** Both read HYPER. The defect XFER would amplify is chunking's (a): pK rises on every composite attempt.
  Chunking's ablation (`no_chunks`) should be run with XFER off and on, so the two carriers of P10/T1 can be told
  apart.
- **K(t) (later, own stub).** It shares P13, the H-MOVE-like carry and the fadeout rows. It is independent of XFER's
  form.

## Suggested order (for the orchestrator)
1. Memory's transfer-relevant rule (last_prac / floor).
2. Beliefs' DC rows.
3. XFER: seeds 1–4 at the source dose first, then review.
4. Chunking redesign; it must re-check P10/T1 with XFER on.
5. Stub D (direction / interference / AND) and K(t), last.
