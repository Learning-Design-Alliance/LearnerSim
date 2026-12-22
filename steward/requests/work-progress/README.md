# Request: a licence for the open files, and when each unit of work was done

**Addressed to:** Pei Yuan Zhang and Wei Ji Ma, Center for Neural Science, New York University. Issue label `kind:data-request`.

**About:** Zhang & Ma (2024), "Temporal discounting predicts procrastination in the real world", *Scientific Reports*, [doi:10.1038/s41598-024-65110-4](https://doi.org/10.1038/s41598-024-65110-4). The anonymised data and scripts are on the Open Science Framework ([osf.io/z548y](https://osf.io/z548y)).

## The question

When people put work off until a deadline, is it because later rewards count for less, because the work is unpleasant, or because anything short of a perfect result feels worthless? The three can produce the same last-minute rush.

## Why your data can help

Your study has what most course logs lack: clear units of work, a record of when each was done over a whole semester, no incentive for finishing early, and separate measures of discounting and perfectionism for the same students.

## What we ask

1. **A licence, or your permission.** The project page sets no licence, so we have not downloaded the data. A standard licence on the project (CC BY 4.0, for example), or a comment here saying what use you allow, is all that is needed.
2. **What the time field holds.** Is each unit recorded by semester day only, or also by calendar date or clock time?
3. **If you have it, data where the timing of the reward changed for the same person:** for instance credit for each unit in one task and credit only on completion in another. That could separate discounting from the cost of the work, which one task with one deadline leaves mixed together.

For any such data, one row per person and unit of work:

| field | meaning |
|---|---|
| participant | a pseudonymous id |
| task, deadline, credit rule | what was required, by when, and how it was credited |
| unit and time finished | each unit of work with its date or time |
| final share completed | including people who did not finish |
| discounting and perfectionism scores | with the scale used |

## What we would compute

A model of day-by-day work towards a deadline, fitted to the timing of each unit, to see which of the three explanations the measured scores support.

## Size

The 194 students of the published study; for data with a change in reward timing, a few hundred people.

## Protection, credit and how to answer

The same for every request that asks for data to be shared: see [Requests to share data](../README.md#requests-to-share-data).
