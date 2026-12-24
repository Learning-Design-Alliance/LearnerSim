"""
The classroom at a design's first day, simulated once and read back by every design that starts from it.

evaluate.run_component builds a classroom and teaches it to the design's start day, then tries each arm on a copy. At
400 learners the days before the start are about 15 of a job's 18 seconds, and two designs tried in the same world, on
the same seed, at the same size and start day live through the same ones. With EVALUATOR_WORLDS set to a folder, the
first job saves the classroom there and the others load it; evaluate.py run does this by itself, in a temporary folder
it deletes at the end. Unset (the default for a single job), every job simulates its own.

    EVALUATOR_WORLDS=~/worlds python3 evaluate.py job designs/a-spaced-retrieval.yaml base 0

The numbers are the same either way, byte for byte (checks/test_start_worlds.py). A saved classroom is found by a key
over everything that could change it: the source of every module of this repository that is loaded, every value and
function in them as they stand after the world's settings are applied (a function replaced by a switch counts, with what
it closes over), the seed, the start day, and the versions of Python and numpy and the processor features numpy uses.
Where something cannot be described exactly, or the days before the start change a module, nothing is saved and the job
simulates as before.

A saved classroom is a pickle, and loading one runs code: name only a folder you alone write to. At 400 learners each
is about 50 MB. Deleting any of them is always safe.
"""
from __future__ import annotations

import contextlib
import fcntl
import hashlib
import os
import pickle
import platform
import sys
import types
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
ENV = "EVALUATOR_WORLDS"


# what Python and dataclasses keep on a class beside its own methods and defaults
CLASS_WORKINGS = {"__dict__", "__weakref__", "__doc__", "__module__", "__annotations__", "__annotate__", "__annotate_func__",
                  "__annotations_cache__", "__dataclass_fields__", "__dataclass_params__", "__static_attributes__",
                  "__firstlineno__"}


class Unknown(Exception):
    """Something the key cannot describe exactly."""


def _feed(h, x, seen):
    """x into the hash h, by content; Unknown if its content cannot be read off."""
    if x is None or isinstance(x, (bool, int, float, complex, str, bytes)):
        h.update(f"{type(x).__name__}:{x!r};".encode())
        return
    if isinstance(x, (np.generic, np.dtype)):
        h.update(f"{type(x).__name__}:{x!r};".encode())
        return
    if id(x) in seen:  # a shared or recursive object: its place in the walk stands for it
        h.update(f"seen {seen[id(x)][0]};".encode())
        return
    seen[id(x)] = len(seen), x  # x is held, or a later object could be given its address and pass for it
    if isinstance(x, np.ndarray):
        if x.dtype.hasobject:
            raise Unknown("an array of objects")
        h.update(f"array {x.dtype.str} {x.shape} {x.flags.f_contiguous};".encode())
        h.update(x.tobytes())
    elif isinstance(x, (list, tuple)):
        h.update(f"{type(x).__name__} {len(x)};".encode())
        for v in x:
            _feed(h, v, seen)
    elif isinstance(x, (set, frozenset)):
        h.update(f"set {sorted(map(repr, x))};".encode())
        if not all(isinstance(v, (int, float, str, bytes, bool, tuple)) for v in x):
            raise Unknown("a set of objects")
    elif isinstance(x, dict):
        h.update(f"dict {len(x)};".encode())
        for k, v in x.items():
            _feed(h, k, seen)
            _feed(h, v, seen)
    elif isinstance(x, types.FunctionType):
        h.update(f"function {x.__module__}.{x.__qualname__};".encode())
        _feed(h, x.__code__, seen)
        _feed(h, x.__defaults__, seen)
        _feed(h, x.__kwdefaults__, seen)
        for c in x.__closure__ or ():
            _feed(h, c.cell_contents, seen)
        _feed(h, {k: v for k, v in vars(x).items() if k != "__wrapped__"}, seen)
    elif isinstance(x, types.CodeType):
        h.update(x.co_code)
        _feed(h, (x.co_names, x.co_varnames, x.co_freevars), seen)
        for c in x.co_consts:
            _feed(h, c, seen)
    elif isinstance(x, types.ModuleType):
        h.update(f"module {x.__name__};".encode())  # this repository's modules are walked by _modules()
    elif isinstance(x, type) and _ours(x):  # its methods as they stand: a switch may have replaced one
        h.update(f"class {x.__qualname__};".encode())
        for k in sorted(set(vars(x)) - CLASS_WORKINGS):
            _feed(h, k, seen)
            _feed(h, vars(x)[k], seen)
    elif isinstance(x, (property, staticmethod, classmethod)):
        h.update(type(x).__name__.encode())
        _feed(h, [x.fget, x.fset, x.fdel] if isinstance(x, property) else x.__func__, seen)
    elif isinstance(x, type(annotations)) or type(x).__qualname__ in ("_HAS_DEFAULT_FACTORY_CLASS", "_MISSING_TYPE"):
        h.update(type(x).__qualname__.encode() + (repr(x).encode() if isinstance(x, type(annotations)) else b""))
    elif isinstance(x, (type, types.BuiltinFunctionType, types.MethodType, np.ufunc)) or callable(x) and _library(x):
        h.update(f"named {getattr(x, '__module__', '')}.{getattr(x, '__qualname__', getattr(x, '__name__', ''))};".encode())
    elif isinstance(x, Path):
        h.update(f"path {x};".encode())
    elif type(x).__module__ == "types" and hasattr(x, "__dict__") or _ours(type(x)):
        h.update(f"object {type(x).__qualname__};".encode())
        _feed(h, dict(vars(x)), seen)
    else:
        raise Unknown(f"a {type(x).__module__}.{type(x).__qualname__}")


def _library(x):
    return str(getattr(x, "__module__", "")).split(".")[0] in ("numpy", "scipy", "functools", "math", "copy")


def _ours(cls):
    m = sys.modules.get(cls.__module__)
    return m is not None and _is_ours(m)


def _is_ours(m):
    f = getattr(m, "__file__", None)
    return bool(f) and Path(f).resolve().is_relative_to(ROOT)


def _modules():
    """This repository's loaded modules, but the harness itself (evaluate.py and what runs a job, not a classroom)."""
    skip = {Path(__file__).resolve(), Path(__file__).resolve().with_name("evaluate.py")}
    return [m for n, m in sorted(sys.modules.items())
            if n != "__main__" and _is_ours(m) and Path(m.__file__).resolve() not in skip]


def settings(mods=None) -> str:
    """The hash of every value and function of this repository's modules as they stand."""
    h, seen = hashlib.sha256(), {}
    for m in _modules() if mods is None else mods:
        h.update(f"{m.__name__};".encode())
        for k in sorted(vars(m)):
            if not (k.startswith("__") and k.endswith("__")):
                h.update(k.encode())
                _feed(h, vars(m)[k], seen)
    return h.hexdigest()


def key(W, seed, day) -> str:
    h = hashlib.sha256()
    for m in _modules():
        h.update(m.__name__.encode() + Path(m.__file__).read_bytes())
    from numpy._core._multiarray_umath import __cpu_features__ as cpu
    h.update(repr((settings(), int(seed), int(day), W.N_LEARNERS, platform.python_version(), np.__version__,
                   platform.machine(), sorted(k for k, on in cpu.items() if on),
                   [os.environ.get(v) for v in ("OPENBLAS_CORETYPE", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS")])).encode())
    return h.hexdigest()[:40]


def simulate(W, seed, day):
    w = W.build(seed)
    while w.day < day:
        W.school_day(w)
    return w


@contextlib.contextmanager
def _lock(path):
    """One job at a time per classroom: the others wait for the first to save it."""
    with open(path, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def start_world(W, seed, day, folder=None):
    """The classroom W.build(seed) taught to `day`, simulated or read back. W as evaluate.install left it."""
    folder = folder or os.environ.get(ENV)
    if not folder:
        return simulate(W, seed, day)
    try:
        mods = _modules()
        before, name = settings(mods), key(W, seed, day)
    except Unknown as e:
        print(f"start world not shared ({e})", file=sys.stderr)
        return simulate(W, seed, day)
    folder = Path(folder).expanduser()
    folder.mkdir(parents=True, exist_ok=True)
    f = folder / f"{name}.pickle"
    with _lock(folder / f"{name}.lock"):
        if f.exists():
            return pickle.loads(f.read_bytes())
        w = simulate(W, seed, day)
        if settings(mods) != before:  # the days before the start changed a module: a loaded classroom would miss it
            print("start world not shared (its days changed a module)", file=sys.stderr)
            return w
        tmp = f.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_bytes(pickle.dumps(w, protocol=5))
        tmp.replace(f)
        return w
