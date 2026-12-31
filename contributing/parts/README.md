# Swap a part

The simulator is made of parts: one says how a memory fades, one how hard a learner tries today, one when somebody gives up. If you
think one is wrong, you can write another with the same plugs, put it into the running simulator on your own computer, and see what
changes and where. You change no file of ours.

No code? Use the form
[Propose a part](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=propose-part.yml). Plain words are enough.

## Try it

Get the files as [CONTRIBUTING.md](../../CONTRIBUTING.md) says ("To add a file yourself"). You need Python 3.13. Then, in the folder
`LearnerSim`:

    python3 -m pip install -r model/requirements.txt -r checks/requirements-spec.txt     # once
    python3 tools/try_part.py contributing/parts/example_lasting_share.py                # a part that works: under two minutes
    python3 tools/try_part.py contributing/parts/broken/steeper_giving_up.py             # one that is wrong on purpose

The first prints a table of what the part changes. The second stops at a promise the part breaks and shows the simplest case that
breaks it. Then make your own:

    cp contributing/parts/example_lasting_share.py contributing/parts/my_part.py
    # change it into your part; its sheet says what it is handed and what it must give back
    python3 tools/try_part.py contributing/parts/my_part.py --quick                      # the checks only: under a minute
    python3 tools/try_part.py contributing/parts/my_part.py

Every part has a **size**. At the size `OFF` it must be the model's own part, exactly. Then the size says how much of your idea is in,
and none is a possible answer. The example mixes by adding, a bit of the present part and a bit of yours. That suits every part but
`slow-forgetting`, where you multiply (its sheet says how).

A file may also say, under `ABOUT`, where the idea holds (`holds_for`), what nobody has checked (`never_checked`) and what is in doubt
(`doubt`). The tool prints them below its table.

**A part to try, off by default:**
[discouragement reaches the other subjects](discouragement_reaches_other_subjects.py).

## The parts you can swap

Each has a sheet: what it is handed, what it gives back, in which unit and range, what it may not touch, what must always hold, the
research it rests on, its known rivals, and what would tell them apart. A check compares every sheet with the code.

| part | what it says | hands its answer to |
|---|---|---|
| [`question-memory`](sheets/question-memory.yaml) | how much memory for a question is left after some days | answering the same question again |
| [`slow-forgetting`](sheets/slow-forgetting.yaml) | how much of a skill is kept over weeks without practice | the learner's level |
| [`learning-pace`](sheets/learning-pace.yaml) | how much more one learner gains than another from the same work | the gain from a lesson or a try |
| [`answering`](sheets/answering.yaml) | the chance of working out a question, from how well skill and question match | right and wrong answers |
| [`room-in-mind`](sheets/room-in-mind.yaml) | how many pieces a learner can keep in mind | overload |
| [`effort-today`](sheets/effort-today.yaml) | how hard a learner tries today | answers, learning, time and guessing in practice |
| [`carried-discouragement`](sheets/carried-discouragement.yaml) | how far discouragement after failures in one subject reaches the others | how hard a learner tries today |
| [`giving-up`](sheets/giving-up.yaml) | how likely a learner is to stop after a wrong answer | how much practice gets done |

**Parts that cannot be taken out alone yet:**

- **The gain from one try.** It is worked out in the middle of the long step that answers a question, together with hints, guessing and
  overload. You can swap what goes into it (the pace, the effort, the room in mind), not how they are put together.
- **What overload costs**, for the same reason.
- **The quick forgetting in the first days.** Two rules hold the same fading curve: the one that lets a skill fade and the one that
  strengthens it when it is practised. Changing one alone would make them disagree.
- **What an answer does to the memory for a question.** It writes straight into the learner's record and hands on nothing that a part
  could give instead.
- **Wrong ideas, and help between classmates.** Each is several steps that share records and random numbers.

If you want one of these, say so in the form: that tells us which to take apart first. A single formula inside them can still be
questioned with a [rival rule](../rivals/README.md).

## Is the plug itself wrong?

Parts hand each other only what the sheets list. Two learners who look the same there may still go different ways afterwards, because
something about them was not handed on. Finding such a gap is worth more than a better formula, since no part can make up for what it
is never told. Use the form
[Propose a change to what parts hand each other](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=propose-plug.yml).

## The bars

| bar | who checks |
|---|---|
| **1 It plugs in.** It takes and gives what the sheet says: names, units, ranges. | `try_part.py` |
| **2 Its promises hold** for every input tried, or are [proved](../proofs.md). | `try_part.py`; Lean, for a proof |
| **3 Off means unchanged.** At the size `OFF`, every number is the same to the last digit. | `try_part.py` |
| **4 It differs somewhere that somebody could measure**, and says where. | `try_part.py` shows where it differs; you say how to measure it, and a person reads that |
| **5 It rests on a source**, or says `NONE`. | `try_part.py` looks that it is filled in; a person reads the source |
| **6 It works beside the other parts**, tested with all of them in, not only alone. Parts that each pass alone, or in pairs, can still go wrong together. | a longer run by the maintainers; `--beside OTHER.py` lets you try one pair yourself |
| **7 It forecasts results that no contributor has seen**, better than the present part does, and is nowhere shown to be worse. | the maintainers' [monthly validation](../../CONTRIBUTING.md#monthly-validation) |

**A part that passes 1 to 6 goes on the shelf**: it is in the repository, it can be switched on, and it is off by default. **Only bar 7
makes it the default.** A part on the shelf is a possibility, not a finding.

## What the table means

Twice the same schools live through the same days, once without your part and once with it, and start each day from the same random
numbers. The table shows the difference, never how the simulator itself does.

- **Moves**: the difference is at least five times as large as its uncertainty over the schools, so chance hardly ever does it.
- **No clear change**: these few small schools could not tell. It does not mean "no effect".
- **Moving a simulated result is not evidence that people learn like that.** It says what would follow if they did.

## What must be handed on from day to day?

    python3 tools/wire_check.py --part contributing/parts/my_part.py

Parts can each be right alone and go wrong together, because what one hands to the next carries too little. This asks it over time: two single
returns to a skill are put together and held against the third day, with only the day's score handed on, with a level that does not know earlier
visits, and with one that does. It runs with your part and without it, in under a minute. If your part changes which of the three is enough, that
is worth a line in your pull request. It also reads a log of your own (learner, step, day, right), on your own computer.

## What may be said when a run ends

    python3 tools/claim_report.py --decision "move on" --looks next-day=80 elsewhere=80 --together 64 --right 4 --ask-class --looked 80

"May I say that this group has learned this?" The answer comes with its conditions: which looks were taken, on how many, at least and at most how
many of the whole group meet them all, and what one more look could change. You set the bars, one for each look and
one for all together, so a strong look can't make up for a weak one; there are none of ours. What a class itself would
say has a line of its own, which the simulator can't fill. It looks at a copy, so it changes no run. This has nothing to do with whether a part is
right: it is about made-up learners.

## Send it in

    python3 tools/check_my_change.py

Commit, push, and open a pull request to `dev` with the [form for a part](../../.github/PULL_REQUEST_TEMPLATE/part.md) (add
`?template=part.md` to the address of the new pull request). GitHub runs `try_part.py` on your file and shows the table. If a promise on
a sheet stands in the way of a good idea, say so: a promise can be wrong too.
