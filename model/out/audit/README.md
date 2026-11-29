# Equation audit: area leads (started 4 Nov 2026)

Four leads analyse in parallel, and model changes go in one at a time. Each lead writes only its own files:
- `out/audit/<area>.md`: the audit section, plus a stub DRAFT (not in [PREREGISTRATION.md](../../PREREGISTRATION.md));
- `out/audit/<area>-interactions.md`: the statistics its change would move, and which other areas' mechanisms share
  them.

The orchestrator merges the interactions into `out/AUDIT-INTERACTIONS.md`, sets the implementation order, and commits.
Areas:
- **coupling** (M, L, mutualism growth, the ceiling K(t));
- **chunking**;
- **memory** (half-life, spacing, failure shrink, decay_to, forgetting floor);
- **beliefs** (self-concept, value, attribution; the DC rows blocking v8f r5).

Rules for the leads:
- PROCESS §13 (rules 8, 8b, 8c, 9, 10).
- **No edits to world.py, patterns.py, targets.py or score.py.**
- **No commits.**
- **Traces only on spent seeds** {0, 1, 2, 3, 4, 9} at N 500, at most 2 processes at once (the machine has 4 cores and
  four leads). **Never seeds 32–41.**
- Never anything under the programme's private research folder.
