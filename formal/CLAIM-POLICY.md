# Claim policy: completion, scoped mastery and forecasts (PROPOSED)

**Status: proposed, not adopted.** This is a proposed policy for anyone issuing statements from a learner model. It
changes no estimator, no claim reader and no model output in LearnerSim. `LearnerSimAudit/ClaimPolicy.lean` checks
the policy's logic; `examples/claim-policy-record.json` is a synthetic, unsigned record of it.

It was drafted with OpenAI's ChatGPT from the whole-model connection audit (`AUDIT.md`), and ported and checked by
Claude Code.

## Three decisions, each with its own scope

| statement | what it rests on | when its evidence is missing |
|---|---|---|
| **Course completed** | the course's existing completion requirements and its assessment record | apply the existing completion policy; an unresolved mastery or forecast decision does not affect it |
| **Mastery demonstrated, in a defined task domain** | an assessment judged against a validated standard for the named competency, its eligible tasks and its conditions | completion stays available; the mastery statement is withheld or narrowed |
| **Retention or transfer forecast** | a versioned forecast and a validation record for exactly its outcome, context, population and horizon, and its model | completion and any grounded mastery statement stay available; the forecast is recorded as withheld or under study |

The three are decided independently: no forecast input can change the completion or mastery decision
(`completion_and_mastery_independent_of_forecast`). A forecast is publishable only when its validation record has the
same key, meaning the same source scope, target scope, model version and outcome version
(`forecast_requires_matching_validation`). A forecast with no validation is withheld
(`forecast_without_validation_withheld`). A validated same-domain 30-day retention forecast does not license a
workplace context, a new task domain, a 60-day horizon or a new estimator version
(`eligible_retention_does_not_license_transfer`, `new_estimator_cannot_reuse_old_validation_by_default`). Exact
matching is a conservative choice; a broader rule would need a stated and tested relationship between scopes.

A scope names the competency version, the task-domain version, the context, the conditions, the criterion, the
intended population, the reference event and the horizon from it. "30 days after the qualifying assessment" and "30
days after the last practice" are different targets.

## What a model would need to support a forecast

1. **Define the forecast target before fitting**: a future latent state's success probability averaged over an
   explicit target task pool, under stated supports and scoring, with the competency, task-pool and rubric versions,
   target context, population, horizon and reference event pinned.
2. **Separate retention from transfer.** Same-domain retention propagates the state and its uncertainty through the
   chosen forgetting model to the horizon. A new context or domain needs its own response or transfer mapping, with
   its own validation and its critical task requirements mapped. Widening an interval does not establish that mapping.
3. **Name the quantity in the record.** The posterior mean of target-task success and the posterior mass above a
   domain mastery cut answer different questions. Record which one, the criterion and threshold, the kind of
   uncertainty, the estimator version and the validation it rests on. A predicted-proficiency threshold is a separate
   decision from permission to show an estimate. Next-answer accuracy is not evidence of a calibrated forecast.
4. **Try it in shadow mode first**: one competency and existing course decisions; a same-domain retention case before
   any next-course or workplace transfer; count claim coverage and false mastery on independently judged follow-up
   work, including missing follow-up, by context and learner subgroup; check that the comparison can detect a
   difference that matters before reading it.

## What is checked and what is not

Lean checks the logic above. The assessment, validation and review flags are inputs: nothing infers them from learner
records, and nothing proves an assessment or a forecast educationally valid. There is no integration with any claim
reader, issuer or credential wallet.
