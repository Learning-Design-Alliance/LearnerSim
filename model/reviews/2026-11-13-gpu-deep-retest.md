# Outside review: the fair GPU re-test of the deep rivals

Reviewer: openai/gpt-6-sol (asked for openai/gpt-6-sol; provider Azure), usage {"prompt_tokens": 1498, "completion_tokens": 807, "total_tokens": 2305, "cost": 0.0118135, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 1495, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.0118135, "upstream_inference_prompt_cost": 0.0037435, "upstream_inference_completions_cost": 0.00807}, "completion_tokens_details": {"reasoning_tokens": 516, "image_tokens": 0, "audio_tokens": 0}}; blind excerpts only (bench_gpudeep_review.py --retest).

## Prompt

```
CONDITIONS
A benchmark compares knowledge-tracing models (deep rivals: DKT, AKT, simpleKT, IEKT, HawkesKT) on held-out
learners. Its registration says every counted fit runs on CPU. The deep fits are 10-50x faster on GPU. A first test (limit:
CPU and GPU AUC within 1e-4 on one job) failed for DKT, AKT and simpleKT; it stands as run. That limit was set before
anyone had measured the CPU route against itself. A second, separately pre-registered test (written and committed before
it ran, on fresh jobs not used in the first) sets the limit from the CPU route's own spread across hosts:
RULE: for each deep model, a fresh registered job is run on at least 3 CPU pods on different hosts and on at least 2 GPU
pods (same code, deterministic GPU settings: torch.use_deterministic_algorithms(True), cuDNN deterministic, TF32 off,
CUBLAS_WORKSPACE_CONFIG :4096:8, a pinned CUDA build). The CPU spread is the largest pairwise absolute AUC difference among
the CPU runs. The model passes if every GPU run lies within that spread of the CPU runs' mean
(|AUC_GPU - mean_CPU| <= max CPU pairwise difference), and rule 5 (no input feature moves when later labels are flipped:
a check that no future label leaks into a prediction) passes on the GPU path. GPU-to-GPU reproducibility and
prediction-level differences are reported, not judged. A model whose CPU runs are byte-identical across hosts gets a
spread of 0, so it can pass only if the GPU runs match exactly. A model that passes would run its not-yet-started deep fits
on GPU (finished CPU fits are kept; every result records its device); a model that fails stays on CPU.
Background from the first test: the GPU fits start from the same initial weights as the CPU fits (built on the CPU, then
moved), but dropout and other training-time randomness are drawn from the device's own generator, so CPU and GPU training
follow different random draws.

RE-TEST TABLE (one fresh registered job per model)
model | job | CPU runs: AUC (host label, CPU model) | CPU mean | CPU spread | GPU runs: AUC (GPU) | |GPU - CPU mean| | max abs prediction diff CPU-CPU / GPU-GPU / CPU-GPU | reading by the rule
DKT | algebra0607 main fit | 0.790580 (H1, AMD EPYC 9754 128-Core Processor); 0.790580 (H2, AMD EPYC 9655 96-Core Processor); 0.790580 (H3, AMD EPYC 9654 96-Core Processor) | 0.79058 | 0.0 | 0.790479 (NVIDIA RTX 4000 Ada Generation); 0.790479 (NVIDIA RTX 4000 Ada Generation) | [0.000101, 0.000101] | 0.0 / 0.0 / 0.10951948165893555 | FAIL
AKT | bridge06 quarter fit | 0.790647 (H1, AMD EPYC 9655P 96-Core Processor); 0.791551 (H2, AMD EPYC 7702P 64-Core Processor); 0.790647 (H1, AMD EPYC 9655P 96-Core Processor); 0.790647 (H3, AMD EPYC 9654 96-Core Processor) | 0.790948 | 0.0009039290016118473 | 0.792150 (NVIDIA RTX A5000); 0.792150 (NVIDIA RTX A5000) | [0.001202, 0.001202] | 0.5955168604850769 / 0.0 / 0.5726648271083832 | FAIL
simpleKT | algebra0607 quarter fit | 0.783184 (H1, AMD EPYC 9654 96-Core Processor); 0.783994 (H2, AMD EPYC 7702P 64-Core Processor); 0.783994 (H3, AMD EPYC 7702P 64-Core Processor) | 0.783724 | 0.0008098606068988046 | 0.783035 (NVIDIA RTX A5000); 0.783035 (NVIDIA RTX A5000) | [0.000689, 0.000689] | 0.16287243366241455 / 0.0 / 0.5989084094762802 | PASS
IEKT | bridge06 quarter fit | 0.777351 (H1, AMD EPYC 9654 96-Core Processor); 0.776713 (H2, AMD EPYC 7702P 64-Core Processor); 0.776713 (H3, AMD EPYC 7702P 64-Core Processor) | 0.776926 | 0.0006373422271326312 | 0.777999 (NVIDIA RTX A5000); 0.777999 (NVIDIA RTX A5000) | [0.001074, 0.001074] | 0.20875507593154907 / 0.0 / 0.3840867877006531 | FAIL
HawkesKT | bridge06 quarter fit | 0.576098 (H1, AMD EPYC 9754 128-Core Processor); 0.576098 (H2, AMD EPYC 9655 96-Core Processor); 0.576098 (H3, AMD EPYC 7702P 64-Core Processor) | 0.576098 | 0.0 | 0.576119 (NVIDIA RTX A5000); 0.576119 (NVIDIA RTX A5000) | [2.1e-05, 2.1e-05] | 0.0 / 0.0 / 0.9999999999018664 | FAIL
(A repeated host label is the same machine; only its first run counts toward the 3 hosts.)
HawkesKT is reported only: its counted fits are on hold for an unrelated harness failure.

Rule 5 self-tests on the GPU path: {"dkt_ok": true, "pyktfit_ok": true}

QUESTION
For each model, answer on one line: MODEL: ACCEPTABLE | NOT ACCEPTABLE | ACCEPTABLE WITH CONDITIONS, then
the reason in one or two sentences. The question is whether, for counted fits of the benchmark, that model's GPU results
can be treated as equivalent to its CPU results under the rule above. Then list, briefly, anything in the excerpts that
undermines the test itself (a design flaw, a missing control, a reading the numbers do not support). Be strict: a
model passing a pre-written threshold is necessary, not sufficient.
```

## Reply

DKT: **NOT ACCEPTABLE** — Its CPU spread is zero, but both GPU AUCs differ from the CPU AUC.

AKT: **NOT ACCEPTABLE** — Both GPU AUCs are 0.001202 from the CPU mean, exceeding the 0.000904 CPU spread.

simpleKT: **ACCEPTABLE WITH CONDITIONS** — It passes the pre-registered AUC rule and the reported GPU rule-5 check. Before treating counted GPU fits as equivalent to CPU fits, the benchmark needs evidence that this result holds beyond one job and that the large CPU–GPU prediction differences do not materially affect its conclusions.

IEKT: **NOT ACCEPTABLE** — Its 0.001074 GPU deviation exceeds the 0.000637 CPU spread.

HawkesKT: **NOT ACCEPTABLE** — Its nonzero GPU deviation fails the zero-spread rule; its counted fits are also on hold.

**Limits of the test:** CPU and GPU training use different random draws, so the comparison does not isolate device effects. One job per model cannot establish equivalence across the remaining fits, and an AUC-spread pass does not establish prediction-level equivalence. The two rule-5 booleans do not, by themselves, show per-model coverage or prove that future-label flips leave predictions unchanged. Identical GPU runs establish reproducibility under those settings, not equivalence to CPU.
