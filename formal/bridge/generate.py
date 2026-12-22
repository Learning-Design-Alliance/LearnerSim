#!/usr/bin/env python3
"""Print the memory kernels (formal/bridge/memory_spec.py) as Python, as executable Lean, and as Memory.lean's ℝ text.

    python3 formal/bridge/generate.py            # write model/memory_kernels.py and formal/LearnerSimBridge/{MemoryKernels,Main}.lean
    python3 formal/bridge/generate.py --check    # exit 1 if either committed file differs from the printed text, or a
                                                 # kernel's ℝ text is not in formal/supports/LearnerSimSpec/Memory.lean

Standard library only. The printers keep the tree's operation order and parenthesise by precedence only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import memory_spec as M  # noqa: E402

PY_OUT = ROOT / "model" / "memory_kernels.py"
LEAN_OUT = ROOT / "formal" / "LearnerSimBridge" / "MemoryKernels.lean"
MAIN_OUT = ROOT / "formal" / "LearnerSimBridge" / "Main.lean"
MEMORY_LEAN = ROOT / "formal" / "supports" / "LearnerSimSpec" / "Memory.lean"

ATOM, APP, NEG, MUL, ADD, LOW = 1000, 100, 75, 70, 65, 0
PREC = {"+": ADD, "-": ADD, "*": MUL, "/": MUL}


def _paren(t, p, need):
    return f"({t})" if p < need else t


class Printer:
    """mode: py | float | real."""

    def __init__(self, mode, names=None):
        self.mode, self.names, self.lets = mode, names or {}, {}

    def num(self, n: M.Num):
        if self.mode == "py":
            return n.py
        v = n.value
        return str(int(v)) if v == int(v) else repr(v)

    def var(self, name):
        if self.mode == "real":
            t = self.names[name]
            return t, (APP if " " in t else ATOM)
        return name, ATOM

    def arg(self, e):
        t, p = self.p(e)
        return _paren(t, p, ATOM)

    def p(self, e):  # noqa: C901 (one case per node)
        if isinstance(e, M.Var):
            return self.var(e.name)
        if isinstance(e, M.Ref):
            if self.mode == "real" and e.name in self.lets:
                return self.p(self.lets[e.name])
            return e.name, ATOM
        if isinstance(e, M.Num):
            return self.num(e), ATOM
        if isinstance(e, M.Bin):
            q = PREC[e.op]
            a, pa = self.p(e.a)
            b, pb = self.p(e.b)
            return f"{_paren(a, pa, q)} {e.op} {_paren(b, pb, q + 1)}", q
        if isinstance(e, M.Neg):
            a, pa = self.p(e.a)
            if self.mode == "py":
                return f"-{_paren(a, pa, NEG + 1)}", NEG
            return (f"-{a}" if pa == ATOM else f"-({a})"), NEG
        if isinstance(e, M.Fn):
            if self.mode == "py":
                f = {"max": "np.maximum", "min": "np.minimum", "exp": "np.exp"}[e.name]
                return f"{f}({', '.join(self.p(x)[0] for x in e.args)})", ATOM
            f = {"max": "max", "min": "min", "exp": "Float.exp" if self.mode == "float" else "exp"}[e.name]
            return f + " " + " ".join(self.arg(x) for x in e.args), APP
        if isinstance(e, M.Ge0):
            a, pa = self.p(e.a)
            return (f"{a} >= 0", LOW + 1) if self.mode == "py" else (f"0 ≤ {a}", LOW + 1)
        if isinstance(e, M.AndNot):
            a, b = self.p(e.a)[0], self.p(e.b)[0]
            if self.mode == "py":
                return f"np.logical_and({a}, np.logical_not({b}))", ATOM
            return f"{a} && !{b}", LOW + 1
        if isinstance(e, M.Ite):
            c, a, b = self.p(e.cond)[0], self.p(e.a)[0], self.p(e.b)[0]
            if self.mode == "py":
                return f"np.where({c}, {a}, {b})", ATOM
            return f"if {c} then {a} else {b}", LOW
        if isinstance(e, M.Let):
            raise ValueError("a Let is printed by body()")
        if isinstance(e, M.Call):
            raise ValueError("calls are not used by the kernels yet")
        raise TypeError(e)

    def body(self, e, indent="    "):
        """Statements: Python assignments and a return; Lean `let`s (the ℝ text inlines a Let named in INLINE)."""
        out = []
        while isinstance(e, M.Let):
            if self.mode == "real" and e.name in INLINE_REAL:
                self.lets[e.name] = e.value
            elif self.mode == "py":
                out.append(f"{indent}{e.name} = {self.p(e.value)[0]}")
            else:
                out.append(f"{indent}let {e.name} := {self.p(e.value)[0]}")
            e = e.body
        last = self.p(e)[0]
        out.append(f"{indent}return {last}" if self.mode == "py" else f"{indent}{last}")
        return "\n".join(out)


INLINE_REAL = {"d"}            # Memory.lean writes setRet's G (new - ret) out each time; newS binds Rt with `let`


def py_kernel(k: M.Kernel) -> str:
    params = ", ".join(f"{v.name}: {'bool' if v.kind == 'bool' else 'float'}" for v in k.params)
    thms = ", ".join(f"`Memory.{t}`" for t in k.theorems) or "none yet"
    cons = "".join(f"\n    pre: {c}" for c in k.pre) + "".join(f"\n    post: {c}" for c in k.post)
    return (f"def {k.name}({params}) -> float:\n"
            f'    """{k.doc}\n{cons}\n\n'
            f"    Lean: `LearnerSimSpec.Memory.{k.lean_def}` (ℝ, proved: {thms});"
            f" `LearnerSimBridge.Memory.{k.name}` (Float, run by the bridge)."
            f'\n    """\n{Printer("py").body(k.body)}\n')


def lean_kernel(k: M.Kernel) -> str:
    sig = " ".join(f"({v.name} : {'Bool' if v.kind == 'bool' else 'Float'})" for v in k.params)
    return f"/-- {k.doc} -/\ndef {k.name} {sig} : Float :=\n{Printer('float').body(k.body, '  ')}\n"


def real_text(k: M.Kernel) -> str:
    return Printer("real", k.real).body(k.body, "")


PY_HEAD = '''"""The memory kernels: pure, typed-by-contract closed-form updates for one (learner, component) or an array of them.

GENERATED by formal/bridge/generate.py from formal/bridge/memory_spec.py; do not edit by hand (`generate.py --check`
fails on any difference). `model/world.py` calls these; `formal/LearnerSimBridge/MemoryKernels.lean` holds the same
trees as executable Lean, and `formal/supports/LearnerSimSpec/Memory.lean` the same trees over the reals, with the
proofs. The annotations name the scalar case (what CrossHair checks); world.py passes numpy arrays of the same
types, element by element. Nothing is read from a world, nothing is written, nothing is drawn.
"""
from __future__ import annotations

import math  # noqa: F401 (read by the contracts)

import numpy as np


def le_ulps(a, b, n):
    """a <= b + n units in the last place of b: a contract's float bound where rounding can break the real one."""
    a, b = float(a), float(b)
    for _ in range(n):
        b = math.nextafter(b, math.inf)
    return a <= b


'''

LEAN_HEAD = '''/-!
# The memory kernels as executable Lean (`Float`)

GENERATED by `formal/bridge/generate.py` from `formal/bridge/memory_spec.py`; do not edit by hand. The same trees
are `model/memory_kernels.py` (the Python LearnerSim runs) and, over the reals, the bodies of the definitions in
`formal/supports/LearnerSimSpec/Memory.lean`, where the invariants are proved. `Main.lean` runs these on the
bridge's inputs; `checks/test_memory_kernels.py::test_bridge` compares the outputs with the Python bit for bit.
Nothing is proved here: Lean has no lemmas about `Float`, so the proofs are over ℝ and the bridge carries them to
the doubles on the inputs it draws.
-/

namespace LearnerSimBridge.Memory

'''


def render_py() -> str:
    return PY_HEAD + "\n\n".join(py_kernel(k) for k in M.KERNELS)


def render_lean() -> str:
    return LEAN_HEAD + "\n".join(lean_kernel(k) for k in M.KERNELS) + "\nend LearnerSimBridge.Memory\n"


MAIN_HEAD = '''import LearnerSimBridge.MemoryKernels

/-!
# The bridge: run the memory kernels on inputs given as IEEE bit patterns

GENERATED by `formal/bridge/generate.py`; do not edit by hand. Each input line is a kernel name and its arguments,
a `Float` as the decimal value of its 64 bits and a `Bool` as 0 or 1; each output line is the result's 64 bits in
decimal. Bits, not decimal text, so no conversion rounds on the way in or out.

    cd formal && lake build memory-bridge && .lake/build/bin/memory-bridge < inputs.txt
-/

open LearnerSimBridge.Memory

def fl (s : String) : Float := Float.ofBits (s.toNat!.toUInt64)
def bl (s : String) : Bool := s == "1"

def run (w : List String) : Option Float :=
  match w with
'''


def render_main() -> str:
    arms = []
    for k in M.KERNELS:
        names = [f"a{j}" for j in range(len(k.params))]
        call = " ".join(f"({'bl' if v.kind == 'bool' else 'fl'} {n})" for v, n in zip(k.params, names))
        arms.append(f'  | ["{k.name}", {", ".join(names)}] => some ({k.name} {call})')
    return (MAIN_HEAD + "\n".join(arms) + "\n  | _ => none\n\n"
            "def main : IO Unit := do\n"
            "  let stdin ← IO.getStdin\n"
            "  let mut line ← stdin.getLine\n"
            "  while line != \"\" do\n"
            "    let w := (line.trim.splitOn \" \").filter (· != \"\")\n"
            "    match run w with\n"
            "    | some x => IO.println s!\"{x.toBits}\"\n"
            "    | none => if w != [] then IO.println \"error\"\n"
            "    line ← stdin.getLine\n")


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


def check() -> list[str]:
    bad = []
    for path, text in ((PY_OUT, render_py()), (LEAN_OUT, render_lean()), (MAIN_OUT, render_main())):
        if not path.exists() or path.read_text() != text:
            bad.append(f"{path.relative_to(ROOT)} differs from the generated text (run formal/bridge/generate.py)")
    mem = _norm(MEMORY_LEAN.read_text())
    for k in M.KERNELS:
        t = _norm(real_text(k))
        if t not in mem:
            bad.append(f"kernel {k.name}: its ℝ text is not in Memory.lean ({k.lean_def}): {t}")
        for th in k.theorems:
            if not re.search(rf"\btheorem {re.escape(th)}\b", MEMORY_LEAN.read_text()):
                bad.append(f"kernel {k.name}: theorem {th} is not in Memory.lean")
    return bad


def _refresh_hashes():
    """Record the printed kernels' hashes in SPEC.json for the drift guard. A kernel is tied to its proved definition by
    its ℝ text (check()), which is stronger than a hash; the hash keeps SPEC.json's function list complete."""
    import json
    sys.path.insert(0, str(ROOT / "tools"))
    import check_spec_drift as D
    spec_path = ROOT / "formal" / "supports" / "LearnerSimSpec" / "SPEC.json"
    spec = json.loads(spec_path.read_text())
    src = D.function_sources(PY_OUT)
    spec["hashes"]["model/memory_kernels.py"] = {k.name: D.sha(src[k.name]) for k in M.KERNELS}
    spec_path.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")


def main() -> int:
    if "--check" in sys.argv:
        bad = check()
        for b in bad:
            print("GENERATED DRIFT:", b)
        print("GENERATED KERNELS", "FAIL" if bad else "PASS", f"({len(M.KERNELS)} kernels)")
        return 1 if bad else 0
    if "--show-real" in sys.argv:
        for k in M.KERNELS:
            print(k.name, "::", _norm(real_text(k)))
        return 0
    PY_OUT.write_text(render_py())
    _refresh_hashes()
    LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    LEAN_OUT.write_text(render_lean())
    MAIN_OUT.write_text(render_main())
    print("wrote", *(p.relative_to(ROOT) for p in (PY_OUT, LEAN_OUT, MAIN_OUT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
