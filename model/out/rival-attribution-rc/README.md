# AT4_r single-mechanism test (attribution-persistence): result

Test: `rival_attribution_rc.py`, frozen at an earlier commit. Registered at an earlier commit (`registration.json`). The base
world was re-pinned identical to the frozen world.py (out/audit/at4r-p8-register-2026-11-11.md). The selftest passed
at the pinned commit. The run started 07:43 UTC on 12 Nov and finished at 10:24 UTC (2.7 h), inside the 7-h stop. Counted
seeds 148-157 (10 worlds, N 1,500, paired across arms). The refit used spent seeds 0-4. Aggregates: `fit.json`,
`RESULT.json`, `intervals.json`, `gate-*.json`.

**Study verdict: NO COMPARISON (full model not reproduced).**

| question | verdict (registered string) |
|---|---|
| Q1 | NOT REPRODUCED: AT4_r below band (full model; I = [sealed]) |
| Q2 path_quit (primary) | OUT OF BAND WITHOUT A SIGNED SHIFT (shift +0.003, paired z +0.8, I 6.85) |
| Q2 path_sc | MOVED, FULL MODEL NOT REPRODUCED (shift +0.077, paired z +21.1, I 10.32) |
| Q2 path_val | OUT OF BAND WITHOUT A SIGNED SHIFT (shift -0.001, paired z -0.3, I 6.37) |
| Q2 bundle | MOVED, FULL MODEL NOT REPRODUCED (+0.079, z +20.3; seven constants, not specific; wiring check) |
| Q2 msw0 | MOVED, FULL MODEL NOT REPRODUCED (+0.078, z +16.1; wiring check) |
| Q3 R1 | RIVAL REPRODUCES AT4_r EQUALLY WELL AT SOME LOADING (7 of 84 grid points; a reproduction set, not a prediction) |
| Q3 R2 | RIVAL DOES NOT REPRODUCE AT4_r (min I [sealed] at rho [sealed], below band) |

Means with 95% t intervals over the 10 counted seeds:
- **The full model.** AT4_r [sealed] [[sealed], [sealed]] against the staged band [[sealed], [sealed]]. The cut I <= 3 accepts about
  [.14, .25]. The live sign check reads positive. The attenuated readings, sqrt(.70) and sqrt(.80), are further below
  the band (I 7.35 and 7.08).
- **The paths.** The ability-attribution-to-quitting path (path_quit, the mechanism's named persistence path) carries
  none of the correlation: full minus arm .003 [-.005, .010]. The external-attribution path carries none either:
  -.001 [-.007, .006]. The self-concept, avoidance and effort path (path_sc) carries all of it: .077 [.069, .085],
  leaving -.014 [-.035, .008]. Cutting mindset's input (msw0) or the seven-constant bundle gives the same: about 0.
- **The rivals.** R1 at base constants passed every tuned row in stage A (fit.json). Its reproduction set is the
  updating formations at loadings .20-.30 (half-lives 180, 60 and 20 attributed days). For example, H 180 at rho .25
  gives .185 [.163, .208]. R1 at H inf (the entry common cause) peaks at .119 [.101, .137], and R2 (home) at .118
  [.100, .136]. Neither reaches the band.

What it means, in plain terms:
- The full model's mindset-maths correlation is about a third of the size the source reports. The test therefore
  cannot compare the mechanism with its rival on this target, and its Q2 readings do not count as necessity.
- Inside the model, the correlation runs through attributions moving self-concept, avoidance and effort, not through
  quitting. That is not the path the mechanism names.
- A reverse-causation world, where mindset tracks recent success and does nothing, reaches the band at a loading the
  tuned rows do not identify. A static common cause, whether entry attainment or home, does not.
- AT4_r is one concurrent correlation. The test can show the forward and reverse accounts are indistinguishable on it,
  not which way causation runs. AT4_r and AT5_d share a source (Sisk et al. 2018) and count as one source in any core.
- The current base carries a selection on AT4 under its old band (docstring disclosure). This miss is consistent with
  the earlier v8h reading (.061, items.ndjson at4-r-miss).
