# Run a film project

Pick the smallest decision that could change the film. Record who can approve it, what is already fixed, what is open and the one observation that would send the work back. Keep project files in a private folder outside the framework.

## Development

1. From this repository run `python3 studio.py init ../film-v001` using an unused path. Fill in the question and opening facts in `project.json`. An empty starter is intentionally incomplete. For example use `{"key.holder":"Inez","door":"locked"}` as the facts. Run `python3 studio.py check ../film-v001`.
2. Have the writers-room compare approaches against that question. Use story-architect for beats and scene IDs. Let a single screenplay author write pages, then run script-breakdown. For a scene test supply a one-row scene list, a premise and entry facts instead of a full feature.
3. Establish a provisional cast brief and opening state with world-state-tracker. Use character-psychology on the brief. Run narrative-red-team for causes and audience-simulator for hypotheses. Separate a full-information critique from a fresh read. Give the latter only the story so far.
4. Use research-agent for specific claims, plausibility-auditor against the entry state and cultural-check where relevant. Identify deliberate inventions. Record any required human consultation. Keep the material in development while a consequential decision is pending.

**Exit** with a named revision, an owner and either a nominated experiment or explicit production approval. Development review cannot approve a production reference or trigger a render.

## Scene test

Use `mode` of `test` for a self-contained rehearsal. Copy the [sample](../examples/demo_short_film/README.md) into a private working folder or populate the starter using the [formats](data_spine_templates.md). A paper rehearsal needs no system connection. Use provisional, versioned references scoped to this test.

1. Direction identifies the reveal and a performance choice. Production-design maps the action. Casting-performance compares permitted sources. Set character-lock and set-lock, then voice-lock for speaking roles. Revisit psychology against selected references. Run dialogue-consistency-check before accepting spoken material.
2. For each scene in story order, validate against its **entry** facts, prepare a candidate change, then run continuity-supervisor. Only an accepted change advances the state. A rejected change leaves the base available for a correction. Mark the version at each shot or split the action at the change.
3. Build a scratch audio pass. Cinematography and shot-planner specify the axis and the cut points. Merge every plan into one [scene document](scene_document.md) and have a fresh reader check it. Prompt-packager drafts a package before storyboard-generator uses it. Time the boards to the read and adjust the draft. Record a reason for skipping boards. Issue a new package revision for motion.
4. For **every actual job**, including early auditions, boards, retries and finals, follow the preflight below. Start with the smallest permitted proxy that can answer the question. Inspect each take with qc-grader. Save rejected attempts and reasons.
5. Picture-edit and sound-design assemble selected ranges and cues. Use sequence-review at speed, muted and sound only. Check the folder again. A pending review can pass structural checks in test mode. It cannot release a cut.

**Exit** with evidence and a decision to adopt, revise or discard. Carry nothing into the feature implicitly.

## Production

1. Start a new version from the approved scope. Replace provisional inputs with approved references, permissions, releases, a resource plan and delivery specifications. Recheck affected dependencies. Repeat the scene workflow using production approvals.
2. After the proxy sequence plays, price and authorize the finals. Review each final take and the assembled cut again. Reconcile missing frames, color, sound, effects, accessibility deliverables and sync against the delivery brief.
3. Set `mode` to `production` for a release check. Attach selected media and manifest references, proxy and clearance evidence, the cut reviewer and the relink result. Run `python3 studio.py check PATH`. Finishing restores a separate copy, confirms the actual export and gets the named owner’s signoff. Archive the sources, cut, logs, approvals and masters.

## Before any job

Technical-production checks workflow support and permitted inputs. Model-router selects a qualified route. Cost-optimizer prices it. Budget-gates reviews every applicable cap immediately before submission. Run `python3 studio.py budget PATH/TO/budget.json` with current figures. WARN and STOP both hold dispatch. Reprice after every routing change.

One authorized operator reserves the job once and records the service ID. Reconcile the actual result and release the reservation before retrying. A timeout is unresolved until checked. For every work event use run-logger once, including failures. No automatic submission, file watching, or logging daemon is installed.

## When something fails

Use the [revision guide](loop_architecture.md) to choose the smallest repair. For a check failure, keep the original folder and make a new numbered revision. Never change an approved fact just to make a check pass.
