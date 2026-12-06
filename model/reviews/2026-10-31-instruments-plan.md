# Plan: instrument per harness (QUEUE 2c), 2026-10-31 — DRAFT, not run

Evidence and per-harness table: `out/INSTRUMENTS.md`. Code is not edited; this is the change to draft.
**response.py** (one rule, option count added; defaults reproduce today bit for bit, since 1/4, 3/4,
1/3 and 2/3 are formed by the same float operations):
```python
@dataclass(frozen=True)
class Instrument:            # how a harness's items are answered; None = the item's drawn practice format
    mc: bool; options: int = 4; keyed: int = 1; lures: int = 1   # keyed: options scored right
CR, MC4, MC5 = Instrument(False), Instrument(True), Instrument(True, 5)
FCI_FM = (Instrument(True, 5, 1, 3), Instrument(True, 5, 2, 2), Instrument(True, 5, 1, 2),
          Instrument(True, 5, 2, 3), Instrument(True, 5, 1, 3))   # Bao & Redish 2006 Table 1, Q5-Q28
def chance(options=4, keyed=1): return keyed / options
def observed(q, mc, *recognition, options=4, keyed=1):   # body unchanged with c = chance(options, keyed)
    ...; return np.where(mc, c + (1 - c) * (q + rec), q)
def floor(mc, options=4, keyed=1): return np.where(mc, chance(options, keyed), 0.0)
def lure_pick(frac, options=4, keyed=1, lures=1):        # P(a wrong MC answer is the lure)
    n = options - keyed; return lures / n + (n - lures) / n * frac
```
`CHANCE_MC = chance()` stays for practice and `attempt`.
**world.py** (practice untouched; `item_mc` still drawn, so no random stream moves in the main world):
- `answer_short(w, idx, d, item, inst=None)` and `answer_kind(w, idx, d, item, inst=None)`: when `inst`
  is set, use `inst.mc` and pass `options/keyed` to `RSP.observed`; the elimination branch tests
  `inst.mc` and draws with `RSP.lure_pick(frac, ...)` instead of `1/3 + 2/3 * frac`. `answer_kind`
  also returns the observed p (`(kind, p)`, callers updated), so EE and HC1 judge the p they answered.
- `test_score(..., fmt="cr", options=4)` passes options to `observed`/`floor` (no harness changes it).
- `attempt` is not changed.
**patterns.py**: one map `INSTRUMENT = {"KP-b": FCI_FM, "KP-c": FCI_FM, "KPa-school": CR,
"KPa-everyday": Instrument(True, 5, 1, 1), "KP-g": CR, "TK": MC5, "RF1": (CR, MC4) alternating by item,
"EE": MC4, "HC1": CR, "M1": MC4, "M2": Instrument(True, 3), "M3": CR, "PS4": Instrument(True, 2)}`
read by each harness; KP-g on its own branch; P4's probe `fmt="cr"`; `lb_known` corrects with
`RSP.chance()`; `_retrieve`, EE and HC1 confidence on the full rule (INSTRUMENTS.md, last section).

**checks.py** (by its owner): extend the format-formula guard to the new helpers; add (a) defaults
reproduce today's `observed`, `floor` and elimination bit for bit; (b) `answer_kind(inst=MC4)` on a drawn-MC
item equals the default; (c) a harness's p does not depend on the item's drawn `item_mc` once `inst` is set.

**What moves.** KPb_before, KPbT_*, KPc_l1/ratio (guesses go naive [sealed], expert [sealed]), KPa_intuitive
(and KPa_diff), KPg_gap, TK_trap/TK_other, RF1_d, P4_novice/expert; unbanded: EE1–EE3, HC1, M1–M3, PS4,
LDf. **Nothing** for practice-log harnesses (C4S included), the CR tests (P2, P3, P8, P13, Z1, Z3, G1R,
G2, G4, B1, PH, AT4, AT5, TF, TG, IL1, LD, LE, SP1, SP1f) or LA/LB. Exactness check: with every `inst`
unset the step-3 file is reproduced; every statistic outside the moved list is identical.
**Registration text (DRAFT for [PREREGISTRATION.md](../PREREGISTRATION.md)):**
> *Instrument per harness (2026-10-31, before any run).* Item format was drawn per item (MC_SHARE .6),
> so harnesses that read single answers mixed formats their sources did not use (step-3 review). Each such
> harness now sets its source's instrument: format, number of options and how many options score right;
> chance is keyed/options and the lure share of a wrong MC answer is lures/(options − keyed), in
> `response.py` only. Practice keeps its drawn formats. KP-b/c use the FCI force–motion cluster's
> option-to-model map (Bao & Redish 2006, Table 1); KP-a's school arm is constructed response and its
> everyday arm five-option MC (Steinberg & Sabella via K16); KP-g is read on constructed response
> (diSessa et al. 2004, interviews); TK five-option MC (Sadler et al. 2013); RF1 half constructed, half
> four-option, since format did not moderate (Schroeder & Kucera 2022); P4's probe constructed. Tests
> stay constructed response as stand-ins for IRT or rubric scores. `_retrieve`, EE and HC1 confidence
> move onto the full rule. Grounds: fidelity to the band's instrument, decided before seeing outputs;
> no parameter is fitted. Pre-commitment: seeds 1–4 of ONE re-baseline with step 3 give each moved
> pattern's verdict, whichever way it falls; if KP-b moves into its band, that is reported as an
> instrument correction, not as support for v6c's mechanism.
Open before registering: HC1, PS4 and M1/M2 methods to read (formats marked I); whether KP-b/c's
`five` items should be everyday-framed only, as the FCI's are (separate correction).

## Implemented (2026-10-31, with every change the review required)
- `response.py`: `Instrument`, `CR/MC4/MC5/FCI_FM`, `chance`, and `observed`/`floor` taking `options, keyed`. Defaults are
  bit-identical. `lure_pick` added.
- `world.py`: `INSTR_2C`, `COMPOSITE_CR` (both 0). `answer_short`/`answer_kind` take `inst`. `answer_kind`
  returns `(kind, p)`; callers updated, `explore_confidence.py` included. `attempt` calls `RSP.lure_pick` (bit-identical)
  and has the composite fix behind `COMPOSITE_CR`. `test_score(options=4)`.
- `patterns.py`: read-only `INSTRUMENT`, read only through `instrument()`, which returns None unless `W.INSTR_2C`.
  The seven ungated items are now gated through it. RF1 alternates by position; pure arms are reported as
  diagnostics. Outputs carry `switches`.
- Registration with the twelve choices and the pre-commitment, written before any switched-on run:
  PREREGISTRATION, "Instrument per harness (2c): registration". `out/INSTRUMENTS.md` now shows HC1 and PS4 as V.
- checks.py `Instrument2C` (12 tests) plus the extended guard: 30 tests run, OK. Each new test was mutation-checked.
- Seed 0, N = 500. Switches off reproduces the step-3 file exactly (only `seconds`, `version` and the new
  `switches` differ). INSTR_2C moves 48 statistics, all on the predicted list: KPb_before .629 → .748,
  KPbT .541/.484/[sealed] → .610/.545/[sealed], KPc .665/[sealed] → .754/[sealed], KPa_diff [sealed] → −[sealed], P4_novice [sealed] → [sealed],
  RF1_d [sealed] → −[sealed], HC1_high [sealed] → [sealed]. V6C goes 1 → 3 of 4; the emergent verdict stays 2 of 10. COMPOSITE_CR
  moves 245 statistics (the whole trajectory) and fails plumbing at seed 0 (P9 .226 → .180). The full lists are
  in the registration.
