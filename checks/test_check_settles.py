#!/usr/bin/env python3
"""tools/check_settles.py on the shapes it is for: earlier faults are reported, code that says it settled is not.

    python3 checks/test_check_settles.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check_settles as C  # noqa: E402

# E3's stage-1 ability step before #621: six Newton steps, kept whether or not they had settled
THETA = """
def theta_step(y, b, A, th):
    for _ in range(6):
        p = 1 / (1 + np.exp(-(A * th - b)))
        g = (A * (y - p)).sum(1) - th
        h = (A * A * p * (1 - p)).sum(1) + 1
        th = th + g / h{tail}
    return th
"""
BREAK = "\n        if np.abs(g / h).max() < 1e-8:\n            break"
FIT = "def fit(f, x0):\n    r = minimize(f, x0){tail}\n    return r.x\n"


def kinds(source):
    return [k for _, _, k in C.scan(source)]


def test_unsettled_is_reported():
    assert kinds(THETA.format(tail="")) == ["loop"]
    assert kinds(THETA.format(tail=BREAK)) == ["loop"], "a break alone does not say what happens when the steps run out"
    assert kinds(FIT.format(tail="")) == ["optimizer"]
    assert kinds("def em(q):\n    for _ in range(50):\n        w = e_step(q)\n        q = m_step(w)\n    return q\n") == ["loop"]


def test_settled_is_not():
    assert not kinds(THETA.format(tail=BREAK + "\n    else:\n        raise RuntimeError('unsettled')"))
    assert not kinds(FIT.format(tail="\n    assert r.success"))
    assert not kinds(THETA.format(tail="").replace("range(6):", "range(6):  # settles: exact after one step, the target is quadratic"))
    assert kinds(THETA.format(tail="").replace("range(6):", "range(6):  # settles:")) == ["loop"], "a note needs a reason"


def test_other_loops_are_not():
    for body in ("total += f()", "total = total + f()", "x = f()"):
        assert not kinds(f"def g(total, lo, hi):\n    for _ in range(9):\n        {body}\n"), body
    assert not kinds("def bisect(lo, hi):\n    for _ in range(60):\n        mid = (lo + hi) / 2\n        lo, hi = (mid, hi) if f(mid) else (lo, mid)\n")
    assert not kinds("def z(opt):\n    opt.minimize(x)\n")


def test_only_new_ones_count():
    old, both = THETA.format(tail=""), THETA.format(tail="") + FIT.format(tail="")
    assert C.new_ones(old, old) == [] and [k for *_, k in C.new_ones(old, both)] == ["optimizer"]
    assert len(C.new_ones(None, both)) == 2


TESTS = [test_unsettled_is_reported, test_settled_is_not, test_other_loops_are_not, test_only_new_ones_count]

if __name__ == "__main__":
    for t in TESTS:
        t()
        print(f"PASS  {t.__name__}")
    print("CHECK SETTLES PASS")
