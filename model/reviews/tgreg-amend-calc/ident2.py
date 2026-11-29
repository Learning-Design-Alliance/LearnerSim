"""Optional 8th argument (a comma list of World fields left out of the hash) added for the amendment (C2). Reviewer's identity check (targets registration review, 11 Nov 2026). World module A under OVERRIDE_A against
module B under OVERRIDE_B, same seed: build plus DAYS school days; hash of every World field, extended over the
registration's ident.py: every numpy Generator's state (not only w.rng), lists/tuples of arrays at any depth, numpy
scalars, None. A raised exception hashes as its message.
Usage: python3 -I ident.py <whole-model dir> <pathA> <OVA> <pathB> <OVB> <seed> <days>"""
import hashlib, importlib.util, sys, os
import numpy as np
wm, pa, oa, pb, ob, seed, days = sys.argv[1:8]
seed, days = int(seed), int(days)
sys.path.insert(0, wm)

def feed(h, k, v, depth=0):
    if isinstance(v, np.ndarray):
        h.update(k.encode()); h.update(str(v.dtype).encode()); h.update(str(v.shape).encode())
        h.update(np.ascontiguousarray(v).tobytes())
    elif isinstance(v, np.random.Generator):
        h.update((k + str(v.bit_generator.state)).encode())
    elif isinstance(v, (np.generic, int, float, bool, str)) or v is None:
        h.update(f"{k}={v!r}".encode())
    elif isinstance(v, dict):
        for kk in sorted(v, key=str):
            feed(h, f"{k}.{kk}", v[kk], depth + 1)
    elif isinstance(v, (list, tuple)):
        h.update(f"{k}:len{len(v)}".encode())
        for i, a in enumerate(v):
            feed(h, f"{k}[{i}]", a, depth + 1)
    else:
        h.update(f"{k}:{type(v).__name__}".encode())

def run(path, ov):
    os.environ["OVERRIDE"] = ov
    sys.modules.pop("world", None)
    spec = importlib.util.spec_from_file_location("world", path)
    W = importlib.util.module_from_spec(spec); sys.modules["world"] = W; spec.loader.exec_module(W)
    try:
        w = W.build(seed)
        for _ in range(days):
            W.school_day(w)
    except Exception as e:
        return "RAISES " + type(e).__name__ + ": " + str(e)
    h = hashlib.sha256()
    for k in sorted(set(vars(w)) - set(filter(None, (sys.argv[8] if len(sys.argv) > 8 else "").split(",")))):
        feed(h, k, getattr(w, k))
    return h.hexdigest()

a, b = run(pa, oa), run(pb, ob)
print("IDENTICAL" if a == b else "DIFFERENT", "| A", a[:24], "| B", b[:24], "| seed", seed, "days", days)
