"""The memory kernels, written once: the source of `model/memory_kernels.py` and `formal/LearnerSimBridge/MemoryKernels.lean`.

Each kernel is one closed-form state update of `formal/supports/LearnerSimSpec/Memory.lean`, for one (learner,
component), as an expression tree. `formal/bridge/generate.py` prints each tree three ways:

  - Python (numpy): the function `model/world.py` calls. Operations keep the order the tree gives, so the printed code
    computes the same IEEE doubles as the hand-written code it replaced (checked bit for bit by
    `checks/test_memory_kernels.py::test_world_uses_kernels`).
  - Lean `Float`: an executable definition, run by the bridge (`formal/LearnerSimBridge/Main.lean`) on the same inputs
    as the Python (`checks/test_memory_kernels.py::test_bridge`).
  - Lean `ℝ` text: the body of the proved definition in Memory.lean, which must appear there verbatim (whitespace
    aside). So the proved statement, the executable Lean and the running Python come from one tree; a change to one
    without the others fails `generate.py --check`.

Why not SymPy: SymPy puts expressions in canonical order (`1 + t/h` becomes `t/h + 1`, `a - b` becomes
`a + (-1) b`, a quotient becomes a product with a power), which changes the float operations, so code printed from
it is not bit-identical to the code it replaces. A small tree that keeps the written order is enough here.
"""
from __future__ import annotations

from dataclasses import dataclass, field


# ------------------------------------------------------------------------------------------------ the tree
class E:
    def __add__(s, o): return Bin("+", s, lift(o))
    def __radd__(s, o): return Bin("+", lift(o), s)
    def __sub__(s, o): return Bin("-", s, lift(o))
    def __rsub__(s, o): return Bin("-", lift(o), s)
    def __mul__(s, o): return Bin("*", s, lift(o))
    def __rmul__(s, o): return Bin("*", lift(o), s)
    def __truediv__(s, o): return Bin("/", s, lift(o))
    def __rtruediv__(s, o): return Bin("/", lift(o), s)
    def __neg__(s): return Neg(s)


@dataclass(frozen=True, eq=False)
class Var(E):
    name: str
    kind: str = "float"        # float | bool


@dataclass(frozen=True, eq=False)
class Num(E):
    value: float
    py: str                    # how Python writes it (0, 1, 1.0)


@dataclass(frozen=True, eq=False)
class Bin(E):
    op: str
    a: E
    b: E


@dataclass(frozen=True, eq=False)
class Neg(E):
    a: E


@dataclass(frozen=True, eq=False)
class Fn(E):
    name: str                  # max | min | exp
    args: tuple


@dataclass(frozen=True, eq=False)
class Ge0(E):
    """0 <= a (Python a >= 0)."""
    a: E


@dataclass(frozen=True, eq=False)
class Ite(E):
    cond: E                    # a Bool Var, Ge0, AndNot
    a: E
    b: E


@dataclass(frozen=True, eq=False)
class AndNot(E):
    """a and not b, both Bool."""
    a: E
    b: E


@dataclass(frozen=True, eq=False)
class Let(E):
    name: str
    value: E
    body: E


@dataclass(frozen=True, eq=False)
class Ref(E):
    """A name bound by Let; the Lean ℝ text prints the bound value's `real` form (as Memory.lean writes it)."""
    name: str


@dataclass(frozen=True, eq=False)
class Call(E):
    """Another kernel; `real` is how Memory.lean writes the call (its own definition)."""
    kernel: str
    args: tuple
    real: str


def lift(x):
    if isinstance(x, E):
        return x
    if isinstance(x, int):
        return Num(float(x), str(x))
    return Num(float(x), repr(float(x)))


def num(py: str) -> Num:
    return Num(float(py), py)


def mx(a, b): return Fn("max", (lift(a), lift(b)))
def mn(a, b): return Fn("min", (lift(a), lift(b)))
def exp(a): return Fn("exp", (lift(a),))


@dataclass
class Kernel:
    name: str                  # Python and Lean name
    params: list               # Var
    body: E
    doc: str
    lean_def: str              # the Memory.lean definition whose body holds the ℝ text
    real: dict = field(default_factory=dict)   # param name -> how Memory.lean writes it
    theorems: tuple = ()       # Memory.lean theorems that carry the invariants of this kernel
    pre: tuple = ()            # contracts (PEP 316, Python expressions over the parameters): CrossHair reads them from
    post: tuple = ()           # the docstring, the Hypothesis tests evaluate them; `__return__` is the result
    dom: dict = field(default_factory=dict)    # the range each float parameter is drawn from (lo, hi)


F = lambda n: Var(n)           # noqa: E731
B = lambda n: Var(n, "bool")   # noqa: E731

# ------------------------------------------------------------------------------------------------ the kernels
cal, tev, S, eps = F("cal"), F("tev"), F("S"), F("eps")
RET = Kernel(
    "ret", [cal, tev, S, eps],
    exp(-mx(cal - tev, num("0")) / mx(S, eps)),
    "`_g9_m1_ret`: the labile trace's retrievability at time cal, `exp(-max(cal - tev, 0) / max(S, eps))`.",
    "ret", {"cal": "cal", "tev": "s.tev", "S": "s.S", "eps": "c.eps"},
    ("ret_pos", "ret_le_one", "ret_antitone"))

theta, lo, L, G, r, new = F("theta"), F("lo"), F("L"), F("G"), F("ret"), F("new")
d = Ref("d")
SET_RET = Kernel(
    "set_ret_theta", [theta, lo, L, G, r, new],
    Let("d", G * (new - r),
        Ite(Ge0(d), theta + mn(d, mx(L - theta, num("0"))), mx(theta + d, mn(theta, lo)))),
    "`_g9_set_ret`'s theta: ret moves to new and theta by `d = G (new - ret)`; a rise is capped at the limit L, a fall "
    "stops at `min(theta, lo)` (lo is theta0, or the permanent level under G9_DL).",
    "setRet", {"theta": "s.θ", "lo": "s.θ0", "L": "s.L", "G": "s.G", "ret": "s.ret", "new": "new"},
    ("setRet_fall_ge", "setRet_fall_le", "setRet_fall_eq", "setRet_le_limit"))

tp, tn, half = F("t_prev"), F("t_now"), F("half")
FACTOR = Kernel(
    "factor", [tp, tn, half],
    (num("1") + tp / half) / (num("1") + tn / half),
    "`decay_to`'s DUR_FORM 0 decay factor from t_prev to t_now days after the last practice, half-life half.",
    "factor", {"t_prev": "tPrev", "t_now": "tNow", "half": "half"},
    ("factor_mul",))

th0, peak, FF = F("theta0"), F("peak"), F("FF")
FLOOR = Kernel(
    "floor_of", [th0, peak, FF],
    mx(th0, FF * peak),
    "`decay_to`'s component floor (R30_FLOOR_GAIN 0): `max(theta0, FLOOR_FRAC peak)`.",
    "floorOf", {"theta0": "s.θ0", "peak": "s.peak", "FF": "c.FF"})

fl, x, f = F("floor"), F("x"), F("f")
TOWARD = Kernel(
    "toward", [fl, x, f],
    fl + (x - fl) * f,
    "`decay_to`'s step above a floor: x moves to `floor + (x - floor) f` (theta by the factor; familiarity likewise).",
    "compStep", {"floor": "floorOf c s", "x": "s.θ", "f": "factor tPrev tNow s.half"},
    ("decayTo_θ_le", "decayTo_θ0_le", "decayTo_above", "decayTo_split"))

FF2, RFF, fpk = F("FF"), F("RFF"), F("fam_peak")
FAM_FLOOR = Kernel(
    "fam_floor", [FF2, RFF, fpk],
    mn(FF2 * RFF, num("1.0")) * fpk,
    "`decay_to`'s familiarity floor: `min(FLOOR_FRAC ROLE_FLOOR_FAM, 1) fam_peak`.",
    "famStep", {"FF": "c.FF", "RFF": "c.roleFloorFam", "fam_peak": "s.famPeak"})

dg, ea = F("dg"), F("eps_add")
G9_ADD = Kernel(
    "g9_add", [G, dg, r, ea],
    G + dg / mx(r, ea),
    "`_g9_add`: a positive gain dg enters the labile strength G as `dg / max(ret, eps_add)`.",
    "g9Add", {"G": "s.G", "dg": "dg", "ret": "s.ret", "eps_add": "c.epsAdd"})

gap, ok, G2, fail, hmax = F("gap"), B("ok"), F("G2"), F("fail"), F("hmax")
SPACE = Kernel(
    "space_mult", [half, gap, ok, G2, fail],
    Ite(ok, num("1") + G2 * (num("1") - num("1") / (num("1") + gap / half)), fail),
    "`space` (v7h, M1S 0, M1F 0): the half-life multiplier of a new day's first retrieval, gap days after the last "
    "practice: `1 + SP_G2 (1 - R)` on a success, `R = 1 / (1 + gap / half)`, SP_FAIL on a failure.",
    "spaceMult", {"half": "half", "gap": "gap", "ok": "ok", "G2": "c.spG2", "fail": "c.spFail"},
    ("space_le_max", "space_same_day"))

seen, succ, success, T1, S1, m, AS = B("seen"), B("succ"), B("success"), F("T1"), F("S1"), F("m"), F("AS")
Rt = Ref("Rt")
NEW_S = Kernel(
    "new_s", [S, tev, cal, seen, succ, success, eps, T1, S1, m, AS],
    Let("Rt", Ite(seen, exp(-mx(cal - tev, num("0")) / mx(S, eps)), num("0")),
        Ite(AndNot(success, succ), mx(S, S1),
            Ite(success, S * (num("1") + (m - num("1")) * (num("1") - Rt) / (num("1") - exp(Neg(num("1"))))),
                Ite(seen, S, T1) + T1 * AS * (num("1") - Rt)))),
    "`_g9_m1_event`'s new stability (G9_M1_FB 0): a first success `max(S, S1)`; a later success "
    "`S (1 + (m - 1)(1 - Rt) / (1 - e^-1))`; otherwise `S0 + T1 AS (1 - Rt)`, S0 = S once seen, else T1; Rt is ret "
    "at the event when seen, else 0.",
    "newS", {"S": "s.S", "tev": "s.tev", "cal": "cal", "seen": "s.seen", "succ": "s.succ", "success": "success",
             "eps": "c.eps", "T1": "c.T1", "S1": "c.S1", "m": "c.m", "AS": "c.AS"},
    ("newS_success_ge",))

# ------------------------------------------------------------------------------------------------ contracts
# Stated on the doubles, with no tolerance; a bound that rounding can break by a unit in the last place says so with
# le_ulps (formal/bridge/README.md, "Float bounds"). Every contract assumes finite inputs.
FIN = "all(math.isfinite(v) for v in ({}))"


def contract(k, dom, pre=(), post=()):
    floats = [v.name for v in k.params if v.kind == "float"]
    k.dom, k.pre, k.post = dom, (FIN.format(", ".join(floats) + ("," if len(floats) == 1 else "")),) + tuple(pre), \
        tuple(post)


contract(RET, {"cal": (-10, 3000), "tev": (0, 2000), "S": (1e-12, 1e4), "eps": (1e-9, 1e-9)},
         ["eps > 0"],
         ["0 <= __return__ <= 1",                                               # ret_le_one, and ret_pos's float form:
          "__return__ > 0 or max(cal - tev, 0) / max(S, eps) > 708"])           # positive until exp underflows
contract(SET_RET, {"theta": (-3, 3), "lo": (-3, 3), "L": (-3, 6), "G": (0, 5), "ret": (0, 1), "new": (0, 1)},
         ["G >= 0"],
         ["__return__ >= min(theta, lo)",                                       # setRet_fall_ge
          "new > ret or __return__ <= theta",                                   # setRet_fall_le
          "new < ret or le_ulps(__return__, max(theta, L), 1)"])                # setRet_le_limit, within 1 ulp
contract(FACTOR, {"t_prev": (0, 400), "t_now": (0, 800), "half": (0.01, 1000)},
         ["0 <= t_prev <= t_now", "half > 0"],
         ["0 < __return__ <= 1"])
contract(FLOOR, {"theta0": (-3, 3), "peak": (-3, 6), "FF": (0, 1)}, [],
         ["__return__ >= theta0 and __return__ >= FF * peak"])
contract(TOWARD, {"floor": (-3, 3), "x": (-3, 6), "f": (0, 1)},
         ["0 <= f <= 1", "floor <= x"],
         ["floor <= __return__",                                                # decayTo_θ0_le
          # decayTo_θ_le: exact when x - floor is exact (Sterbenz, floor >= x / 2); otherwise the step can land above
          # x by rounding, by up to 2 ulps of |x| + |floor| (toward(-3, 1e-12, 1) = 1.00009e-12: 1e-12 + 8.9e-17)
          "floor < x / 2 or __return__ <= x",
          "__return__ - x <= 2 * math.ulp(abs(x) + abs(floor))"])
contract(FAM_FLOOR, {"FF": (0, 1), "RFF": (0, 3), "fam_peak": (0, 1)},
         ["FF >= 0 and RFF >= 0 and fam_peak >= 0"],
         ["0 <= __return__ <= fam_peak"])
contract(G9_ADD, {"G": (0, 5), "dg": (0, 2), "ret": (0, 1), "eps_add": (1e-6, 1e-6)},
         ["G >= 0 and dg >= 0 and eps_add > 0"],
         ["__return__ >= G"])
contract(SPACE, {"half": (0.01, 1000), "gap": (0, 400), "G2": (0, 3), "fail": (0.1, 1)},
         ["half > 0 and gap >= 0 and G2 >= 0"],
         ["not ok or __return__ >= 1", "ok or __return__ == fail"])            # space_le_max needs the cap; see world
contract(NEW_S, {"S": (1e-3, 1e4), "tev": (0, 2000), "cal": (0, 3000), "eps": (1e-9, 1e-9), "T1": (1e-3, 50),
                 "S1": (1e-3, 500), "m": (1, 10), "AS": (0, 5)},
         ["S > 0 and T1 > 0 and S1 > 0 and m >= 1 and AS >= 0 and eps > 0", "not seen or cal >= tev"],
         ["not success or __return__ >= S",                                     # newS_success_ge
          "__return__ > 0"])

KERNELS = [RET, SET_RET, FACTOR, FLOOR, TOWARD, FAM_FLOOR, G9_ADD, SPACE, NEW_S]
