# v8e trace: which use of value carried C4, LA and EE1 (QUEUE 4c-m3; exploration, seed 0 only)

`v8e_trace.py` runs `patterns.main()` with V8E = EXT_TRANSIENT = 1 and keeps a shadow `vc` of the base's coupled value
(it relaxes toward beta, and EXT_VAL hits stay). Each arm feeds `vc` into ONE consumer; the rest read decoupled value:
`effprac` (effort() in practice: accuracy, the guess floor tau < −1.8, gain, rush), `rate` (RATE_V), `test` (test_score's
tau), `game` (GAME_VALUE), `effprobe` (effort inside answer_short / answer_kind). `all-X` = every consumer but X. Checks:
"all" reproduces the base run bit for bit (N 500; only value readouts differ); "none" reproduces the stored v8e seed 0 at
full size exactly. Outputs `out/v8e-trace/`. Arms at full size (N 1,500), seed 0; seeds 1–4 only read from stored files.

## 1. The patterns and how far v8e moves them (stored full size, means of seeds 1–4, base → v8e; passes of 5)
| Pattern | Harness and band (source) | base → v8e |
|---|---|---|
| C4 (v5a, v7c) | `v7d_end` C4S: misconception share of errors on MC trap items, y2, by level third; bottom .20–.40, top .50–.75, gap ≥ .15 (Eedi 30% → 61%) | bottom .332 → .492, gap .236 → .103; 5 → 0 |
| LA | `la_formats`: (MC − CR) / pooled SD of 20-item scores .4–.9; disattenuated r ≥ .90 (K3-a; Breuer ≈ .65) | diff .871 → 1.082 (r 1.01 both); 4 → 0 |
| EE1 | `ee_check`: popular-wrong attraction by decile, peak in 1–2, top ≤ 1/3 bottom (Eedi M2) | top/bottom .266 → .360; 5 → 0 |
| G2 | gamed share, heavy share, partial r(gaming, post given pre) ≤ −.15 (Baker 2004) | heavy .178 → .138, partial −.146 → −.139; 3 → 2 |
| AT4 | r(mindset, post) .05–.20 (Sisk 2018) | .105 → .052; 5 → 2 |
| N2, PS4, NW-h | board bottom ≥ −[sealed]; helpless < 0 and < others; NW signs | N2_bottom −[sealed] → −[sealed] (SD [sealed]); PS4, NW-h Δ ≤ [sealed]; 4 → 2 each |

## 2. Which link carries each (seed 0, full size; base / none; band)
| arm | C4S gap | LA_diff | EE1 t/b | G2_partial | AT4_r | P8_pre_gain |
|---|---|---|---|---|---|---|
| base / none | .237 / .055 | .827 / 1.016 | .261 / .358 | −.175 / −.123 | .093 / .052 | .384 / .076 |
| effprac | **.237** | .942 | **.305** | −.151 | .088 | .238 |
| rate | .056 | .983 | **.308** | −.147 | .054 | .286 |
| test | .055 | .936 | .358 | −.147 | .061 | .115 |
| game | .076 | 1.020 | .349 | −.145 | .051 | .047 |
| effprobe | .055 | 1.016 | .350 | −.123 | .052 | .076 |
| effprac+test | .237 | **.843** | .305 | −.134 | .096 | .324 |
| all-effprac / all-rate | .063 / .237 | .903 / .882 | .296 / .312 | −.188 / −.201 | .094 / .061 | .247 / .288 |
| all-test / all-game | .237 / .208 | .909 / .848 | .261 / .261 | −.188 / −.135 | .086 / .105 | .309 / .385 |

- **C4 = practice effort, through the guess floor.** effprac alone restores it; dropping it alone loses it. Error mix
  (bottom third, `--record`): base 25.6% of errors are effort-floor guesses (tau < −1.8, which skip the misconception),
  v8e 10.5%, effprac 26.8%; the misconception share of the remaining errors is .775 / .781 / .776 (top .805 / .789).
  So C4's gradient was low-value learners guessing, not knowledge: low attainers had low value, hence low effort.
- **LA = observed-score spread, not recognition.** MC − CR is .208 (base) and .203 (v8e); the pooled SD falls .252 → .200
  (test tau SD .95 → .59; less learning fan). Practice effort (fan) and test effort (tau spread) together restore it.
- **EE1 = value's reach into learning**, redundantly: practice effort or RATE_V each suffice (the top decile corrects its
  fragments faster when value tracks attainment). The probe's own effort does nothing.
- **G2_partial needs the gaming link** (all-game fails, other leave-one-outs pass): gamers were also low-effort learners.
  **AT4** (mindset → attribution → beta → value → effort/rate): one seed's SE (≈ .026) is the effect; unresolved. N2, PS4, NW-h: noise.
- **No arm on seed 0 passes P8b (≤ .10) with any of C4, LA, EE1 or G2**: each rides on the attainment-linked effort/rate
  fan that K21 and P8b reject; re-coupling any learning-side link brings the fan back.
## 3. Are the links sourced, and what should drive each behaviour?
| Link | Introduced by | Literature: driver |
|---|---|---|
| effort = .5 value + ... | v0 docstring "effort follows value", by judgement | EVT: effort/engagement is expectancy × value (K12 1.3 TMT; F3 3.2); K25 3: effort–ach .25–.35 |
| guess floor tau < −1.8 | v0 "a very low tau is a rapid guess", judgement | control-value: over-challenge (low control/expectancy) and boredom (low value) both disengage (K9 §7; C-task 2.4–2.6 Wise) |
| RATE_V (value → rate) | v1, prompted by P7b; no source | K25 5.1: value → ach ≈ 0 (Garon-Carrier −.01/.02; Vu ns); self-concept → ach .08–.16 (K25 5.2) |
| test tau .5 value | v0; later K12 2.2–2.3 | test-day effort ≈ .1–.2 SD (Gneezy 2019); test-taking motivation reads importance and expectancy (Wise & DeMars) |
| GAME_VALUE | v5b, Baker 2004/2008 (V5-DESIGN F, I2) | value: gaming follows disliking the subject (G3, −.21 to −.26). Sourced; keep. |

So value drives what expectancy should (effort, guessing, learning rate) and none of choice or persistence (optional
practice, skipping, quitting read pi and goals); beta drives only attribution confidence, and tracks attainment too strongly (r(β, pre) .72–.77; K25 .35–.50).
## 4. Recommended v8e2 (theory first, not fitted to the lost patterns)
1. **Effort reads expectancy and value**: replace `.5 value` by a self-concept term plus a value term (EVT, K12 TMT
   product), weights set from K25's ordering (self-concept > effort ≈ value; effort–ach .25–.35), not from C4/LA/EE1.
2. **Disengaged guessing from control and value**: the guess floor (practice and tests) reads low expectancy (beta /
   judged) and low value as separate routes (K9 control-value); a knowledge route already exists (rapid guess, v7h).
3. **No value in the learning rate**: drop RATE_V's value term; if motivation enters learning at all, through beta,
   sized to K25 5.2's self-concept → achievement .08–.16, and checked against P8b (K21) before anything else.
4. **Keep value in gaming, choice and persistence** (GAME_VALUE; optional practice, skipping, quitting): Eccles & Wigfield
   2024 (F3 3.2, Meece 1990): expectancy predicts performance, value predicts choice and intentions to continue.
5. **Fix beta's over-coupling first** (QUEUE 4c-m candidate 4, the SC_V7W residual): routes 1–3 read beta, so at .75
   they would re-import the coupling v8e removed. Then re-derive support's share (the range-edge ruling).
6. **Do not chase LA or EE1 through motivation**: LA's loss is the denominator (MC − CR unchanged); EE1's top-decile
   gradient conflicts with P8b under every motivational route tried; both go to system diagnosis (knowledge-side
   misconception correction; whether LA's band should read a fan-free spread), not into v8e2.
