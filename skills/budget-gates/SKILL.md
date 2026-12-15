---
name: budget-gates
description: "Use before reserving any render, audition, retry, paid analysis or final, including a FIX resubmission."
metadata:
  version: "2.0.0"
  layer: governance
---

# Budget gates

Use before reserving any render, audition, retry, paid analysis or final, including a FIX resubmission.

## Required Inputs

Chosen workflow, priced request, tier, attempts already submitted, approved caps, settled usage and unresolved reservations for every governed resource.

## Required Artifacts

`BUDGET_STATUS_v###.md` listing scope, resource, units, spent, outstanding, proposed, limit, attempts, decision and owner. Use studio.py budget for a local calculation.

## Process

1. Lock the ledger or assign one operator. Use integer base units. Include project caps and any configured scene and shot limits. Treat missing required pricing as blocked.
2. Count the first submission as attempt one. A defaults to three total attempts and B/C to two per shot and stage. If used reaches the limit, STOP before the next one. Analyze two consecutive unsuccessful attempts before continuing.
3. Calculate spent + reserved + next for each cap. At or above 100% STOP. From 90% up to 100% WARN and hold for reforecast and owner review. Otherwise PASS. The strongest decision wins.
4. Check workflow permission and tier quotas separately. Reserve each authorized job once. Reconcile its reservation against actual cost even on failure. Never resubmit an unknown job.

## Gate Behavior

PASS only inside every limit with documented authority. WARN holds dispatch. STOP blocks it. No wording in another skill can override a stop.

## Escalation Policy

Reprice a simpler plan or record the owner’s new versioned limit. Preserve attempt history across routing and prompt changes. Run the check again.

## Related Skills

cost-optimizer, model-router, regen-analyzer, technical-production

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
