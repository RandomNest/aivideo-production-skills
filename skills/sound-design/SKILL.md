---
name: sound-design
description: "Use for dialogue editing, room tone, practical and subjective effects, music spotting and final sound checks."
metadata:
  version: "2.0.0"
  layer: editorial
---

# Sound design

Use for dialogue editing, room tone, practical and subjective effects, music spotting and final sound checks.

## Required Inputs

Script revision, edit frame rate and cut ID, selected recordings, permissions and intended listening context.

## Required Artifacts

`CUES_<TARGET>_v###.csv` with cue_id,cut_id,track,source_id,in_frame,out_frame,intent,clearance,review and separate dialogue, effects, room and music stems.

## Process

1. Build clean speech and room tone first. Keep breaths on identifiable tracks. Match perspective across edits and flag words masked by overlap.
2. Place practical effects against contact frames. Map off-screen distance and subjective changes. Mark clues that must remain inaudible until a picture cue.
3. Spot music only after a dry pass. Compare with silence. Check consonants, phase, effects and the story clue on headphones, mono and a small speaker.
4. Measure against the chosen delivery spec. Save clean stems and cue offsets. Recheck sync and subtitle timing after retimes.

## Gate Behavior

PASS when dialogue and intentional clues survive the required playback contexts. FAIL missing clearance, unintended spoilers, clipping or sync loss.

## Escalation Policy

Try moving a cue or restoring room tone first. Ask for a pickup only when the source performance cannot carry the line.

## Related Skills

voice-lock, picture-edit, sequence-review, finishing

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
