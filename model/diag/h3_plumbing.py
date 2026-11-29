"""
Heavy batch 1, group H3 "plumbing" (out/audit/advice-impact-ranking-2026-11-16.md, list (b)): fix-queue rows 14, 70, 113
and 9 as world.py (and one patterns.py) patches, built and checked on a CLONE for the main session to apply after
flight 2. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS. This docstring is the pre-registration; it was
committed alone, before any run. Pinned files (world.py, patterns.py, the simulator-statistic files, flight2_*) are not
edited: the patches are exported to diag/ for the main session.

WHAT IS WRONG (a working note not in this repository section 0).
  Row 14  mis_set(..., spill=SPILL) freezes SPILL as a default argument when world.py is defined. OVERRIDE (and any
          setattr) sets SPILL after that, so it reaches the self-correction spill (SPILL * gain) and not mis_set: an
          override of SPILL only partly applies, silently.
  Row 70  build()'s starting level 0.12 k_tilde exp(0.2 h) is a literal (diag/start_level.patch: START_SCALE, START_H).
  Row 113 the sink audit (out/audit/sink-audit-2026-11-16.md #27; judgement_screen.py lines 9-14; judgement_review.py
          LITERAL_RATIONALE) lists 6 in-function literals and 4 function defaults that OVERRIDE cannot set, and FAMILY
          with "no numeric range". Rows 14 and 70 cover two; this row lifts the rest.
  Row 9   test_score ignores the world's item table: every check draws fresh difficulties, so a check's difficulty
          cannot be set and practice and check items come from different tables. evaluator/workarounds.test_score_items
          (tested in evaluator/test_workarounds.py) does it from outside world.py.

THE EDITS (each default-equal; EDITS_14, EDITS_70, EDITS_113, PAT_113, EDITS_9 below).
  Row 14  mis_set(..., spill=None): spill = SPILL if None, read at call time. Callers that pass spill=0.0 are unchanged.
  Row 70  START_SCALE, START_H = 0.12, 0.2 exactly as diag/start_level.patch (checked to still apply to HEAD).
  Row 113 module constants, default = the literal:
            OMEGA_SCI_MATHS .5, OMEGA_HIST_VERB .6, OMEGA_SCI_HIST .3, OMEGA_HIST_SCI .3   (build's omega loadings)
            CEIL_B .25, CEIL_H .15     (general = CEIL_B b + CEIL_H h, and its variance under APT_S)
            VALUE_SD_G .3, VALUE_SD_D .5   (build's day-0 value draw, and the same-shaped innovations of the v8e and
                                            v8e2 value updates). V8E_SIG0 becomes hypot(VALUE_SD_G, VALUE_SD_D) at its
                                            definition, and every read of it goes through v8e_sig0() = V8E_SIG0 x
                                            (hypot of the draws now / hypot at the module defaults): exactly V8E_SIG0 at
                                            default (the ratio is 1.0), and a changed draw carries the value scale's
                                            normalisation with it; an override of V8E_SIG0 alone acts as before.
            CHOOSE_NEWEST .7, CHOOSE_COMPOSITE .3   (choose()'s defaults become None, read at call time)
            PG_DAYS 40     (practice_game(days=None)); patterns.n1_tipping passes days=40 explicitly, so PAT_113 drops
                           that argument (patterns.py patch, bit-identical at default) or the constant would not reach
                           the N1 statistics.
            FAMILY_FORM 0  FAMILY's numeric form. FAMILY is a pairing of the four taught domains, so it has no range;
                           there are exactly three pairings, so it gets a categorical setting: 0 = FAMILY (maths-science,
                           verbal-history), 1 = maths-verbal and science-history, 2 = maths-history and science-verbal.
                           Only the world's uses read it (sc_group() and the near domain of the self-concept update,
                           through family()). FAMILY itself stays the real-world pairing that explore_selfconcept's
                           targets and the traces read to define "near" and "far", so a changed form changes the world,
                           not the estimand. Its strength is already numeric (KAPPA_NEAR, V8E2_C, SC_C; the far term's
                           KAPPA_SELF, V8E2_A, SC_A).
  Row 9   TEST_ITEM_TABLE = 0 and test_score(..., items=None, offset=0.0). items (default TEST_ITEM_TABLE) on: each
          check item is one of its component's own ITEMS_PER_COMP items at the world's difficulty (delta_item; item_a
          under OBS_2PL) plus offset, as the workaround does. On a fixed form the item draws come from the form's stream
          exactly as the workaround's; on a fresh form (form None) from w.rng (no workaround to match: new behaviour,
          checked only by its effect). offset is also added on HEAD's path when non-zero, so a check's level can be
          set either way. Off with offset 0: HEAD's code path, untouched.

CLONE. lab/clone_lab.py at HEAD, scratch shared/paths scratch_root()/h3-plumbing; all edits applied together on edit/
(rows 14, 70, 113, 9 and PAT_113), every constant at its default. One worker, nice 10 (`nice -n 10` on the driver and
clone_lab's own nice 10 per job), one BLAS thread. Spent seeds only. Every per-seed record kept (clone_lab KEEP) in
diag/out/h3-plumbing/records/.

READOUTS.
  TGT   the 33 C2 targets (Readout.targets, N 1500).
  EVA   E1-E13 (diag/quit_curve.evals_readout, imported, unchanged).
  KA    the known-answer battery B1-B9 (Readout.ka, N 400).
  MAIN  patterns.main at C2, N 1500, every statistic it computes (diag/main_reads_103_104.main_readout, imported,
        unchanged): the patterns.py statistics the edits reach. The edits touch build(), school_day's callees
        (choose, mis_set, the self-concept and value updates) and test_score, so the caller search reaches every
        statistic; Lab.side_effects_preflight is run and saved (preflight.json) to name them, and MAIN reads them all.
  UNIT  custom (unit_readout below), default config, N 300: build, then school days to day 200. Its digest covers only
        what both trees compute: theta0, k_tilde, the day-0 beta, omega, M, sc_group(), the day-200 theta, beta and
        value, choose() over 20 branches, practice_game(.30), patterns.n1_tipping, mis_set on 20 learners, and
        test_score on a fixed and a fresh form. Its stats add the plant readings (below) and HEAD's row-14 defect
        (spill_after_setattr: SPILL set to .6 after import, as OVERRIDE does, then mis_set's spill read off prim).
        A spec's constants enter UNIT through OVERRIDE, set before world is imported (the path row 14 is about).
  ITEMS custom (items_readout below), edit tree only, row 9's floor: worlds at N 300 to day 100, with OBS_2PL off and
        on; fmt cr and mc, offset 0 and .5, select on and off; on two branches of one world, W.test_score(form 9101,
        comps maths 0-2, raw, items on) against workarounds.test_score_items with the same arguments: answers, item
        components and the rng state after must be equal. Run under base (items=True per call) and under spec TI1
        (TEST_ITEM_TABLE 1 by OVERRIDE, no keyword: the module flag path).

FLOOR (nothing below it is read unless all pass; else "FLOOR FAIL: NOT READ").
  N0  Every constant at default: edit/ equals head/ bit for bit (digest) on TGT, EVA, KA, MAIN and UNIT, seeds 0 and 1.
  N1  ITEMS: every case equal under base and under TI1 (row 9: "flag on equals the workaround bit for bit").
  N2  evaluator/test_workarounds.py passes on a scratch copy of the edit tree (the file from the frozen commit).

EFFECT CHECKS (edit tree, each spec against edit base, UNIT seed 0 unless named; written before any run).
  SP6   SPILL .6 by OVERRIDE: edit spill_ratio = .6 (within 1e-9). And HEAD's defect, from base runs: head
        spill_after_setattr = .3 (frozen), edit = .6.
  SS2   START_SCALE .24: mean theta0 ratio to base = 2 (within 1e-9).
  SH4   START_H .4: OLS slope on h of the learner-mean log theta0 rises by .2 (within 1e-6); its slope on b unchanged.
  CB5   CEIL_B .5: slope on b of the learner-mean log k_tilde rises by .25 (within 1e-6).
  CH3   CEIL_H .3: slope on h of the learner-mean log k_tilde rises by .15 (within 1e-6).
  OSM   OMEGA_SCI_MATHS 1.0: M[science 0, maths 0] / M[science 0, science 1] rises.
  OHV   OMEGA_HIST_VERB 1.0: M[history 0, verbal 0] / M[history 0, history 1] rises.
  OSH   OMEGA_SCI_HIST .6: M[science 6, history 0] / M[science 6, science 7] rises.
  OHS   OMEGA_HIST_SCI .6: M[history 6, science 0] / M[history 6, history 7] rises.
  VG6   VALUE_SD_G .6: the mean between-domain correlation of the day-0 beta rises; v8e_sig0() / SD(beta) within .05 of 1
        in both base and plant (the normalisation follows the draw).
  VD10  VALUE_SD_D 1.0: SD of the day-0 beta rises; v8e_sig0() / SD(beta) within .05 of 1.
  CN9   CHOOSE_NEWEST .9: share of choose()'s short items on the newest component rises by more than .1.
  CC6   CHOOSE_COMPOSITE .6: share of composite items rises by more than .1.
  PG80  PG_DAYS 80: practice_game(.30) or an N1 key from patterns.n1_tipping differs from base (two-sided: the
        direction is reported, not predicted).
  FF1, FF2  FAMILY_FORM 1, 2: sc_group() differs from base. And FF1 on TGT, seeds 0-3, paired against edit base:
        DV1_r_maths_verbal (the observed maths-verbal self-concept correlation) RISES at 3 paired SE
        (clone_lab.paired_sign(k=3)): under C2 the near-domain weight is 0 (V8E2_C) and sc_group's weight is 0 (V8E2_PSI),
        so the form acts through the far set of the I/E contrast; FF1 takes verbal out of maths' far set, which removes
        the contrast that lowers that correlation.
  TI    TEST_ITEM_TABLE, from ITEMS: on a fresh form with items on, the correlation over drawn items of correctness with
        the item's delta_item is below -.3; offset 1 lowers the mean score by more than .05, with items on and with
        items off.

VERDICTS (PLAYBOOK 12.0: each settles with its evidence or names its next action and fix-queue row).
  Floor: "FLOOR PASS" / "FLOOR FAIL: NOT READ" (next: the failing check names the defect; fix as a dated amendment and
    rerun; rows 9, 14, 70, 113 stay open with it named).
  Per constant: "<NAME>: MOVES ITS READOUT (<what, how far>)" (settled: settable, bit-identical at default, effective)
    or "<NAME>: DOES NOT MOVE ITS READOUT" (OPEN: the constant is IS THE BASE on that readout or the plant's readout is
    wrong; next action: read the call chain, a fix-queue row).
  Row 14: "ROW 14: SPILL READ AT CALL TIME" if SP6 passes and HEAD's defect reproduces, else "ROW 14: NOT FIXED: <why>".
  Row 9: "ROW 9: FLAG ON EQUALS THE WORKAROUND BIT FOR BIT" (N1) and the TI verdict.
  FAMILY: "FAMILY: CATEGORICAL FORM FAMILY_FORM (3 LEVELS)" with FF1/FF2's effect verdicts; next action either way:
    the judgement screen reads it as a 3-level factor, not a range (the new screen row).
  Patch: "PATCH READY FOR MAIN SESSION" if the floor passes, each patch file applies to HEAD alone, and the stack
    H3 (h3_plumbing.patch) -> H1 (g9_f1_timescale, known_answers_fix, g9_f1_design_fix) -> H2 (h2_quit_curve,
    h2_quit_curve_evaluator_after_h1, h2_help_ok) applies with `git apply` (no fuzz) to HEAD's files, every patched
    .py file compiles, and world, patterns and evaluate import from the stacked tree; else "PATCH NOT READY: <reason>".
  Screen: every new constant is registered as a judgement-screen candidate (a fix-queue row) with its range rule:
    judgement_screen.py's own rule (loadings, slopes and SDs x0.5/x2; shares odds x0.5/x2; PG_DAYS x0.5/x2;
    FAMILY_FORM its three levels; TEST_ITEM_TABLE is a harness flag, not a judgement constant, and is not screened).

PATCH FILES (diag/). h3_plumbing.patch: rows 14, 70, 113 and 9 together (world.py and patterns.py), the one the main
session applies. Per row, each applying to HEAD alone, for review: h3_row14_spill.patch, start_level.patch (row 70,
unchanged; the clone's row-70 edits must reproduce it), h3_row113_literals.patch (world.py and patterns.py),
h3_row9_test_items.patch. The per-row patches for rows 70 and 113 touch neighbouring lines of build(), so they are
alternatives to h3_plumbing.patch, not to be stacked with each other.

HARNESS FIX AFTER THE FIRST PATCH CHECK (17 Nov 2026; no readout had finished or been read; the registered rule
unchanged): the "applies to HEAD alone" loop also tried H1's g9_f1_design_fix.patch, which by design applies only after
known_answers_fix.patch (the ranking's H1 row 58), as h2_quit_curve_evaluator_after_h1.patch applies only after H1.
Both are now skipped there; the rule's "each patch file" is H3's own, and the full stack check is unchanged.

    nice -n 10 python3 diag/h3_plumbing.py setup | floor | effects | patch | report
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, paired_sign, WMREL, DEFAULT_FILES  # noqa: E402
import clone_lab as CL  # noqa: E402  (applied_on_head, main_base: the pre-applied route)
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "h3-plumbing"
OUT = HERE / "out" / "h3-plumbing"
KEEP = OUT / "records"
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]
FLOOR_SEEDS = [0, 1]
FF_SEEDS = [0, 1, 2, 3]
K = 3.0

# ------------------------------------------------------------------------------------------------ row 14
EDITS_14 = [("world.py",
             "def mis_set(w: World, i, k, ctx, new, spill=SPILL):\n"
             "    \"\"\"Move that priority to new in framing ctx; the other framing moves by spill of the change.\"\"\"\n",
             "def mis_set(w: World, i, k, ctx, new, spill=None):\n"
             "    \"\"\"Move that priority to new in framing ctx; the other framing moves by spill of the change (default SPILL,\n"
             "    read at call time: fix-queue row 14, so an override of SPILL reaches every call).\"\"\"\n"
             "    spill = SPILL if spill is None else spill\n")]

# ------------------------------------------------------------------------------------------------ row 70 (= diag/start_level.patch)
EDITS_70 = [("world.py", "GAME_HARD = 0.0\n",
             "GAME_HARD = 0.0\n"
             "# Starting level (fix-queue row 26: the literal 0.12 k_tilde exp(0.2 h) as two constants; defaults = the literal):\n"
             "START_SCALE, START_H = 0.12, 0.2\n"),
            ("world.py", "    theta = 0.12 * k_tilde * np.exp(0.2 * h[:, None])\n",
             "    theta = START_SCALE * k_tilde * np.exp(START_H * h[:, None])\n")]

# ------------------------------------------------------------------------------------------------ row 113
EDITS_113 = [
    ("world.py", "V8E_SIG0 = float(np.hypot(0.3, 0.5))  # SD of the day-0 value draw\n",
     "# Fix-queue row 113 (heavy batch H3): the day-0 value draw's shared and per-domain SDs (build(); the v8e and v8e2 value\n"
     "# updates' innovations take the same shape). V8E_SIG0 is that draw's SD; every read goes through v8e_sig0(), which\n"
     "# scales it with the draws relative to these defaults, so a changed draw keeps its normalisation (exact at default).\n"
     "VALUE_SD_G, VALUE_SD_D = 0.3, 0.5\n"
     "V8E_SIG0 = float(np.hypot(VALUE_SD_G, VALUE_SD_D))  # SD of the day-0 value draw\n"
     "_VALUE_SD_REF = V8E_SIG0  # the draws' SD at the module defaults (fixed before OVERRIDE is applied)\n"),
    ("world.py", "XFER_TAU = 1.0\nUS_RH,",
     "# Fix-queue row 113 (heavy batch H3): literals and function defaults as constants, defaults = the literals (bit-identical\n"
     "# at default), so OVERRIDE and the judgement screen can set them. Judgement, no source (constant-provenance.json).\n"
     "# Coupling loadings (build's omega): science q0-2 on maths, history q0-2 on verbal; the argument components q6-7,\n"
     "# science on history and history on science.\n"
     "OMEGA_SCI_MATHS, OMEGA_HIST_VERB, OMEGA_SCI_HIST, OMEGA_HIST_SCI = 0.5, 0.6, 0.3, 0.3\n"
     "# The ceiling's shared learner factor: general = CEIL_B b + CEIL_H h (and its variance under APT_S).\n"
     "CEIL_B, CEIL_H = 0.25, 0.15\n"
     "# choose(): share of practice on the newest component, and of composite items (a curriculum policy).\n"
     "CHOOSE_NEWEST, CHOOSE_COMPOSITE = 0.7, 0.3\n"
     "# practice_game(): days the class practice game runs (patterns n1_tipping).\n"
     "PG_DAYS = 40\n"
     "# FAMILY_FORM: the pairing of the four taught domains the world uses (sc_group and the self-concept update's near and\n"
     "# far domains, through family()); categorical, not a range. 0: FAMILY; 1: maths-verbal, science-history; 2:\n"
     "# maths-history, science-verbal. FAMILY stays the real-world pairing the statistics read (near and far targets).\n"
     "FAMILY_FORM = 0\n"
     "FAMILY_FORMS = {1: {MATHS: VERBAL, VERBAL: MATHS, SCIENCE: HISTORY, HISTORY: SCIENCE},\n"
     "                2: {MATHS: HISTORY, HISTORY: MATHS, SCIENCE: VERBAL, VERBAL: SCIENCE}}\n"
     "XFER_TAU = 1.0\nUS_RH,"),
    ("world.py",
     "def sc_group():\n"
     "    \"\"\"Broad self-concept group of each domain: the lower index of its FAMILY pair, else itself.\"\"\"\n"
     "    return np.array([min(d, FAMILY.get(d, d)) for d in range(N_DOMAINS)])\n",
     "def v8e_sig0():\n"
     "    \"\"\"V8E_SIG0 scaled by the day-0 value draw's SD relative to its defaults (row 113): V8E_SIG0 at default.\"\"\"\n"
     "    return V8E_SIG0 * (float(np.hypot(VALUE_SD_G, VALUE_SD_D)) / _VALUE_SD_REF)\n"
     "\n"
     "\n"
     "def family():\n"
     "    \"\"\"The pairing of taught domains the world uses (FAMILY_FORM, row 113); FAMILY at default.\"\"\"\n"
     "    return FAMILY if FAMILY_FORM == 0 else FAMILY_FORMS[FAMILY_FORM]\n"
     "\n"
     "\n"
     "def sc_group():\n"
     "    \"\"\"Broad self-concept group of each domain: the lower index of its family() pair, else itself.\"\"\"\n"
     "    fam = family()\n"
     "    return np.array([min(d, fam.get(d, d)) for d in range(N_DOMAINS)])\n"),
    ("world.py",
     "        omega[comp(SCIENCE, q), MATHS] = 0.5\n        omega[comp(HISTORY, q), VERBAL] = 0.6\n",
     "        omega[comp(SCIENCE, q), MATHS] = OMEGA_SCI_MATHS\n        omega[comp(HISTORY, q), VERBAL] = OMEGA_HIST_VERB\n"),
    ("world.py",
     "        omega[comp(SCIENCE, q), HISTORY] = 0.3\n        omega[comp(HISTORY, q), SCIENCE] = 0.3\n",
     "        omega[comp(SCIENCE, q), HISTORY] = OMEGA_SCI_HIST\n        omega[comp(HISTORY, q), SCIENCE] = OMEGA_HIST_SCI\n"),
    ("world.py", "    general = 0.25 * b[:, None] + 0.15 * h[:, None]\n",
     "    general = CEIL_B * b[:, None] + CEIL_H * h[:, None]\n"),
    ("world.py", "np.sqrt(APT_S * (0.25 ** 2 + 0.15 ** 2)) * fk", "np.sqrt(APT_S * (CEIL_B ** 2 + CEIL_H ** 2)) * fk"),
    ("world.py", "    beta = 0.3 * rng.normal(size=(n, 1)) + 0.5 * rng.normal(size=(n, N_DOMAINS))\n",
     "    beta = VALUE_SD_G * rng.normal(size=(n, 1)) + VALUE_SD_D * rng.normal(size=(n, N_DOMAINS))\n"),
    ("world.py", "        w.v8_I = w.value / V8E_SIG0\n", "        w.v8_I = w.value / v8e_sig0()\n"),
    ("world.py", "    return V8E_SIG0 * (np.sqrt(V8F_HS) * z(T)", "    return v8e_sig0() * (np.sqrt(V8F_HS) * z(T)"),
    ("world.py", "0.5 * V8E_SIG0 * v8e2_hat(w.value, idx, d)", "0.5 * v8e_sig0() * v8e2_hat(w.value, idx, d)"),
    ("world.py",
     "    eps = (0.3 * w.v8_ri.standard_normal((n, 1)) + 0.5 * w.v8_ri.standard_normal((n, D))) / V8E_SIG0\n"
     "    w.v8_I = V8E_PHI_I * w.v8_I",
     "    eps = (VALUE_SD_G * w.v8_ri.standard_normal((n, 1)) + VALUE_SD_D * w.v8_ri.standard_normal((n, D))) / v8e_sig0()\n"
     "    w.v8_I = V8E_PHI_I * w.v8_I"),
    ("world.py", "    target = V8E_SIG0 * (V8E_WB * z(w.beta)", "    target = v8e_sig0() * (V8E_WB * z(w.beta)"),
    ("world.py",
     "    eps = (0.3 * w.v8_ri.standard_normal((n, 1)) + 0.5 * w.v8_ri.standard_normal((n, D))) / V8E_SIG0\n"
     "    w.v8_I = V8E2_PHI_I * w.v8_I",
     "    eps = (VALUE_SD_G * w.v8_ri.standard_normal((n, 1)) + VALUE_SD_D * w.v8_ri.standard_normal((n, D))) / v8e_sig0()\n"
     "    w.v8_I = V8E2_PHI_I * w.v8_I"),
    ("world.py", "    target = V8E_SIG0 * (V8E2_WB * z(w.beta)", "    target = v8e_sig0() * (V8E2_WB * z(w.beta)"),
    ("world.py", "        near = FAMILY[d]\n", "        near = family()[d]\n"),
    ("world.py",
     "def choose(w: World, idx, d, newest_share=0.7, composite_share=0.3):\n",
     "def choose(w: World, idx, d, newest_share=None, composite_share=None):\n"
     "    \"\"\"Practice items for learners idx in domain d; shares default to CHOOSE_NEWEST, CHOOSE_COMPOSITE (row 113).\"\"\"\n"
     "    newest_share = CHOOSE_NEWEST if newest_share is None else newest_share\n"
     "    composite_share = CHOOSE_COMPOSITE if composite_share is None else composite_share\n"),
    ("world.py",
     "def practice_game(w: World, committed_share: float, days: int = 40, rng=None):\n",
     "def practice_game(w: World, committed_share: float, days: int | None = None, rng=None):\n"),
    ("world.py",
     "    uncommitted using 1 at the end.\"\"\"\n    rng = rng or np.random.default_rng(0)\n",
     "    uncommitted using 1 at the end. days: default PG_DAYS (row 113).\"\"\"\n"
     "    days = PG_DAYS if days is None else days\n"
     "    rng = rng or np.random.default_rng(0)\n"),
]
PAT_113 = [("patterns.py", "W.practice_game(w, C, days=40, rng=rng)", "W.practice_game(w, C, rng=rng)")]

# ------------------------------------------------------------------------------------------------ row 9
EDITS_9 = [
    ("world.py", "STAMINA = 0.2\n",
     "STAMINA = 0.2\n"
     "# Fix-queue row 9 (heavy batch H3): TEST_ITEM_TABLE 1 makes test_score's items the components' own items at the world's\n"
     "# difficulties (delta_item; item_a under OBS_2PL) plus test_score's offset, as evaluator/workarounds.test_score_items\n"
     "# does (bit for bit on a fixed form). 0: a fresh difficulty table per check (HEAD). Per call: test_score(items=...).\n"
     "TEST_ITEM_TABLE = 0\n"),
    ("world.py",
     "               fmt: str = \"cr\", dist: float = 0.0, comps=None, select: bool = True, raw: bool = False, options: int = 4):\n"
     "    \"\"\"A test of fresh items on the components taught so far (or comps); no learning, no memory. With form\n"
     "    set, every learner gets the same items, and the same form can be given twice. fmt 'mc' or 'cr'; dist:\n"
     "    distance from the taught context; select: items do not announce their component (v6a); options: on 'mc'.\"\"\"\n",
     "               fmt: str = \"cr\", dist: float = 0.0, comps=None, select: bool = True, raw: bool = False, options: int = 4,\n"
     "               items=None, offset: float = 0.0):\n"
     "    \"\"\"A test of fresh items on the components taught so far (or comps); no learning, no memory. With form\n"
     "    set, every learner gets the same items, and the same form can be given twice. fmt 'mc' or 'cr'; dist:\n"
     "    distance from the taught context; select: items do not announce their component (v6a); options: on 'mc'.\n"
     "    items (default TEST_ITEM_TABLE; row 9): the components' own items at the world's difficulties, not a fresh table;\n"
     "    offset: added to every item's difficulty (the check's level).\"\"\"\n"),
    ("world.py",
     "    if form is None:\n"
     "        k = pool[w.rng.integers(0, len(pool), size=(n, n_items))]\n"
     "        delta = w.rng.normal(scale=OBS_COMP_SD if OBS_2PL else 0.3, size=K)[k]",
     "    use_items = bool(TEST_ITEM_TABLE) if items is None else bool(items)\n"
     "    if use_items:  # row 9: the world's item table (a fixed form as evaluator/workarounds.test_score_items, bit for bit)\n"
     "        if form is None:\n"
     "            k = pool[w.rng.integers(0, len(pool), size=(n, n_items))]\n"
     "            item = k * ITEMS_PER_COMP + w.rng.integers(0, ITEMS_PER_COMP, size=(n, n_items))\n"
     "            delta = w.delta_item[item] + offset\n"
     "            if OBS_2PL:\n"
     "                a_it = w.item_a[item]\n"
     "        else:\n"
     "            f = np.random.default_rng(form)\n"
     "            k1 = pool[f.integers(0, len(pool), size=n_items)]\n"
     "            item = k1 * ITEMS_PER_COMP + f.integers(0, ITEMS_PER_COMP, size=n_items)\n"
     "            k = np.broadcast_to(k1, (n, n_items))\n"
     "            delta = np.broadcast_to(w.delta_item[item] + offset, (n, n_items))\n"
     "            if OBS_2PL:\n"
     "                a_it = np.broadcast_to(w.item_a[item], (n, n_items))\n"
     "    elif form is None:\n"
     "        k = pool[w.rng.integers(0, len(pool), size=(n, n_items))]\n"
     "        delta = w.rng.normal(scale=OBS_COMP_SD if OBS_2PL else 0.3, size=K)[k]"),
    ("world.py",
     "    th = np.take_along_axis(w.theta, k, 1)\n    mot = V8E2_BV * w.value[:, d] / w.value[:, d].std() if V8E2 else 0.5 * w.value[:, d]  # v8e2: value only (Penk)\n",
     "    if offset and not use_items:\n"
     "        delta = delta + offset\n"
     "    th = np.take_along_axis(w.theta, k, 1)\n    mot = V8E2_BV * w.value[:, d] / w.value[:, d].std() if V8E2 else 0.5 * w.value[:, d]  # v8e2: value only (Penk)\n"),
]
ROWS = {"14": EDITS_14, "70": EDITS_70, "113": EDITS_113 + PAT_113, "9": EDITS_9}
ALL_EDITS = EDITS_14 + EDITS_70 + EDITS_113 + PAT_113 + EDITS_9

SPECS = {
    "SP6": {"set": {"SPILL": 0.6}}, "SS2": {"set": {"START_SCALE": 0.24}}, "SH4": {"set": {"START_H": 0.4}},
    "CB5": {"set": {"CEIL_B": 0.5}}, "CH3": {"set": {"CEIL_H": 0.3}},
    "OSM": {"set": {"OMEGA_SCI_MATHS": 1.0}}, "OHV": {"set": {"OMEGA_HIST_VERB": 1.0}},
    "OSH": {"set": {"OMEGA_SCI_HIST": 0.6}}, "OHS": {"set": {"OMEGA_HIST_SCI": 0.6}},
    "VG6": {"set": {"VALUE_SD_G": 0.6}}, "VD10": {"set": {"VALUE_SD_D": 1.0}},
    "CN9": {"set": {"CHOOSE_NEWEST": 0.9}}, "CC6": {"set": {"CHOOSE_COMPOSITE": 0.6}},
    "PG80": {"set": {"PG_DAYS": 80}}, "FF1": {"set": {"FAMILY_FORM": 1}}, "FF2": {"set": {"FAMILY_FORM": 2}},
    "TI1": {"set": {"TEST_ITEM_TABLE": 1}},
}
UNIT_SPECS = [s for s in SPECS if s != "TI1"]

# ------------------------------------------------------------------------------------------------ readouts
RD_TGT = Readout.targets()
RD_EVA = Readout.custom("quit_curve:evals_readout", {}, name="evals-e1-e13")
RD_KA = None  # Readout.ka(), built in floor(): it imports diag/known_answers, which a job process need not load
RD_MAIN = Readout.custom("main_reads_103_104:main_readout", {"n": 1500}, name="main-c2-n1500")
RD_UNIT = Readout.custom("h3_plumbing:unit_readout", {"n": 300, "day": 200, "reps": 20}, name="unit-n300")
RD_ITEMS = Readout.custom("h3_plumbing:items_readout", {"n": 300, "day": 100}, name="items-n300")


def _override(spec):
    assert set(spec) <= {"set"}, spec
    os.environ["OVERRIDE"] = ",".join(f"{k}={v!r}" for k, v in spec.get("set", {}).items())


def _ols(y, *xs):
    import numpy as np
    X = np.column_stack([np.ones(len(y)), *xs])
    return np.linalg.lstsq(X, y, rcond=None)[0]


def unit_readout(root, spec, seed, params):
    """UNIT (docstring). The spec enters by OVERRIDE before world is imported."""
    import numpy as np
    _override(spec)
    import clone_lab as CL
    import world as W
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    import patterns as P
    CL._assert_tree(root)
    W.N_LEARNERS = n = int(params["n"])
    w = W.build(seed)
    S, D = {}, {}
    D["theta0"], D["k_tilde"], D["beta0"] = w.theta0.copy(), w.k_tilde.copy(), w.beta.copy()
    D["omega"], D["M"], D["sc_group"] = w.omega.copy(), w.M.copy(), W.sc_group()
    S["theta0_mean"] = float(w.theta0.mean())
    _, S["lt0_b"], S["lt0_h"] = (float(x) for x in _ols(np.log(w.theta0).mean(1), w.b, w.h))
    _, S["lk_b"], S["lk_h"] = (float(x) for x in _ols(np.log(w.k_tilde).mean(1), w.b, w.h))
    c = W.comp
    sci, his, mat, ver = W.SCIENCE, W.HISTORY, W.MATHS, W.VERBAL
    M = w.M
    S["M_sci_maths"] = float(M[c(sci, 0), c(mat, 0)] / M[c(sci, 0), c(sci, 1)])
    S["M_hist_verb"] = float(M[c(his, 0), c(ver, 0)] / M[c(his, 0), c(his, 1)])
    S["M_sci_hist"] = float(M[c(sci, 6), c(his, 0)] / M[c(sci, 6), c(sci, 7)])
    S["M_hist_sci"] = float(M[c(his, 6), c(sci, 0)] / M[c(his, 6), c(his, 7)])
    b0 = w.beta
    R = np.corrcoef(b0.T)
    S["beta_r"] = float(R[np.triu_indices_from(R, 1)].mean())
    S["beta_sd"] = float(b0.std())
    sig0 = W.v8e_sig0() if hasattr(W, "v8e_sig0") else W.V8E_SIG0
    S["sig0"], S["sig0_over_sd"] = float(sig0), float(sig0 / b0.std())
    S["sc_group"] = [int(x) for x in W.sc_group()]
    while w.day < int(params["day"]):
        W.school_day(w)
    D["theta"], D["beta"], D["value"] = w.theta.copy(), w.beta.copy(), w.value.copy()
    S["r_beta_maths_verbal"] = float(np.corrcoef(w.beta[:, mat], w.beta[:, ver])[0, 1])
    S["r_beta_maths_science"] = float(np.corrcoef(w.beta[:, mat], w.beta[:, sci])[0, 1])
    q_cur = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
    assert q_cur > 0
    new, comp_, short = 0, 0, 0
    ch = []
    for _ in range(int(params["reps"])):
        ks, ec = W.choose(W.branch(w), np.arange(n), mat)
        ch.append((ks, ec))
        new += int((ks == c(mat, q_cur)).sum())
        short += int((ks >= 0).sum())
        comp_ += int((ec >= 0).sum())
    assert comp_ > 0, "no composite available at this day"
    S["choose_newest"], S["choose_composite"] = new / short, comp_ / (n * int(params["reps"]))
    D["choose"] = ch
    S["pg_share"] = float(W.practice_game(W.branch(w), 0.30, rng=np.random.default_rng(5403)))
    n1 = P.n1_tipping(W.branch(w))
    S["n1"] = {k: float(v) for k, v in n1.items()}
    b = W.branch(w)
    k = c(mat, 1)
    assert b.prim_of[k] >= 0
    i, j = np.arange(20), b.prim_of[k]
    b.prim[i, j, :] = 0.5
    W.mis_set(b, i, k, 0, 0.4)
    S["spill_ratio"] = float(np.mean((b.prim[i, j, 1] - 0.5) / -0.1))
    D["mis"] = b.prim.copy()
    if not spec.get("set"):  # HEAD's defect (row 14): SPILL set after import, as OVERRIDE does
        b = W.branch(w)
        b.prim[i, j, :] = 0.5
        old = W.SPILL
        W.SPILL = 0.6
        try:
            W.mis_set(b, i, k, 0, 0.4)
        finally:
            W.SPILL = old
        S["spill_after_setattr"] = float(np.mean((b.prim[i, j, 1] - 0.5) / -0.1))
    D["test_fixed"] = W.test_score(W.branch(w), mat, form=9101, raw=True)
    D["test_fresh"] = W.test_score(W.branch(w), mat, raw=True)
    D["n1"], D["pg"] = n1, S["pg_share"]
    CL._assert_tree(root)
    return {"stats": S, "digest": CL.digest(D)}


def items_readout(root, spec, seed, params):
    """ITEMS (docstring): row 9's floor and its effect, edit tree only."""
    import numpy as np
    _override(spec)
    import clone_lab as CL
    import world as W
    import workarounds as WA
    CL._assert_tree(root)
    flag = bool(spec.get("set", {}).get("TEST_ITEM_TABLE"))
    assert bool(W.TEST_ITEM_TABLE) == flag
    W.N_LEARNERS = n = int(params["n"])
    comps = [W.comp(W.MATHS, q) for q in (0, 1, 2)]
    eq, eff = {}, {}
    for obs in (False, True):
        W.OBS_2PL = obs
        w = W.build(seed)
        while w.day < int(params["day"]):
            W.school_day(w)
        for fmt in ("cr", "mc"):
            for off in (0.0, 0.5):
                for sel in (True, False):
                    a, b = W.branch(w), W.branch(w)
                    kw = {} if flag else {"items": True}
                    ya, ka = W.test_score(a, W.MATHS, n_items=40, form=9101, fmt=fmt, comps=comps, select=sel, raw=True,
                                          options=4, offset=off, **kw)
                    yb, kb = WA.test_score_items(W, b, W.MATHS, comps, n_items=40, form=9101, fmt=fmt, options=4,
                                                 offset=off, select=sel, raw=True)
                    eq[f"obs{int(obs)}|{fmt}|off{off}|sel{int(sel)}"] = bool(
                        np.array_equal(ya, yb) and np.array_equal(ka, kb)
                        and repr(a.rng.bit_generator.state) == repr(b.rng.bit_generator.state))
        if not obs:  # TI effect on the default world
            a = W.branch(w)
            y, kk = W.test_score(a, W.MATHS, n_items=40, comps=comps, raw=True, items=True)
            # items drawn from w.rng: recover them by re-running the same draws on a copy of the rng
            g = W.branch(w).rng
            k2 = np.asarray(comps)[g.integers(0, len(comps), size=(n, 40))]
            it = k2 * W.ITEMS_PER_COMP + g.integers(0, W.ITEMS_PER_COMP, size=(n, 40))
            assert np.array_equal(k2, kk)
            ids = np.unique(it)
            pc = np.array([y[it == u].mean() for u in ids])
            eff["r_correct_delta"] = float(np.corrcoef(pc, w.delta_item[ids])[0, 1])
            for items in (True, False):
                m0 = float(W.test_score(W.branch(w), W.MATHS, form=9101, comps=comps, items=items).mean())
                m1 = float(W.test_score(W.branch(w), W.MATHS, form=9101, comps=comps, items=items, offset=1.0).mean())
                eff[f"offset_drop_items{int(items)}"] = m0 - m1
    CL._assert_tree(root)
    return {"stats": {"equal": eq, "effect": eff}, "digest": CL.digest({"eq": eq, "eff": eff})}


# ------------------------------------------------------------------------------------------------ driver
def lab(name="lab", keep=None):
    return Lab(SCR / name, keep=KEEP if keep is None else keep)


def setup():
    # 18 Nov 2026 (post-flight-2 port): on a tree where these edits are already applied and committed, the
    # clone's head/ is main (clone_lab.main_base) and edit/ is HEAD, unedited; the floor then reads port = main.
    L = lab()
    if CL.applied_on_head("START_SCALE, START_H"):
        sha = L.freeze_applied()
    else:
        sha = L.freeze()
        L.apply_edits(ALL_EDITS, label="H3: rows 14, 70, 113 (with patterns.py), 9; every constant at default")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs):
    r = L.run(jobs, workers=WORKERS)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r


def _rec(L, rd, tree, spec, seed):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def floor():
    global RD_KA
    RD_KA = Readout.ka()
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    pre = L.side_effects_preflight("base", text=False)
    (OUT / "preflight.json").write_text(json.dumps(pre, indent=1, default=str) + "\n")
    rds = (RD_UNIT, RD_KA, RD_EVA, RD_TGT, RD_MAIN)
    _run(L, [L.job(rd, t, "base", s, pythonpath=PYPATH) for s in FLOOR_SEEDS for rd in rds for t in ("head", "edit")]
         + [L.job(RD_ITEMS, "edit", sp, 0, pythonpath=PYPATH) for sp in ("base", "TI1")])
    N0 = {f"{rd.name}|s{s}": _rec(L, rd, "head", "base", s)["digest"] == _rec(L, rd, "edit", "base", s)["digest"]
          for rd in rds for s in FLOOR_SEEDS}
    it = {sp: _rec(L, RD_ITEMS, "edit", sp, 0)["stats"] for sp in ("base", "TI1")}
    N1 = {f"{sp}|{c}": v for sp, st in it.items() for c, v in st["equal"].items()}
    with tempfile.TemporaryDirectory() as td:
        cp = Path(td) / "wm"
        shutil.copytree(L.dir / "edit" / WMREL, cp)
        (cp / "evaluator" / "test_workarounds.py").write_bytes(subprocess.check_output(
            ["git", "show", f"{L.meta['commit']}:{WMREL}/evaluator/test_workarounds.py"], cwd=REPO))
        t = subprocess.run([sys.executable, "-m", "unittest", "test_workarounds"], cwd=cp / "evaluator",
                           capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "OVERRIDE": ""})
    N2 = {"test_workarounds": t.returncode == 0}
    ok = all(N0.values()) and all(N1.values()) and all(N2.values())
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "N0": N0, "N1": N1, "N2": N2, "workaround_tests": t.stderr[-1500:],
           "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("N0", "N2", "verdict")}, indent=1), "N1 all:", all(N1.values()))


def _floor_ok():
    f = json.loads((OUT / "floor.json").read_text())
    if f["verdict"] != "FLOOR PASS":
        raise SystemExit(f"{f['verdict']}: readouts are not read")


def effects():
    _floor_ok()
    L = lab()
    _run(L, [L.job(RD_UNIT, "edit", sp, 0, pythonpath=PYPATH) for sp in UNIT_SPECS]
         + [L.job(RD_TGT, "edit", sp, s, pythonpath=PYPATH) for sp in ("base", "FF1") for s in FF_SEEDS])


def _verdicts(L):
    import numpy as np
    U = {sp: _rec(L, RD_UNIT, "edit", sp, 0)["stats"] for sp in ["base"] + UNIT_SPECS}
    hb = _rec(L, RD_UNIT, "head", "base", 0)["stats"]
    b = U["base"]
    tol = lambda x, y, t: abs(x - y) <= t  # noqa: E731
    checks = {
        "SPILL": (tol(U["SP6"]["spill_ratio"], 0.6, 1e-9),
                  f"mis_set spill by OVERRIDE .6: {U['SP6']['spill_ratio']:.6f} (base {b['spill_ratio']:.6f})"),
        "START_SCALE": (tol(U["SS2"]["theta0_mean"] / b["theta0_mean"], 2.0, 1e-9),
                        f"mean theta0 ratio {U['SS2']['theta0_mean'] / b['theta0_mean']:.12f}"),
        "START_H": (tol(U["SH4"]["lt0_h"] - b["lt0_h"], 0.2, 1e-6) and tol(U["SH4"]["lt0_b"], b["lt0_b"], 1e-9),
                    f"slope of log theta0 on h {b['lt0_h']:.4f} -> {U['SH4']['lt0_h']:.4f}"),
        "CEIL_B": (tol(U["CB5"]["lk_b"] - b["lk_b"], 0.25, 1e-6),
                   f"slope of log k_tilde on b {b['lk_b']:.4f} -> {U['CB5']['lk_b']:.4f}"),
        "CEIL_H": (tol(U["CH3"]["lk_h"] - b["lk_h"], 0.15, 1e-6),
                   f"slope of log k_tilde on h {b['lk_h']:.4f} -> {U['CH3']['lk_h']:.4f}"),
        "OMEGA_SCI_MATHS": (U["OSM"]["M_sci_maths"] > b["M_sci_maths"], f"{b['M_sci_maths']:.4f} -> {U['OSM']['M_sci_maths']:.4f}"),
        "OMEGA_HIST_VERB": (U["OHV"]["M_hist_verb"] > b["M_hist_verb"], f"{b['M_hist_verb']:.4f} -> {U['OHV']['M_hist_verb']:.4f}"),
        "OMEGA_SCI_HIST": (U["OSH"]["M_sci_hist"] > b["M_sci_hist"], f"{b['M_sci_hist']:.4f} -> {U['OSH']['M_sci_hist']:.4f}"),
        "OMEGA_HIST_SCI": (U["OHS"]["M_hist_sci"] > b["M_hist_sci"], f"{b['M_hist_sci']:.4f} -> {U['OHS']['M_hist_sci']:.4f}"),
        "VALUE_SD_G": (U["VG6"]["beta_r"] > b["beta_r"] and tol(U["VG6"]["sig0_over_sd"], 1, .05) and tol(b["sig0_over_sd"], 1, .05),
                       f"between-domain r {b['beta_r']:.3f} -> {U['VG6']['beta_r']:.3f}; sig0/SD {b['sig0_over_sd']:.3f}, {U['VG6']['sig0_over_sd']:.3f}"),
        "VALUE_SD_D": (U["VD10"]["beta_sd"] > b["beta_sd"] and tol(U["VD10"]["sig0_over_sd"], 1, .05),
                       f"SD {b['beta_sd']:.3f} -> {U['VD10']['beta_sd']:.3f}; sig0/SD {U['VD10']['sig0_over_sd']:.3f}"),
        "CHOOSE_NEWEST": (U["CN9"]["choose_newest"] - b["choose_newest"] > 0.1,
                          f"newest share {b['choose_newest']:.3f} -> {U['CN9']['choose_newest']:.3f}"),
        "CHOOSE_COMPOSITE": (U["CC6"]["choose_composite"] - b["choose_composite"] > 0.1,
                             f"composite share {b['choose_composite']:.3f} -> {U['CC6']['choose_composite']:.3f}"),
        "PG_DAYS": (U["PG80"]["pg_share"] != b["pg_share"] or U["PG80"]["n1"] != b["n1"],
                    f"practice_game(.30) {b['pg_share']:.4f} -> {U['PG80']['pg_share']:.4f}; "
                    + ", ".join(f"{k} {b['n1'][k]:.3f} -> {U['PG80']['n1'][k]:.3f}" for k in sorted(b["n1"]))),
        "FAMILY_FORM (sc_group)": (U["FF1"]["sc_group"] != b["sc_group"] and U["FF2"]["sc_group"] != b["sc_group"],
                                   f"base {b['sc_group']}, FF1 {U['FF1']['sc_group']}, FF2 {U['FF2']['sc_group']}"),
    }
    tb = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", "base", FF_SEEDS, strict=True)}
    tf = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", "FF1", FF_SEEDS, strict=True)}
    d = [tf[s]["DV1_r_maths_verbal"] - tb[s]["DV1_r_maths_verbal"] for s in FF_SEEDS]
    ps = paired_sign(d, k=K)
    checks["FAMILY_FORM 1 (DV1_r_maths_verbal, C2)"] = (
        ps["sign"] == "+", f"change {ps['mean']:+.4f} (paired SE {ps['se']:.4f}, seeds 0-3), sign at 3 SE {ps['sign']}")
    tmoved = {k: paired_sign([tf[s][k] - tb[s][k] for s in FF_SEEDS], k=K) for k in tb[0]
              if any(tf[s][k] != tb[s][k] for s in FF_SEEDS)}
    it = _rec(L, RD_ITEMS, "edit", "base", 0)["stats"]["effect"]
    checks["TEST_ITEM_TABLE"] = (it["r_correct_delta"] < -0.3 and it["offset_drop_items1"] > 0.05 and it["offset_drop_items0"] > 0.05,
                                 f"r(correct, delta_item) {it['r_correct_delta']:+.3f}; offset 1 lowers the mean by "
                                 f"{it['offset_drop_items1']:.3f} (items on), {it['offset_drop_items0']:.3f} (items off)")
    head_defect = tol(hb["spill_after_setattr"], 0.3, 1e-9) and tol(b["spill_after_setattr"], 0.6, 1e-9)
    v = {name: (f"{name}: MOVES ITS READOUT ({why})" if ok else f"{name}: DOES NOT MOVE ITS READOUT ({why})")
         for name, (ok, why) in checks.items()}
    row14 = ("ROW 14: SPILL READ AT CALL TIME" if checks["SPILL"][0] and head_defect else
             f"ROW 14: NOT FIXED (SP6 {checks['SPILL'][0]}, HEAD defect reproduced {head_defect})")
    return {"constants": v, "row14": row14, "row14_head_defect": {"head": hb["spill_after_setattr"],
                                                                  "edit": b["spill_after_setattr"]},
            "ff1_targets_moved_3se": {k: {"change": p["mean"], "se": p["se"], "sign": p["sign"]} for k, p in tmoved.items()},
            "unit": U, "items_effect": it, "all_move": all(ok for ok, _ in checks.values())}


# ------------------------------------------------------------------------------------------------ patches
H1 = ["g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch"]
H2 = ["h2_quit_curve.patch", "h2_quit_curve_evaluator_after_h1.patch", "h2_help_ok.patch"]
PATCHED = [f"{WMREL}/{f}" for f in ("world.py", "patterns.py", "evaluator/evaluate.py", "evaluator/workarounds.py")]


def _head_tree(td):
    for f in sorted(set(DEFAULT_FILES) | set(PATCHED)):
        p = Path(td) / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{f}"], cwd=REPO))


def _apply(td, pf):
    r = subprocess.run(["git", "apply", str(pf)], cwd=td, capture_output=True, text=True)
    return r.returncode == 0, r.stderr.strip()


def patch():
    OUT.mkdir(parents=True, exist_ok=True)
    res = {}
    L = lab()
    res["h3_plumbing.patch"] = L.export_patch(HERE / "h3_plumbing.patch")
    names = {"14": "h3_row14_spill.patch", "70": None, "113": "h3_row113_literals.patch", "9": "h3_row9_test_items.patch"}
    for row, edits in ROWS.items():
        Lr = lab(f"row{row}", keep=False)
        if not (Lr.dir / "lab.json").exists():
            Lr.freeze()
            Lr.apply_edits(edits, label=f"row {row}")
        out = HERE / names[row] if names[row] else SCR / "row70-check.patch"
        res[out.name] = Lr.export_patch(out)
        if row == "70":  # the clone's row-70 edits reproduce diag/start_level.patch (headers aside)
            body = lambda p: [x for x in Path(p).read_text().splitlines() if not x.startswith(("---", "+++"))]  # noqa: E731
            res[out.name]["equals_start_level_patch"] = body(out) == body(HERE / "start_level.patch")
    alone = {}
    for pf in ["h3_plumbing.patch", "h3_row14_spill.patch", "start_level.patch", "h3_row113_literals.patch",
               "h3_row9_test_items.patch"] + H1 + H2:
        if pf in ("h2_quit_curve_evaluator_after_h1.patch", "g9_f1_design_fix.patch"):
            continue  # each applies on top of another patch only, by design (diag/README.md, H2 APPLY; the ranking's H1 row 58)
        with tempfile.TemporaryDirectory() as td:
            _head_tree(td)
            alone[pf] = _apply(td, HERE / pf)
    res["applies_to_head_alone"] = alone
    stack = {}
    with tempfile.TemporaryDirectory() as td:
        _head_tree(td)
        for pf in ["h3_plumbing.patch"] + H1 + H2:
            stack[pf] = _apply(td, HERE / pf)
        comp = {f: subprocess.run([sys.executable, "-m", "py_compile", f], cwd=td, capture_output=True, text=True).returncode == 0
                for f in PATCHED}
        imp = None
        if all(ok for ok, _ in stack.values()) and all(comp.values()):
            wm = Path(td) / WMREL
            r = subprocess.run([sys.executable, "-c", "import world, patterns, evaluate; print(world.SPILL, world.START_SCALE, "
                                "world.FAMILY_FORM, world.TEST_ITEM_TABLE, world.QUIT_CURVE, world.HELP_SPLIT)"],
                               cwd=wm, capture_output=True, text=True,
                               env={**os.environ, "PYTHONPATH": f"{wm}:{wm / 'evaluator'}", "OVERRIDE": "",
                                    "PYTHONDONTWRITEBYTECODE": "1"})
            imp = {"ok": r.returncode == 0, "out": r.stdout.strip(), "err": r.stderr.strip()[-800:]}
    res["stack"] = {"order": ["h3_plumbing.patch"] + H1 + H2, "apply": stack, "compile": comp, "import": imp}
    ok = (res["h3_plumbing.patch"]["applies_to_frozen_commit"] and all(a for a, _ in alone.values())
          and all(a for a, _ in stack.values()) and all(comp.values()) and imp and imp["ok"]
          and res["row70-check.patch"].get("equals_start_level_patch"))
    res["verdict"] = "PATCH APPLIES (H3 alone, per row alone, and the H3 -> H1 -> H2 stack)" if ok else "PATCH NOT READY"
    (OUT / "patch.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps({"alone": alone, "stack": res["stack"], "verdict": res["verdict"]}, indent=1, default=str))


def report():
    _floor_ok()
    L = lab()
    v = _verdicts(L)
    p = json.loads((OUT / "patch.json").read_text()) if (OUT / "patch.json").exists() else {}
    floor_v = json.loads((OUT / "floor.json").read_text())["verdict"]
    ready = floor_v == "FLOOR PASS" and p.get("verdict", "").startswith("PATCH APPLIES")
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "floor": floor_v, "row14": v["row14"], "row14_head_defect": v["row14_head_defect"],
           "row9": ("ROW 9: FLAG ON EQUALS THE WORKAROUND BIT FOR BIT" if all(json.loads((OUT / "floor.json").read_text())["N1"].values())
                    else "ROW 9: FLOOR FAIL"),
           "family": "FAMILY: CATEGORICAL FORM FAMILY_FORM (3 LEVELS)", "constants": v["constants"],
           "ff1_targets_moved_3se": v["ff1_targets_moved_3se"], "items_effect": v["items_effect"],
           "patch": "PATCH READY FOR MAIN SESSION" if ready else f"PATCH NOT READY: floor {floor_v}, patch {p.get('verdict')}",
           "unit": v["unit"]}
    (OUT / "report.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: rep[k] for k in ("floor", "row14", "row14_head_defect", "row9", "family", "constants",
                                          "ff1_targets_moved_3se", "patch")}, indent=1))


if __name__ == "__main__":
    {"setup": setup, "floor": floor, "effects": effects, "patch": patch, "report": report}[sys.argv[1]]()
