"""
Cross-model adversary for the review panel (PROCESS "Five lenses on a stuck problem"; David, 4 Nov 2026): send a stub, a design note or an excerpt of
the model's code to a model from a different provider and ask for the strongest objections. Every other reviewer on the
panel is the same model family, so they may share blind spots (the core-vs-culture study: two models agreed with each
other, κ .71, more than either agreed with the human coder, κ .56-.61).

Never sends anything under a `` directory, raw corpus data, or credentials. The reviewer model is recorded in
the review file (provenance, as CLAUDE.md requires for any model-written judgement). Calls go through shared.llm (the
programme's one OpenRouter caller: caching, metadata, exhaustion checks).

    python3 adversary.py <topic-slug> <file[:start-end]> [<file[:start-end]> ...] [--question "..."] [--model <slug>]
                         [--bears-on "<item / decision ids>"]
    -> reviews/<date>-adversary-<topic-slug>.md

Question 5 (from the first process retro: two adversary reviews of the memory P3 design missed that its rivals
predicted the same thing, PROCESS 26) asks whether the rivals can be told apart on the data proposed. `--bears-on`
writes PROCESS 29's `Bears on:` line into the review file, so the process ledger can link the use to its items and
decisions; the orchestrator gives it on every call.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
from shared import llm  # noqa: E402

DEFAULT_MODEL = "openai/gpt-6-sol"  # a different provider from the rest of the panel
FORBIDDEN = ("/research/", "/external/", "/data/raw", ".env")
PROMPT = """You are an adversarial reviewer of a scientific simulation model of school learners. You are from a different
model family than the other reviewers, so look for what they may share as blind spots. Your job is to find the
strongest objections, not to be balanced.

Below are excerpts (design text and/or code). Answer:
1. The structural assumptions this encodes that are not stated, and what each rules out (give a concrete case).
2. Where the mathematics restricts what can be represented (sign, rank, definiteness, functional form, identifiability,
   what is fixed by construction rather than learned or sourced).
3. Where a test or statistic could pass for the wrong reason, or cannot fail.
4. The single most important change you would make, and the evidence that would settle it.
5. Can the rivals be told apart on the data proposed? Has a separability check (the simplest rig, or simulated data at
   the proposed corpus's sample size) shown that each pair of rivals predicts a different result there? If not, say
   which pair predicts the same thing and why.
Be specific: cite the line or expression. Plain language. Under 700 words.

QUESTION FROM THE AUTHORS (if any): {question}

EXCERPTS:
{excerpts}
"""


def excerpt(spec: str) -> str:
    path, _, rng = spec.partition(":")
    p = (HERE / path).resolve() if not Path(path).is_absolute() else Path(path)
    s = str(p)
    if any(f in s for f in FORBIDDEN):
        raise SystemExit(f"refused: {path} is under a forbidden location")
    lines = p.read_text().splitlines()
    if rng:
        a, b = (int(x) for x in rng.split("-"))
        lines = lines[a - 1:b]
    return f"--- {p.relative_to(ROOT)}{(':' + rng) if rng else ''} ---\n" + "\n".join(lines)


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        raise SystemExit(__doc__)
    opt = {}
    for flag in ("--question", "--model", "--bears-on"):
        if flag in args:
            i = args.index(flag)
            opt[flag] = args[i + 1]
            del args[i:i + 2]
    topic, specs = args[0], args[1:]
    model = opt.get("--model", DEFAULT_MODEL)
    text = PROMPT.format(question=opt.get("--question", "none"), excerpts="\n\n".join(excerpt(s) for s in specs))
    llm.load_key()
    meta = {}
    reply = llm.call(model, text, seed=0, max_tokens=4000, temperature=0.3, meta=meta)
    if not reply:
        raise SystemExit("no reply (see shared.llm logs)")
    out = HERE / "reviews" / f"{dt.date.today().isoformat()}-adversary-{topic}.md"
    out.write_text(f"# Cross-model adversarial review: {topic}\n\nReviewer: {meta.get('model', model)} (asked for {model}), "
                   f"{meta.get('timestamp', '')}; excerpts: {', '.join(specs)}.\nAdvisory: objections to weigh, not a verdict; "
                   f"each is checked against the code and sources before anything changes.\n"
                   f"Bears on: {opt.get('--bears-on', 'not given')}\n\n{reply}\n")
    print(out)


if __name__ == "__main__":
    main()
