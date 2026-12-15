---
name: model-router
description: "Use to select a capable tool for analysis, research, media inspection or rendering and to document any provider change."
metadata:
  version: "2.0.0"
  layer: governance
---

# Model router

Use to select a capable tool for analysis, research, media inspection or rendering and to document any provider change.

## Required Inputs

Task, required modalities and controls, scope, data permissions, complexity, shot importance if applicable, candidate profiles and current cost evidence.

## Required Artifacts

`ROUTING_DECISION_<TASK>_v###.md` with eligibility, selected profile revision, exclusions, justification, estimated cost and fallback.

## Process

1. Start from the task. Use throughput for extraction, judgment for creative tradeoffs and specialist review for disputed claims. Add vision, audio or research access where evidence requires it.
2. Filter render candidates by permitted processing, supported controls, reference capacity, duration, rate, dimensions, available hardware and proven continuity.
3. Compare qualified profiles on cost per accepted second, including failures and repair time. Mark unknowns. Propose a capped test for an unmeasured workflow.
4. Hero A permits consideration of premium generation only after documented lower-cost failure, diagnosis, forecast and owner approval. Recheck budget after each routing change.

## Gate Behavior

PASS when a qualified route can be justified and priced. FAIL unsupported controls, unsuitable permissions or an unjustified upgrade. Selection alone cannot authorize dispatch.

## Escalation Policy

Resolve a missing capability with a different workflow, staging or composite. Return uncertain costs for a bounded test. Avoid routing the router or logger recursively.

## Related Skills

technical-production, cost-optimizer, budget-gates, run-logger

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
