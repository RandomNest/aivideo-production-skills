---
name: technical-production
description: "Use to qualify a local or hosted render workflow and record reproducible takes before committing a batch."
metadata:
  version: "2.0.0"
  layer: production
---

# Technical production

Use to qualify a local or hosted render workflow and record reproducible takes before committing a batch.

## Required Inputs

Approved test scope, reference permissions, generation package, workflow export, available resource limits and delivery intent.

## Required Artifacts

`WORKFLOW_<ID>_v###.json` and a per-take manifest with job, input and output identities, versions, settings, resources, failures and provenance.

## Process

1. Compare required nodes, weights and supported inputs with an inventory. Record unknown dynamic loaders. Keep editable and API graphs separately. Redact credentials and private paths from shared reports.
2. Pin workflow hash, engine and node revisions, models, adapter weights, source hashes, masks, seed, sampler, steps, dimensions, frame rate, frame count and color handling.
3. Select an approved small proxy. Before any external job, verify clearance, routing, forecast, budget and authorization. Reserve once. Record the returned job ID. On timeout reconcile that ID before any resubmission.
4. Log wall, GPU and operator time, bytes, charge, output hash and verdict for every attempt. Benchmark motion, dialogue and effects separately. Compare cost per selected minute.
5. Before a remote run, confirm free space for the results. After it, compare hashes of the copies with the originals before deleting the remote ones.
6. When a LoRA render breaks, repeat the same prompt and seed at full strength, reduced strength and without the LoRA. This separates a training fault from a prompt or base model fault before you pay to retrain. Log it as a separate task with its own attempt limit and budget check.
7. Compare finished skin and texture with the approved reference at full size. If one model holds expression and another holds realism, test using the first as a pose and expression guide for the second.

## Gate Behavior

PASS a workflow only after a permitted representative sample can be traced and checked. A clean inventory alone is insufficient. FAIL unavailable nodes, incompatible controls, unknown spend or lost source identity.

## Escalation Policy

Hold ambiguous jobs for reconciliation. For repeated failure test one variable, then consider a composite, recut or alternate qualified workflow.

## Related Skills

model-router, budget-gates, prompt-packager, run-logger, finishing

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
