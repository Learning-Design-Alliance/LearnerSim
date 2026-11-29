# Consolidation report

Base: 5 seeds. A pattern counts as **carried** by the base if it passes on every base seed, **fragile** if on some. For each ablation (2 seeds), a carried pattern **lost** on both seeds, or a pattern **gained** on both, is listed.

## Base pass rates

| Pattern | Base seeds passing |
|---|---|
| P1 | 5 / 5 |
| P10 | 0 / 5 |
| P11 | 5 / 5 |
| P12 | 0 / 5 |
| P2 | 0 / 5 |
| P3 | 5 / 5 |
| P4 | 0 / 5 |
| P5 | 0 / 5 |
| P6 | 5 / 5 |
| P7 | 0 / 5 |
| P8 | 0 / 5 |
| P9 | 4 / 5 |
| ee:EE1 | 5 / 5 |
| ee:EE2 | 0 / 5 |
| ee:EE3 | 5 / 5 |
| v5a:C4 | 5 / 5 |
| v5a:D1 | 0 / 5 |
| v5a:T1 | 0 / 5 |
| v5a:Z1 | 0 / 5 |
| v5a:Z3 | 0 / 5 |
| v5b:G1 | 0 / 5 |
| v5b:G2 | 2 / 5 |
| v5b:G3 | 4 / 5 |
| v5b:G4 | 0 / 5 |
| v5b:H1 | 3 / 5 |
| v5b:S1 | 5 / 5 |
| v5c:M1 | 0 / 5 |
| v5c:M2 | 3 / 5 |
| v5c:M3 | 5 / 5 |
| v5c:M4 | 0 / 5 |
| v5c:PH | 0 / 5 |
| v5c:TK | 5 / 5 |
| v5d:B1 | 0 / 5 |
| v5d:B2 | 0 / 5 |
| v5d:N1 | 5 / 5 |
| v5d:N2 | 4 / 5 |
| v5d:W1 | 0 / 5 |
| v6a:IL1 | 0 / 5 |
| v6a:IL3 | 5 / 5 |
| v6a:LA | 0 / 5 |
| v6a:LB | 0 / 5 |
| v6a:LC | 0 / 5 |
| v6a:LD | 3 / 5 |
| v6a:LE | 0 / 5 |
| v6a:LF | 5 / 5 |
| v6a:TF | 5 / 5 |
| v6a:TG | 5 / 5 |
| v6b:AT2 | 0 / 5 |
| v6b:AT3 | 5 / 5 |
| v6b:AT4 | 5 / 5 |
| v6b:AT5 | 2 / 5 |
| v6b:PS1 | 0 / 5 |
| v6b:PS2 | 0 / 5 |
| v6b:PS4 | 5 / 5 |
| v6c:KP-a | 0 / 5 |
| v6c:KP-b | 5 / 5 |
| v6c:KP-c | 0 / 5 |
| v6c:KP-g | 5 / 5 |
| v6d:NW-a | 0 / 5 |
| v6d:NW-c | 0 / 5 |
| v6d:NW-h | 3 / 5 |
| v6d:NW-i | 1 / 5 |
| v7c:C4 | 5 / 5 |
| v7c:KP-a | 0 / 5 |
| v7c:KP-b | 5 / 5 |
| v7c:RF1 | 0 / 5 |
| v7d:C4t | 0 / 5 |
| v7d:KP-a | 0 / 5 |
| v7d:RF1 | 0 / 5 |
| v7d:SL1 | 2 / 5 |
| v7e:C4m | 0 / 5 |
| v7e:RF1 | 0 / 5 |
| v7e:SL1 | 2 / 5 |
| v7f:IL1 | 0 / 5 |
| v7f:P13 | 5 / 5 |
| v7f:SP1 | 3 / 5 |
| v7g:B2r | 5 / 5 |
| v7g:NW-a | 0 / 5 |
| v7h:C4m | 0 / 5 |
| v7h:IL1 | 0 / 5 |
| v7h:P13 | 5 / 5 |
| v7h:RG1 | 2 / 5 |
| v7h:SP1 | 3 / 5 |
| v7i:IL1 | 0 / 5 |
| v7i:LD | 3 / 5 |
| v7i:LE | 0 / 5 |
| v7i:P13 | 5 / 5 |
| v7i:SP1 | 3 / 5 |
| v7j:AT2 | 0 / 5 |
| v7j:AT3 | 5 / 5 |
| v7j:AT4 | 5 / 5 |

## What each mechanism carries

Lost and gained follow the registered rules. Two columns are added after the runs: *lost on either seed* (the registered pruning test) and *gained from absent*, a pattern passing on at most 1 of 5 base seeds that passes on both ablation seeds. Fragile patterns pass on both seeds of most ablations by chance, so the plain gained column is mostly noise.

| Removed | Lost (both seeds) | Lost on either seed | Gained from absent | Gained (any non-carried) |
|---|---|---|---|---|
| v7h's spacing rule replaced by v7f's (`space_v7f`) | v5c:M3, v6c:KP-b, v7c:KP-b | v5c:M3, v6c:KP-b, v7c:KP-b, v7f:P13, v7h:P13, v7i:P13 | v6a:LA, v6c:KP-c | P9, v5b:G2, v5b:H1, v6a:LA, v6c:KP-c, v7d:SL1, v7e:SL1, v7h:RG1 |
| spacing (half-lives fixed at teaching) (`space_off`) | v6c:KP-b, v7c:KP-b | v6c:KP-b, v7c:KP-b | v6a:LA | v5b:G2, v5b:H1, v6a:LA, v6d:NW-h, v7h:RG1 |
| mutualism coupling between components (`no_coupling`) | — | v6c:KP-b, v7c:KP-b | — | P9, v5d:N2, v7h:RG1 |
| component forgetting (`no_forgetting`) | v6c:KP-b, v7c:KP-b | P1, v6c:KP-b, v7c:KP-b | v6a:LA, v6d:NW-i | v5b:H1, v6a:LA, v6d:NW-i, v7h:RG1 |
| intuitive fragments (`no_misconceptions`) | v6c:KP-b, v7c:KP-b | v6c:KP-b, v7c:KP-b | — | P9, v5b:H1, v5d:N2 |
| confusion between neighbouring components (`no_discrimination`) | v6a:IL3 | P1, v6a:IL3 | — | P9, v5c:M2, v7h:RG1 |
| transfer span / noticing (`no_span`) | v6a:TF, v6a:TG | v6a:TF, v6a:TG | — | P9, v5b:H1, v5d:N2, v7d:SL1, v7e:SL1 |
| recognition by familiarity (`no_familiarity`) | v6c:KP-b, v7c:KP-b | v6c:KP-b, v7c:KP-b | v6a:LA, v6d:NW-i | P9, v6a:LA, v6d:NW-i |
| known state with small slip (`no_known`) | — | — | — | v5b:G2, v5c:M2, v5d:N2 |
| option elimination (`no_elimination`) | v5a:C4, v6c:KP-b, v7c:C4, v7c:KP-b | v5a:C4, v6c:KP-b, v7c:C4, v7c:KP-b | ee:EE2 | ee:EE2, v5c:M2, v5d:N2 |
| goal effects on behaviour (`no_goals`) | v5a:C4, v7c:C4 | v5a:C4, v6a:IL3, v7c:C4 | — | P9, v5d:N2, v7h:RG1 |
| attribution consequences and quitting (`no_attribution`) | v5a:C4, v6b:AT3, v6b:AT4, v6c:KP-b, v7c:C4, v7c:KP-b, v7j:AT3, v7j:AT4 | v5a:C4, v6b:AT3, v6b:AT4, v6b:PS4, v6c:KP-b, v7c:C4, v7c:KP-b, v7j:AT3, v7j:AT4 | v5b:G4 | P9, v5b:G4, v5d:N2, v7h:RG1 |
| belonging and identity effects (`no_belonging`) | v5a:C4, v7c:C4 | P1, v5a:C4, v7c:C4 | v5b:G4 | v5b:G4, v5c:M2, v5d:N2, v6d:NW-h |
| peer help (`no_peers`) | — | — | v6d:NW-i | P9, v5c:M2, v6d:NW-h, v6d:NW-i |
| parental help (`no_parents`) | — | — | — | v5b:H1 |
| teachers' work on misconceptions (`no_teacher_refute`) | v6c:KP-b, v7c:KP-b | P1, v5a:C4, v6c:KP-b, v7c:C4, v7c:KP-b | v6d:NW-i | v5b:G2, v5b:H1, v6d:NW-i |
| persistent state and engagement episodes (`no_state`) | — | — | — | P9, v5b:H1, v5c:M2, v5d:N2 |
| rapid guessing (`no_rapid`) | — | — | — | P9, v7d:SL1, v7e:SL1 |
| task-class knowledge growth (`no_task_class`) | — | — | P5 | P5, v5b:H1, v5d:N2, v6a:LD, v7i:LD |

**Pruning candidates** (support nothing, lose nothing on either seed): `no_known`, `no_peers`, `no_parents`, `no_state`, `no_rapid`, `no_task_class`.
