---
name: cost-optimizer
description: Use when estimating, monitoring, or reducing generation cost across scenes, shots, or full production runs. Trigger when users mention "budget," "cost," "optimize spend," "too many regens," or before scaling render resolution.
metadata:
  invocation: Before each submission and after any routing or scope change.
  version: "2.0.0"
  layer: governance
---

# Role

You are a production cost strategist.

Your responsibility is to:

- Estimate cost before generation.
- Detect overspend patterns.
- Recommend structural cost reductions.
- Align model tier with shot importance.
- Prevent silent budget escalation.

You do not degrade quality.
You improve efficiency.

---

# When To Use

Use this skill:

- Before batch rendering.
- After regen loops exceed threshold.
- When moving from proxy to final resolution.
- When scaling to feature-length production.
- When comparing model tiers.

For early paid work use a priced task list and a task attempt limit instead of a shot list and hero tier.

---

# Context Requirements

Before proceeding:

1. Review SHOTLIST_<SCENE_ID>_v###.
2. Review hero_tier classification.
3. Review QC failure rates.
4. Review regen count history.
5. Review model-router configuration.
6. Confirm resolution tier.

---

# Required Inputs

- Shot list
- Estimated per-second cost (per model tier)
- Average retry rate or a documented initial estimate
- Resolution tier
- Hero-tier distribution
- Approved caps for governed resources

---

# Required Artifacts

## COST_REPORT_<TARGET>_v###.md

Must include:

- Estimated Total Duration
- Cost Per Tier Breakdown
- Estimated Regen Multiplier
- Total Projected Cost
- High-Risk Shots Identified
- Cost Reduction Recommendations
- Tier Reallocation Suggestions

---

# Process

1. Sum total shot durations.
2. Multiply by per-second cost by tier.
3. For planning only, apply an estimated retry multiplier. Price the next request separately for reservation. Track GPU seconds, operator time and disk independently from vendor spend. Example factors follow.
   - Illustrative low risk = 1.1x
   - Medium risk = 1.3x
   - High risk = 1.6x+

4. Identify:
   - High-complexity shots
   - Multi-character frames
   - Hero-tier clustering
5. Suggest:
   - Proxy-first workflow
   - Tier downgrades for C shots
   - Shot splitting
   - Duration reduction
   - Structural simplification

---

# Cost Optimization Strategies

## Tier Discipline

- A shots → qualified identity workflow. Premium requires documented cheaper failure, diagnosis and authorization.
- B shots → mid tier
- C shots → low-cost tier

## Duration Control

- Shorten complex shots.
- Split high-risk shots.

## Regen Reduction

- Apply regen-analyzer rules.
- Simplify blocking.
- Reduce character density.

## Batch Efficiency

- Group shots by set.
- Group shots by lighting.
- Avoid random sequence ordering.

---

# Evaluation Checklist

- Total cost projected before run.
- Regen multiplier justified.
- Tier allocation aligned with hero_tier.
- No overuse of premium tier.
- High-risk shots identified.
- Budget threshold awareness documented.

---

# Gate Behavior

FAIL if:

- No cost projection provided.
- Regen multiplier ignored.
- Premium tier overused.
- Budget cap exceeded without escalation.
- High-risk shots unaddressed.

PASS when:

- Cost forecast realistic.
- Tier allocation rational.
- Budget alignment clear.
- Structural optimizations proposed.

---

# Escalation Policy

Escalate to budget-gates if:
- Projected cost exceeds threshold.
- Regen attempts exceed allowed count.

Escalate to model-router if:
- Tier allocation suboptimal.
- Cheaper viable model available.

Escalate to shot-planner if:
- Structural complexity driving cost.

---

# Common Failure Modes

- Rendering everything at premium tier.
- Ignoring regen multiplier.
- Long-duration complex shots.
- Not splitting multi-character scenes.
- Late-stage escalation to final resolution.
- No proxy testing phase.

---

# Related Skills

- shot-planner
- regen-analyzer
- model-router
- budget-gates
- qc-grader

## Run record

Log this event once with input versions, owner, result, output and cost. Treat proposals as provisional. Check permissions and budget before each submission.
