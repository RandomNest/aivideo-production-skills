---
name: finishing
description: "Use for compositing, final conform, grade, mix, delivery and an archive recovery check after proxy approval."
metadata:
  version: "2.0.0"
  layer: delivery
---

# Finishing

Use for compositing, final conform, grade, mix, delivery and an archive recovery check after proxy approval.

## Required Inputs

Approved cut, take manifests and source hashes, color pipeline, stems, captions, clearance record and delivery specification.

## Required Artifacts

`DELIVERY_<TARGET>_v###.md` listing conform sources, composites, color transforms, masters, checksums, exceptions, approvals and recovery results.

## Process

1. Relink originals by ID and hash. Confirm frame rate, handles, crop and retime. Retain matte, plate and composite versions. Inspect moving edges and temporal stability.
2. Apply each planned transform once. Check skin, blacks, highlights, duplicated frames and sync at speed and frame by frame across a cut.
3. Compare encoded outputs to delivery requirements including channel order, loudness, caption placement and duration. Test the actual export on a second playback path.
4. Reopen from a separate restore location. Verify hashes, reconnect media, reconstruct a passage across an edit and record differences before signoff.

## Gate Behavior

PASS only after documented creative approval and a successful restore. FAIL unresolved mismatches, missing source rights, unintended visual changes or a missing stem.

## Escalation Policy

Return a composite defect to the source layer, a cue fault to sound and a changed performance to editorial. Reopen dependent approvals after replacement.

## Related Skills

technical-production, qc-grader, sequence-review

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
