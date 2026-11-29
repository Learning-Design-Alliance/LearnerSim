# Independent review (2026-11-03-gated-harm-implementation-review): are the existing harm modes byte-identical after the
# implementation? Loads score.py from a given source file (default: the working tree) as module "score", then runs
# every past scorer's SPEC with run(spec, write=False) and prints a hash of its lines and summary. Nothing is written.
#     python3 traces/gated_review_identity.py [score_source.py]
import hashlib, importlib, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "score.py")
spec = importlib.util.spec_from_loader("score", loader=None)
mod = importlib.util.module_from_spec(spec)
mod.__file__ = os.path.join(HERE, "score.py")  # resolve patterns.py, targets.py, out/ as the real scorer does
sys.modules["score"] = mod
exec(compile(open(src).read(), mod.__file__, "exec"), mod.__dict__)
for name in ("score_v8e4", "score_v8e5", "score_v8e6", "score_v8f", "score_v8f_r5", "score_v8f_r6", "score_v8f_r7",
             "score_v8g_c1", "score_v8g_c2"):
    try:
        m = importlib.import_module(name)
        for std in (True, False):
            L, summ = mod.run(m.SPEC, standard=std, write=False)
            h = hashlib.sha256(("\n".join(L) + json.dumps(summ, sort_keys=True, default=mod._js)).encode()).hexdigest()[:16]
            print(name, "standard" if std else "registered", h, summ.get("verdict", "")[:40])
    except Exception as e:  # noqa: BLE001
        print(name, "ERROR", type(e).__name__, str(e)[:80])
