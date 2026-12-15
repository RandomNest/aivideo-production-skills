---
name: world-state-tracker
description: "Use to establish the first scene’s entry facts, propose a change or replay approved continuity after a revision."
metadata:
  version: "2.0.0"
  layer: continuity
---

# World state tracker

Use to establish the first scene’s entry facts, propose a change or replay approved continuity after a revision.

## Required Inputs

Project branch, versioned scene and breakdown, approved entry state or an explicit opening inventory. For later changes include validation notes and the prior review.

## Required Artifacts

`WORLD_STATE_v###.json` for the opening and each accepted state, `STATE_DIFF_<SCENE_ID>_v###.json` for each proposal and the supervisor’s disposition. Use project.json for compact rehearsals.

## Process

1. Before psychology, record time, setting, prop location and owner, injuries, appearance, rules and each person’s knowledge and mistaken beliefs. Use stable fact IDs. Mark any unknowns explicitly.
2. For each change identify a unique proposal ID, base version, scene ID, page revision, reason and before/after pair for every changed fact. Record who learned what and what the audience knows separately.
3. Reject duplicates, new undeclared keys, stale bases and wrong before values. Apply the entire change to a copy. Send the prior and candidate states to continuity-supervisor.
4. On FAIL retain the rejection and leave the approved version unchanged. On PASS publish the next numbered snapshot once. Bind shots to their actual moment, including earlier states within the scene.
5. After a rewrite fork at the last unaffected version, replay later changes in story order and flag affected shots, takes and cues for re-review. Never reuse approvals from another branch.

## Gate Behavior

PASS only with a consistent base, reviewed changes and replayable history. FAIL a contradiction, lost ownership, unexplained knowledge or missing review. Keep the current snapshot if nothing changed. Log the check.

## Escalation Policy

Return contradictions to the writer or script supervisor. Ask the story owner before changing an approved rule. A deliberate flashback must reference its story time.

## Related Skills

continuity-supervisor, character-psychology, script-breakdown, shot-planner

Record the input revisions, decision, owner, output and cost once in the run log. Keep previous versions. A creative proposal remains provisional until the designated owner approves it.
