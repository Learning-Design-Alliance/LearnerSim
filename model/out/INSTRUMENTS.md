# Instruments per harness (QUEUE 2c audit, 2026-10-31)

Registered as PREREGISTRATION, "Instrument per harness (2c): registration"; the map is `patterns.INSTRUMENT`.

Scope: patterns.py harnesses that read answers or test scores, against `targets.bands()` (live) and,
separately, those in doubt or unbanded. Format today: `item_mc` is drawn per item (world.py:729,
MC_SHARE .6), so `answer_short`/`answer_kind` give a harness ~60% four-option MC and ~40% CR whatever
its source used ("random"). `test_score` defaults to `fmt="cr"`; `attempt` takes `fmt=`. V = verified
(quote, in the repo notes or fetched); I = inferred. "Nothing" = proposal leaves the statistic as is.

## Live bands

| harness (stats) | function | current format | source format / options / scoring | verified? | proposed |
|---|---|---|---|---|---|
| KP-b (KPb_before, KPbT_*) | `kinds_on`→`answer_kind`, 5 trap items | random | FCI force-motion cluster Q5, 9, 18, 22, 28; 5 options (A–E); choices mapped to models, expert/naive/null = 1/3/1, 2/2/1, 1/2/2, 2/3/0, 1/3/1 per item; density from raw counts, no guessing correction | V: Bao & Redish 2006 preprint Table 1; "the student probability vector is (2 2 1)T/5"; low scores from "random guessing ... cannot be distinguished" | FCI instrument: MC, options 5, keyed = expert count per item position, lure share = naive/(5 − keyed). A blind guess lands expert .28, naive .52, null .20 (not .20/.80) |
| KP-c (KPc_l1, KPc_ratio) | same `five` items | random | same FCI cluster, eigenvalues of the raw density | V (as KP-b) | FCI instrument (same reads as KP-b) |
| KP-a (KPa_intuitive; KPa_diff in doubt) | `answer_kind` on school (ctx 0) and everyday (ctx 1) traps | random | everyday arm: FCI items, MC, 5 options, ungraded, raw % ("36% choose (a)": one intuitive option on FCI 18); school arm: final-exam free-body problems, open-ended, graded | V: K16:81 "exam = school-framed, open-ended, graded; FCI = everyday-framed, multiple choice, ungraded" | school arm CR; everyday arm MC, options 5, keyed 1, one lure option (lure share 1/4) |
| KP-g (KPg_gap) | first two items of each arm in `kp_end` | random (and, after KP-a's change, CR vs MC across arms) | diSessa et al. 2004: clinical interviews patterned on Ioannides & Vosniadou; answers coded, no options | I (K1 2.2 abstract only) | read on its own branch, both framings CR, so across-framing agreement is not a format contrast |
| TK (TK_trap) | `answer_short`, trap and non-trap items | random | Sadler et al. 2013: "five-option multiple-choice test items"; item scores 0/1 in hierarchical logistic models; no correction | V: fetched full text (AERJ 50:1020, pp. 1021, 1031–32) | MC, options 5, keyed 1 |
| RF1 (RF1_d) | `answer_kind == 0` on trap items | random | Schroeder & Kucera 2022: formats coded (mixed 13, open-ended 10, MC 9, Likert 5, T/F 4, NR 3); "the type of outcome test did not significantly influence the effectiveness" (Q_b(5) = 3.76, p = .58); Hedges g on raw scores | V: PMC8784251 | fixed half CR, half MC4 by item position (not drawn); report the pure-CR and pure-MC4 d beside it |
| LA (LA_diff, LA_r) | `test_score` fmt mc / cr | forced mc4 / cr | Breuer et al. 2023: closed vs open, raw; gap "larger for true/false than for 4–5-option items"; Rodriguez 2003: r corrected for attenuation only | V: a separate programme study | nothing (MC4 sits in the source range) |
| LB (LB_ratio_k) | `test_score` fmt mc / cr, (p − .25)/.75 | forced mc4 / cr, guess-corrected | Conway et al. 1991: old/new recognition, d′, (H − FA)/(1 − FA) .61; cued recall, chance 0 | V: H2:127 | nothing; correction reads `RSP.chance(MC4)` so it follows the instrument |
| P4 (P4_novice, P4_expert) | `attempt` probe on a composite item, fmt None | random: composite items take `item_mc` too (attempt masks by `is_short` only when fmt is forced) | Tetzlaff et al. 2025 meta: posttests, mostly problem solving, mixed | I | `fmt="cr"` in the probe (a worked problem has no options) |
| Tests: P2, P8 (pre/post), P13, P3, Z1 test, Z3, G1R, G2_partial, G4_skip, B1, PH, AT4, AT5; pre for H1/N2 groups | `test_score` | forced cr | MAP Growth (P8a): adaptive, RIT scale; Z1 (Bastani 2025): paper answers, "teacher-designed rubric", normalised grade; others meta-analytic mixes of tests and grades | V: K16:130–154 (MAP), PMC12232635 (Z1); rest I | nothing: CR stands for an IRT/latent score or rubric grade (guessing not in the statistic) |
| TF, TG, IL1 | `test_score` (dist 0.9 / routine / mixed test) | forced cr | Gentner 2003: use of the principle in a negotiation; Schwartz 2011: word problems and transfer problems; Rohrer 2015: maths test problems | V (TG, K3 FULL); I (TF secondary, IL1 abstract) | nothing |
| Practice logs: P1, P5, P7, P10, T1, D1, C4S, SL1, LC, LF, G2–G4, H1, S1, Z1 practice | `attempt` via `W.logs` | random per item (the practice mix) | C4S: Eedi, "Four options, one correct"; S assumes three wrong options; C4S reads MC items only | V (a separate programme study) | nothing: practice keeps its drawn formats |

## In doubt or unbanded

| harness | function | current | source | verified? | proposed |
|---|---|---|---|---|---|
| EE1–EE3 (EE2 in doubt; EE1, EE3 checks) | `answer_kind`, MC trap items only; confidence `judged(RSP.observed(p, True))` | MC4 on the drawn-MC subset | Eedi: four options, one correct; confidence 0–100 | V | all trap items MC4 (Eedi has no CR items); confidence from the p the answer used (below) |
| HC1 (plumbing) | `answer_kind` before and after `correct_error`; confidence raw logistic | random | Butterfield & Metcalfe 2001: generated answers to Nelson–Narens general-information questions, 7-point confidence; retest secondary ("produce three responses", mark one) | V (secondary: search excerpt of a Metcalfe-lab paper; short-answer general-knowledge questions, 7-point confidence; review 2026-10-31) | CR at first answer and retest; confidence from the observed p |
| M1, M2, M3 | `answer_short` (`first_answers`) | random | M1: ConcepTests (Crouch & Mazur 2001; Smith et al. 2009), MC, options not read; M2: Tudge, balance-beam prediction (3 outcomes); M3: Becker 2017 numeric estimates | I | M1 MC4 (option count unread: the default 4); M2 MC, options 3 (format principle); M3 CR (registered 2026-10-31) |
| PS4 (check) | `answer_short`, 10 non-trap items | random | Diener & Dweck 1978: "a three-dimension, two-choice discrimination problem" (JPSP 36, p. 453); outcome is strategy class, so MC2 matches the answer format only | V (review 2026-10-31) | MC, options 2; PS4 stays a check |
| PS1, PS2 | `attempt` (skill builder) | practice mix | ASSISTments skill builders (practice) | I | nothing (practice) |
| LD, LE, SP1 | `attempt` fmt forced; `test_score` cr | forced | Smith & Karpicke 2014 (SA vs MC practice, SA final); Pan & Rickard 2018 mixed; Cepeda 2008 recall | V/I (K3 abstracts) | nothing |
| LDf, SP1f (registered, not in `bands()`) | `_retrieve`, MC practice `RSP.observed(p, True, FAM_REC)` | recognition = FAM_REC alone | as LD/SP1 | I | full rule: FAM_REC × fam[k] × (1 − lure[item]), MC4 |

## The three lines off the full rule

- `_retrieve` (patterns.py:1182): MC recognition with FAM_REC only. Put it on the rule every MC answer
  uses: `RSP.observed(p, True, W.FAM_REC, b.fam[every[who], k], 1 - b.lure[items[who]])`, with `k`
  passed from `_facts`. Moves LDf_* only (SP1f is CR).
- EE confidence (patterns.py:1242): `judged` sees `RSP.observed(p, True)` with p a bare logistic (no
  idio, effort, `respond`, recognition), while the answer uses the full rule. Return the observed p from
  `answer_kind` and judge that (as `answer_short` judges its own p). Moves EE3 only; kinds are unchanged.
- HC1 confidence (patterns.py:1085): raw logistic, no format. Same fix; on CR the observed p is q.
  Moves HC1_high/low and which errors fall in each third.

## Side findings (not proposed here)

- `attempt` with `fmt=None` scores composite items as MC 60% of the time, and their recognition uses
  component 0's familiarity (`k_c = 0` for composites, world.py:1121–1124). Practice, so out of 2c's
  scope, but P4 reads it; the P4 row avoids it with `fmt="cr"`.
- The FCI cluster is everyday-framed, while KP-b/c's `five` items mix both framings (`trap_items[:5]`).
- The review's "FCI chance .20" holds for a right/wrong score; under Bao–Redish's model scoring the
  expert chance is .28 (two expert options on Q9 and Q22), so `keyed` matters, not just `options`.
