# Worker brief template

Every agent brief in this study starts from this file (David, 7 Nov: "fix or prime the helpers that aren't efficient").
Workers scored lowest of all agent kinds on the process scorecard (68% of known uses changed a decision or caught an
error, 35% of all uses). The failures on 6-7 Nov were the same few, so each now has a line below that the brief fills in.
Paste the filled template into the brief; leave no field blank (write "none" where it truly is none).

```
GOAL: <one sentence: what is built, checked or fixed>
FEEDS: <the decision or registration this output is for, e.g. "flight 2 retention registration" or "coupling
        target">; the run ends with ONE verdict string from: <list them, written now>
INPUTS: <the files to read, by path>. DO NOT READ: <model outputs for these targets / literature notes /
        [PREREGISTRATION.md](PREREGISTRATION.md) / sealed outputs / anything else this role must be blind to>; anything unpublished.
PRIOR FIRST: write <the predictions, with probabilities and the verdict rule> to out/ledger/prior-<slug>.json and
        commit it BEFORE opening any harness output or running anything. If you have already seen a result, say so in
        the prior file and score that prior 0.
LIMITS: at most <n> cores, nice 19, spent seeds/data only; stop after <time or runs>; stop early and report if <the
        stop rule> happens.
DATA: raw rows and per-row outputs stay in the working copy; register any new scratch env var under not_data in
        data/data-sources.json in the same commit.
COMMIT: before you START editing files you will commit (not just before the commit), create the pause file
        <your-agent-or-slug>
        and remove it after the push (the auto-commit waits while any pause file exists, so your commit keeps its
        message). Commit with explicit paths (`git commit -m "..." -- <your files>`): a plain `git commit` also
        commits whatever another session has staged. Never `git commit --no-verify`; retry on an index lock, never delete one.
LEDGERS: discovery entry (prior recorded first) and items.py move (kind required) through the existing tools; no
        decision-log writes: propose a decision line instead.
LONG JOBS: any job that may run past 2 hours is launched DETACHED (setsid nohup ... &), never as the tracked task
        itself: a tracked task (Bash run_in_background) is killed at its 2-hour limit and takes the job with it. Beside
        it run a tracked WATCHER (`while pgrep -f <job> ...; do sleep 120; done`, timeout 7200000), restarted at every
        limit until the job ends. Checkpoint the job if it can be checkpointed.
SAFETY: never print environment values (PROCESS 41: names only, test presence with [ -n "${VAR:+x}" ]).
        A refusal (an access denial, a repository not enabled, a sign-in) is reported, never routed around by
        another address or tool for the same resource.
REPORT: the verdict string; numbers with their uncertainty; priors against outcomes; the proposed decision line; files
        touched; and the closing line, exactly one of:
        LEDGER OUTCOME: changed a decision | caught an error | no change
```

Why each line exists (the 6-7 Nov failures it answers):
- FEEDS and the verdict list: several workers finished with nothing a decision could use.
- DO NOT READ: two workers read model values they were meant to be blind to (K55 drafter, K55 grade applier).
- PRIOR FIRST: four workers ran a check before recording its prior, so the run scored nothing.
- COMMIT pause file (10 Nov: create it before editing, not before committing; two sweeps that day came from edits made
  in the gap): the auto-commit swept workers' half-written files into "work in progress" commits, so their own
  commit messages were lost and half-edited states landed.
- LONG JOBS (18 Nov): the rule lived only in CLAUDE.md and said what the watcher does, not that the job must not be
  the tracked task. On 17 Nov G5 lost hours to a detached job with no watcher; on 18 Nov its extract was run as the
  tracked task itself and killed at the 2-hour limit, 22 of 26 floor worlds in, costing about two hours more.
- LEDGER OUTCOME line: 30% of uses had no recorded outcome; the closing line makes it part of every report.
