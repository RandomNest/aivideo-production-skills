# Resource policy

Use one ledger per project and one reserving operator, or an external atomic reservation service. The checker reads a snapshot. It cannot protect simultaneous writes.

Specify resource caps before commissioning work. Include project money in integer minor units and any governed GPU seconds, operator minutes or disk bytes. Add scene or shot caps as separate resource names where configured. Do not count the same reservation twice within a cap. A local render can cost time even with zero vendor charges.

For each resource compute **settled usage + outstanding reservations + the proposed request**. Use integer comparisons. A missing required price or limit holds the job.

| Projected usage | Decision | Action |
| --- | --- | --- |
| Under 90% | PASS | Check rights, workflow, tier quotas and authority before reserving |
| At least 90% and under 100% | WARN | Hold, reforecast and document owner review |
| At least 100% | STOP | No submission. Simplify or obtain a versioned limit change |

The strictest decision wins. A warning requires an explicit recorded exception for that request or a revised plan below warning. A stop must be cleared by a new check. An exception never changes measured usage.

## Attempts

Count every actual submission, including the first and every FIX retry, per shot and stage. A defaults to three total attempts. B and C default to two. Set a documented limit for a non-shot task. At the limit stop **before** submitting again. Changing provider or prompt cannot reset the count. Reconcile ambiguous submissions before a retry. Run diagnosis on each failure and after two consecutive non-passes.

Plan with measured rates by task class, expected duration and expected attempts. Reserve only the next actual job. On settlement replace its reservation with actual usage and keep the job ID. Report total spend, GPU time, operator time and bytes separately per minute accepted in the edit. If no time was accepted, report the totals and no rate.

See the [sample request](../examples/demo_short_film/budget.json).
