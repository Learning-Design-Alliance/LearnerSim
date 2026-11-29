# Cross-family code check: Amendment 4 DRAFT (HawkesKT built and trained as pyKT sets it up)

Branch gpudeep/hawkes-init at an earlier commit; blind excerpts (the amendment's sections 1-4, the diff of code/bench_pyktfit.py, the changed class, pyKT's own code). Advisory: each finding is checked against the code before anything changes.

## openai/gpt-6-sol (provider Azure, cost 0.027221)

**BLOCKING**
- `res["hawkes_pykt_setup"]["others_untouched"]`: It checks batch size for AKT and simpleKT, but checks float32 only for AKT. The self-test can pass if simpleKT is float64, contrary to §3. Check simpleKT’s parameter dtype too.

**MAJOR:** None.

**MINOR:** None.

The HawkesKT initialization, optimizer groups, batch size, and CPU/CUDA paths shown match the amendment; the other models’ training paths remain unchanged.

VERDICT: CHECKED WITH FIXES

## deepseek/deepseek-v4-pro-0813 (provider Novita, cost 0.01516482)

(no reply)

