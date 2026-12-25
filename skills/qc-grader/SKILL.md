---
name: qc-grader
description: "Use to inspect one proxy or final take against the intended moment, identity, performance and technical constraints before selecting it."
metadata:
  version: "2.0.0"
  layer: production
---

# Qc grader

Use to inspect one proxy or final take against the intended moment, identity, performance and technical constraints before selecting it.

## Required Inputs

Take ID and source, shot ID and tier, approved references, expected state at this moment, the set’s countable checklist and, for a recurring set, its guide view, generation package and playback context.

## Required Artifacts

`QC_BATCH_<TARGET>_v###.csv` with shot_id,take_id,attempt_number,state,scores_json,omitted_reason,critical,verdict,notes. Cite frames and the specific defect.

## Process

1. Watch at speed with sound, then inspect the entry, turn, exit and suspected problem frames. Compare identity, expression, geometry, contact, lighting, motion, dialogue timing and reference details. For a set, go through the countable checklist line by line. Write the number you see, not “matches”. Mark items out of frame as not visible. One wrong count or shape is a broken lock.
2. Score each applicable category face, wardrobe, set, props, light, motion and audio. Use 2 for compliant, 1 for minor issues and 0 for severe defects. Explain each omission. Never omit a failed or uninspected required category.
3. FAIL first for any zero, critical narrative or performance defect, broken lock or contradictory observed fact. Otherwise divide points by twice the number of applicable categories. Below 90% for A, 80% for B or 70% for C return FIX. Compare without rounding.
4. Record the exact repair and recheck a new take or derivative. A passing shot still needs review in the assembled cut.
5. Use a reviewer who did not make the image. If you work alone, record that independent review is missing. When the owner rejects something that passed, tighten the checklist and grade the whole batch again.

## Gate Behavior

PASS only a complete inspection meeting the numeric target without a veto. Hold incomplete evidence. FIX goes to repair and fresh QC. FAIL requires diagnosis before another attempt.

## Escalation Policy

Return correctable timing to editorial. Send repeated failures to regen-analyzer. Hold every resubmission for a fresh budget check.

## Related Skills

sequence-review, regen-analyzer, budget-gates, finishing

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
