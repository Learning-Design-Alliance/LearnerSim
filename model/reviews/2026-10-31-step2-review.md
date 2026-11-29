# Review: response model, step 2 (recognition in single answers), 2026-10-31

Independent review of the DRAFT at the end of [PREREGISTRATION.md](../PREREGISTRATION.md) and in an earlier commit (`world.py`:404, 1435-1438).
`checks.py` run: 14 tests, OK (1 skipped, SLOW). Line numbers are the current working tree.

**1. Same rule as `attempt` and `test_score`? Yes.** `RSP.observed` (response.py:20-28) forms rec = (1 − q)·f1·f2·…
`attempt` passes one factor `fam_f = FAM_REC · fam[idx, k_c] · (1 − lure[item])` (world.py:1123, 1138); `test_score`
passes `FAM_REC, fam[n, k], 1 − lure` (1824); `answer_short` passes `FAM_REC, w.fam[idx, k], 1 − w.lure[item]` (1436).
Same factors, units (fam in [0, 1], world.py:792; lure U(0, 1) per item over all n_items, 801) and indices:
`k = item // ITEMS_PER_COMP` is the component index used for `theta` two lines up (1430), `idx` is a learner
array, so `w.fam[idx, k]` has shape (len(idx),) and broadcasts against the scalar `item_mc[item]`. No indexing bug.
The multiplication order matches `test_score` exactly; `attempt` pre-multiplies its three factors, so it agrees to
rounding (~1 ulp), not bit for bit; "same order as `attempt`" should read "as `test_score`". `notice` (span) is in
`attempt` but not `answer_short`; it is irrelevant here, since applied items are constructed response (798).

**2. Random draws and reach. Clean.** `answer_short` still draws one `rng.random(len(idx))` (1439); `judged` (820)
and `intuitive_fires`/`fires` draw nothing. `discuss_pairs` (1493, 1499) and `revise` (1480) draw fixed-size arrays,
whatever y or c. Every caller works on `W.branch(w)`, a deep copy including the generator (world.py:1898;
patterns.py m1_m2_discussion 405, m3_central 453, tk_teacher 545, ps4_helpless 904), and checks.py's
`test_branch_is_independent_and_replays` passes. Not disclosed: the change also raises the judged confidence `c`
on MC items (`judged(w, idx, d, p)`, 1441), which feeds the SWITCH_K pull in `discuss_pairs`/`revise`. That matches
`attempt` (judged on `p0`, 1147) and is correct, but the draft should say so.

**3. Code grounds? Justified.** v6a states recognition for every multiple-choice answer, with no exception
([PREREGISTRATION.md](../PREREGISTRATION.md):216-219, 236); `answer_short` kept its v5d form when v6a added familiarity (versions/world_v5d.py
vs world_v6a.py, both `0.25 + 0.75 q`); the old comment called it "queued: response model, step 2"; PROCESS.md:33-37
names the omission a defect. No entry argues it was a modelling choice. Harness formats: `concept_items`
(patterns.py:379) and the TK/PS4 item sets take items of one component whatever their format (MC_SHARE = 0.6,
world.py:426, 728). Using each item's own `item_mc` is adequate for this change: `observed` never applies
recognition to constructed response, so no harness can wrongly get it. That the harnesses mix formats at all,
whatever the source used (M3's source is numeric estimation, Becker 2017, already in doubt, targets.py:22), is a
pre-existing fidelity question, not a reason to withdraw. The principle "one learner answering one item should
not depend on which harness asks" overreaches: `answer_kind` (world.py:1453; RF1, HC1, EE, density harnesses)
still answers without recognition or `RSP`, and `ee_check` hard-codes `0.25 + 0.75 * p` (patterns.py:1183), which
checks.py's guard (world.py only) misses.

**4. Seed-0 numbers. Right, but "every other statistic is identical" is wrong as written.** Base equals
`out/reference-n500-seed0.json` byte for byte. Every disclosed value rounds correctly; verdict 2 of 10 both;
checks M1, M2, PS4 False and M3, TK True in both. Also moved, all inside the four harnesses and undisclosed:
M1_gain_low/mid/high .101/.117/.080 → .103/.110/.074 (middle bin still largest), M1_n_low/mid/high 123/222/5 →
99/244/7, M1_switch_wr .1774 → .1777, M2_rw/M2_wr 530/1014 → 558/1023, M3_pairs −.168 → −.167, TK_other −.0041 →
−.0037. Every statistic outside these harnesses is identical. The step-2 file has seven M4N_* keys the base lacks
(it was run with patterns.py after an earlier commit); the file does not record how the switch was set.

**5. Adoption plan. Mostly complete; four gaps.** It follows the guess-floor precedent (new reference, wt500
seeds 0-4, full seeds 0-8, `*-prestep2`, ablations re-run). Missing: (a) the exactness check that precedent made
(code with the default flipped reproduces the step-2 exploration run on every shared statistic); (b) a checks.py
guard that `answer_short`, `attempt` and `test_score` give the same p for the same learner and MC item;
(c) the in-flight v8a redraft restates `answer_short`'s chance without recognition
(reviews/v8a-calc/r2/null_r2.py:35, loop_r2.py:42) and must be re-derived or justified; (d) outputs that report
M1-M3, TK or PS4 (status, diagnostics, history/wind-tunnel summaries) are marked pre-step-2 until re-run.

**Verdict: PASS WITH CHANGES** (1) replace "every other statistic is identical" with the full list of moved
in-harness statistics and "every statistic outside these four harnesses is identical", noting the M4N_* keys;
(2) disclose the confidence channel; (3) scope the principle to `answer_short`, naming `answer_kind` and
patterns.py:1183 as not yet on `RSP` (queue as step 3); (4) add (a)-(d) to the adoption plan; (5) optional:
"same order as `test_score`".
