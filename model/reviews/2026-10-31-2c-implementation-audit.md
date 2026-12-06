# Audit: 2c implementation (in an earlier commit), 2026-10-31

Read `git show ` (response.py, world.py, patterns.py, checks.py, explore_confidence.py) against the plan, the plan review and the
PREREGISTRATION section "Instrument per harness (2c): registration". Ran `checks.py` (30 run, OK, 1 skipped). Compared the committed
JSON files with the step-3 file. Re-read Bao & Redish Table 1 independently (arXiv physics/0207069, p. 13). No full runs, no code edits.

**1. The twelve choices: implemented as registered. None is resolved toward KP-b/c without a source argument.**
- FCI_FM matches Table 1 exactly. Q5 d|abc|e, Q9 ad|bc|e, Q18 b|ae|cd, Q22 ad|bce|–, Q28 c|ade|b give keyed/lures/null
  1/3/1, 2/2/1, 1/2/2, 2/3/0, 1/3/1. With five options the blind split is 7/25, 13/25, 5/25. `lure_pick(·,5,2,3)` = 1 on Q22, so it has no null answer, as in the source.
  Recognition goes to the keyed set (`observed` with keyed/options), and kind 0 = model 1. That is Bao & Redish's model scoring, not item correctness, so it is right
  for a model-density statistic. The "correct model ≠ correct answer" sentence is on that page too.
- What moves KP-b is not a free choice. All five items go to MC (40% were CR, which has no guessing), and a blind wrong answer becomes naive in 13/18 cases instead of 1/3.
  Both follow from the source instrument. KPb_before (.629 → .748) is read on its own branch, so its move is a clean instrument effect.
- Framing (choice 2): the status quo was kept and disclosed, which is one of the review's two options. One harness-only option was not considered: "everyday traps first, filled
  with school traps". It needs no world change. It may be added as a diagnostic, but it must not decide KP-b's verdict.
- KP-a (choice 3): school CR and everyday MC5 with lures = 1 (option (a) only) follow K16 §2.1 and the review. KPa_diff moves out of its band (.017 → −.082),
  against the hypothesis. That move is informative, not an artefact in KP-a's favour.
- P4 (`fmt="cr"`, .089 → .526): the grounds are the composite bug, as the review asked. This change is a no-op when `COMPOSITE_CR = 1`, because `fmt=None` then
  already gives CR. In the adopted state, P4's move belongs to the composite fix. P4_novice under COMPOSITE_CR alone is [sealed]. The 2c-alone value is therefore a hybrid
  state: the probe is fixed but P4's own unit practice still has the bug. Do not quote .526 as the adopted value.
- RF1 (choice 4) deviates from the review: parity is by position in the trap list, not by global item index. The argument for it, a guaranteed half-and-half split, is sound, and RF1
  moves away from its band. M1/M2/M3/PS4/EE/HC1/TK/`_retrieve` follow review §4 exactly. In `_retrieve` the factor order is FAM_REC, fam, 1 − lure, as in `answer_short`.
- Process: the registration and the disclosure runs are in one commit, so "registered before any run" cannot be checked from history. The choices are source-pinned,
  so this is low risk. Next time, commit the registration first.
- The text is inaccurate in one place. It says every harness reads on its own deep-copied branch, but `kp_end` reads KP-a's arms and then `five` (KPb_strong/weak, KPbT_*, KPc) on one
  branch `b`. KP-a's changed draw counts (CR school = no elimination draws, MC everyday = more) therefore shift the stream before KP-b/c are read. KPbT and KPc
  combine the instrument effect with a re-draw. The re-draw is noise of about ±.02 (COMPOSITE_CR moved KPbT_strong by −.02), against moves of .06–.09, so the conclusion holds. Correct the sentence.

**2. Gating: correct.** Every output-changing edit reads `patterns.instrument()` (None unless `W.INSTR_2C`) or `W.COMPOSITE_CR`. These are: the instrument arguments, the EE filter and
confidence, the HC1 confidence, the `bg` branch for KP-g (taken only when the switch is on), RF1's arms, P4's `fmt`, and `_retrieve`. The ungated edits are bit-identical by construction:
`chance(4,1)` = .25, `1 − c` = .75, `lure_pick` = `1/3 + (2/3)·fr` in the same float order, `RSP.chance()` in `lb_known`, and `options=4` in `test_score`. The `(kind, p)` return touches no rng.
The JSON diff confirms the claims. 2c moves 48 statistics, all on the predicted list, and 257 → 259 keys with RF1_d_cr/mc4 added. V6C goes 1 → 3, and plumbing is unchanged.
Side note: the frozen `versions/patterns_v7c–v7i.py` import the live `world`, where `answer_kind(...) == 0` on a tuple now evaluates silently to False. They are archives; do not rerun them as they are.

**3. COMPOSITE_CR.** The fix is correct. The old line parsed as `item_mc[item] if fmt is None else (full(...) & is_short)`, so composites drawn as MC got a .25
floor and recognition from `fam[idx, 0]`. The new mask is right, and with `mc` False the composite `fam_f` and `via_recall` are inert.
The whole-run re-draw does not come from consumed random numbers at the fix site. `y = rng.random(n) < p` draws n either way. The fix changes composite p and y,
so `yesterday_acc` → gaming starts (`geometric(size=start.sum())`) diverge, and so do rapid-guessing and help decisions from `judged(p0)` and composite learning (`~guess`). After that, variable-size draws desynchronise
the stream. This is a real model change propagating chaotically, and it cannot be made draw-neutral locally. Common random numbers would need per-purpose substreams model-wide, which
is itself a full re-baseline. Do not attempt it. Attribute by (a) a placebo run at seed 0 (switches off, one extra `w.rng.random()` on day 1) to give each statistic's re-draw spread,
and (b) paired seeds 0–4 off/on. Judge P9 .226 → .180 against both before adoption, and pre-register that rule now.

**4. Tests: meaningful, with two gaps.** The switch-off tests freeze step-3 `answer_kind`/`answer_short`/`_retrieve` and the EE/HC1 confidence (the EE filter included). They would catch a regression
there, and the pass-through spy would catch a dropped `options`/`keyed`/`lures`. Gaps:
(a) `test_fci_blind_split` pins only totals, because every item has five options. Swapping lures between Q18 and Q22, or keyed between Q9 and Q5 with Q22 compensating, passes.
`INSTRUMENT["KP-b"] == FCI_FM` is tautological. Add a literal per-question test of (keyed, lures, null) against Table 1.
(b) No test covers the harness-level gating (kp_end's `bg`, RF1, P4's `fmt`, the M1–M3/TK/PS4 calls). Add a spy that runs those harnesses with INSTR_2C = 0 on the small world and asserts that every
`answer_kind`/`answer_short` `inst` and `attempt` `fmt` is None. The full-run equality was done once and its file deleted. Keep it reproducible, for example with a stored hash of the step-3 stats.
The guard regex catches exact copies only (`inst.keyed / inst.options` slips through). That is acceptable as a tripwire.

**Required before seeds 1–4.** (1) The tests in 4(a) and 4(b). (2) A seed-0 run with both switches on, because the registration's adoption check ("reproduces the seed-0 runs below") names
no file in the adopted state. (3) Correct the branch sentence (1) and state that P4's move belongs to COMPOSITE_CR in the adopted state. (4) Before adoption, the placebo spread and a
pre-registered rule for the P9 plumbing failure.

ADOPT INSTR_2C: yes with changes
COMPOSITE_CR: yes with changes
