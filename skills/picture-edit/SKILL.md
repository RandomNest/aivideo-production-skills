---
name: picture-edit
description: "Use to assemble an audio read, timed boards, proxy cut or conform from selected take ranges."
metadata:
  version: "2.0.0"
  layer: editorial
---

# Picture edit

Use to assemble an audio read, timed boards, proxy cut or conform from selected take ranges.

## Required Inputs

Director’s reveal order, scratch audio, boards or selected takes, common frame rate and handles.

## Required Artifacts

`EDIT_<TARGET>_v###.json` using the project edit fields, plus a change note identifying source and timeline ranges, transitions, retimes and downstream cues.

## Process

1. Build the audio pass first. Leave a deliberate pause for the listener. Mark the earliest frame a viewer could infer the answer.
2. Cut boards against that read, then replace them with proxies. Store inclusive in and exclusive out frames. Keep source IDs separate from timeline positions.
3. Compare a cut on action with a cut on the reaction. Try trimming or holding before requesting a replacement. Log which version preserves point of view.
4. Track affected dialogue, lip sync, effects, grade and captions on every trim. Rebuild a fresh timeline from the recorded ranges.

## Gate Behavior

PASS an editable timeline with traceable ranges, readable action and deliberate cue order. FAIL an unavailable source, bad range or accidental early reveal.

## Escalation Policy

Send a sound leak to sound design and a missing performance to direction. Escalate new coverage only after trying the edit.

## Related Skills

direction, sound-design, sequence-review, finishing

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
