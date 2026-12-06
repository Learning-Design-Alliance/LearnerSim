# Chunking: interactions with the other audit areas (lead draft, 4 Nov 2026)

What the chunking changes (§4.i of out/audit/chunking.md: pK grows only with use; rich tasks contract chunks; and the
`no_chunks` ablation) would move, and which mechanisms in the coupling, memory and beliefs areas share those
statistics. Numbers are from one spent seed (0, N 500, exploration); "moves" means the trace showed a change larger
than the stated noise, not a verdict.

## 1. Statistics the chunking changes move

| Statistic | Route through the code | Seed-0 evidence (base → `use`) | Notes |
|---|---|---|---|
| P4_novice, P4_expert | composite (3,4) science probe; the chunked route has no unautomated elements for assistance to remove (world.py l.1385) and halves practice on automated components (l.1573) | .189 → .449; −.013 → +.094; `no_chunks`: .091, **+.364** | the largest mover; the chunk route carries P4's whole expert-reversal direction |
| route share, formed chunks, formation day | pK update l.1590–1592 | .121 → .050; .100 → .055; day 117 → 233 | internal states |
| composite practice accuracy | the chunked route is .66 accurate, the worked route .23 | route share halves | feeds week_correct, so beliefs (§2.3) |
| component gains from composite practice | gain ∝ exp(−GAMMA_L · overload) (l.1543); the chunked route's overload ≈ 0 | not measured directly | feeds θ, so every test statistic and the general factor |
| LF_rt | short items only; θ is lower or later under the fix | −[sealed] → −[sealed] (band ≤ −.10) | still passes; .06 from its edge |
| P10, T1 | event lists keyed on chunk_day and disc_n | inside noise | readouts in doubt (FAILING-TRIAGE) |
| D1 | item size regressor, unchanged by chunking | .424 → .418 | does not move |
| P5, P6 | rich_score only (change 2) | P5 .474 → .466; P6 .488 → .476 | nearly inert today |
| P2_achievement | through θ: PROF_RATE ×0.5 moves it .829 → .799 (out/SENSITIVITY.md l.9) | not read in this trace | shared with coupling and memory |

## 2. Shared mechanisms

### 2.1 Load and capacity (with the response area and coupling)
Chunking acts on performance and learning **only through load**: one automated element in place of several, and
item_ext dropped (l.1367). `capacity()` (l.757) rises linearly with days (+0.25 per 180 days) for everyone, so a fixed
task's overload falls with time with or without chunks. A chunk change and a capacity change therefore move the same
P4 and composite statistics, and they cannot be told apart in P4 alone. GAMMA_L (learning) and GAMMA_R (response) are
the shared coefficients; any re-sizing of either (the response area, ordering item 5) changes what the chunk route is
worth. **Order:** chunking's correction before any re-sizing of GAMMA_L/GAMMA_R or capacity, or the size is fitted to
the defect.

### 2.2 Coupling
- Composite practice trains all the hyperedge's components (0.7 × gain, l.1574), and the chunked route trains them
  more (lower overload). Co-practice is therefore a route by which components move **together** that is not coupling:
  it produces cross-component correlation within a hyperedge, the same signature the coupling area reads as M's effect
  and the same one D(K55) near transfer would read. A coupling trace that does not hold chunking fixed (or run under
  `no_chunks`) attributes some within-edge co-movement to M.
- The redesign's relation state ρ (chunking §4.ii) is the second candidate, beside directed coupling, for "knowing A
  helps B": transfer of a relation to a new combination versus transfer of a level along M. K55-a (near transfer to an
  untaught neighbour) is a coupling test; transfer to a novel recombination is a relation test. They need separate
  instruments, and a joint data request (DataShop step logs, XES3G5M triples) should serve both.
- `HYPER` is within-domain and adjacent (components q, q+1, ...); the coupling M is within-domain too. The two
  structures overlap by construction, which is a confound for any identifiability reading of either.

### 2.3 Beliefs
Weekly self-concept reads class-referenced **practice accuracy** (week_correct, l.1873; BETA-TRACE: β ≈ 90% a 10-week
moving average of it). Composite attempts are 30% of practice in a domain once hyperedges are available (choose(),
composite_share .3), and the chunked route triples their accuracy (.66 vs .23). So the chunk correction lowers practice
accuracy and delays its rise for learners who chunk, which moves β and through β value (V8F_CS) and attribution: the
DC rows and P2_self_concept are exposed. The beliefs area's "perceived performance from grades" fork (b) would cut this
path; the order matters. **Chunking's correction should run on the same base as the beliefs candidate, not before and
after it**, or the DC-row change is double counted.

### 2.4 Memory
- Composite attempts write component spacing (`space()`, l.1578) and last_prac (l.1579), so a route change does not
  change forgetting directly (spacing reads attempts, not routes). The chunked route's learning gain is larger, so θ's
  peak, FLOOR_FRAC's floor and decay_to's targets shift up for chunkers.
- No chunk state forgets: disc, pK and prof are permanent within a cycle and cleared only at a cycle reset (l.2105–2110).
  The summer gap (SUMMER_DAYS 84) forgets components but leaves chunks intact, so a chunked edge after summer answers at
  mean(θ)·prof with a lower θ and an untouched pK. Whether chunks decay (Argote et al. 1990, theory.md l.201) is a
  memory-area question as much as a chunking one. Rickard's item-specific retrieval is already the memory area's
  per-item stability S; the redesign keeps the two separate (§4.ii).

### 2.5 LA, LF and P4 together
LA (MC vs CR) and LF (fluency after accuracy saturates) read short items only, so chunking reaches them only through θ;
neither is a chunk test. P4 is the one sourced pattern that reads the chunk route directly (Tetzlaff et al. 2025:
+.51 / −.43), so it is the guard most likely to move and the one any correction or redesign has to name in advance.

## 3. Proposed order (for AUDIT-INTERACTIONS.md)
1. `no_chunks` ablation on the consolidation seeds (no change to the model; tells the other areas what chunking
   carries in their statistics).
2. Chunk correction (§4.i) before any re-sizing of GAMMA_L, GAMMA_R, capacity or the coupling scale.
3. With the beliefs candidate on one shared base; DC rows read once.
4. The relation-state redesign only after the data and literature strand it names exist; coordinate its data request
   with coupling's K55 work.
