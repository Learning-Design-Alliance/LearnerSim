# D0043 Report-only readouts for six rival families, and a log column for where help requests go

Recorded 3 Dec 2026. Proposed and tested by an agent for the maintainer, so that the rivals these statistics tell
apart can be read on the model; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Every key is
report-only and draws nothing: no existing statistic moves, no band, target or fast target is edited, and no key is
scored. A key becomes a target only with a registry entry and its own band review.

**The log gains one column.** `world.attempt` records where each help request went, as `ask` (int8: 0 none, 1 the
teacher or the system, 2 a classmate). It is set from values the attempt already computes and draws nothing. It is a
simulator log field, not part of the contributor data shape (`steward/schema.json` is unchanged).

**Keys.**
- `H_peer_share`: the share of help requests in the taught domains that go to a classmate (peer-help-networks: the
  teacher-only rival and the null send none; Araya & Gormaz 2021 report about .75). `H_r_ask_map`, `H_r_ask_pap`,
  `H_r_ask_pav`: r across learners of the year-2 maths request rate with each goal at the start of year 2 (Huet et al.
  2011 report r(performance-approach, help use) -.23 to -.32, which the model has no term for).
- `EX_gap_map`, `EX_r_expl_pap`, `EX_explain_share`, `EX_n_elig`, only under the existing world switch `EXPLAIN_LOG`
  (off; draw-free): the explaining rate of mastery-oriented helpers minus the others', and r with the helper's
  performance-approach goal, over eligible peer-help events (the explain-goal-gate and explain-competence-rate rivals).
- `AE_r_map`, `AE_r_pap`, `AE_r_val`, `AE_r_beta`, `AE_r_tsup`, `AE_r_bel`, `AE_partial_tsup`: weekly r of agentic
  engagement with the states the weekly update sets it from, and its partial slope on teacher support (the ae-* rivals
  of belonging-identity; Reeve 2013, Study 3). The weekly records come from a read-only wrapper on the main world.
- `V8_lag_Q`, `V8_lag_Q_end`: value-achievement's R1 (value as a year-long average of competence information) as lag
  ratios of correlations; a readout's reliability cancels in each ratio.
- `PS_stop_or_easy_hard`, `PS_stop_easy`, `PS_stop_hard`, with positivity counts `PS_n_easy_err`, `PS_n_hard_err`,
  `PS_item_p_max`: the error-run-quitting rival's statistic, a Mantel-Haenszel odds ratio of stopping after an easy
  against a hard error within learner and error run. On the release base no item reaches the source's easy cut (p .8),
  so the odds ratio and the easy share are NaN there: unanswerable at that cut, not null.
- `V8_P_stab_13w`, `V8_r_P_ae_t1`: perceived support's 13-week stability and its relation to engagement in week 2
  (Matos, Reeve, Herrera & Claux 2018 report beta .55-.59 and r .42), a lead for TS_AE, RHO_TS and V8E_ICC jointly.

**Test.** `checks/test_readouts.py`, 20 of 20: each key against exact correlations built from orthonormal vectors,
constructed events or constructed logs (H_peer_share leaves out untaught domains; the AE partial slope recovers a planted
.3; the Mantel-Haenszel ratio equals a hand count of 9.75; with no easy item the positivity counts read 0 and the ratio
NaN), and on a built world `ask` is logged on every row with values in {0, 1, 2}. With `EXPLAIN_LOG` on, no existing
statistic of the fast world moves.

**Checks.** Fast tier, reference regenerated: 21 statistics added, none changed or removed; RULE, BASE, IDENTITY (461
of 461 exact), PLANTS, TARGETS 43 of 43 pass. State-estimator smoke passes. Reference SHA-256
99a924cdce0bacf5b6cd32da848cf2111f5644b43f34eaeb1412c7c65350193d. The release base is unchanged.
