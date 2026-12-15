# Project records

The smallest working example is [project.json](../examples/demo_short_film/project.json) with [shots.csv](../examples/demo_short_film/shots.csv). Use UTF-8, exact keys and one revision folder. Use JSON objects with unique keys. The checker handles these compact files. The larger department records below are human handoffs.

## Project

| Field | Contract |
| --- | --- |
| mode, question | `development`, `test` or `production` and a nonempty creative question |
| opening | Positive integer version and nonempty facts object. Each stable ID maps to a nonempty string. Declare tracked keys before replay. |
| changes | Ordered array with unique id, scene, revision, integer base, set, review and reason. Each set entry is a two-element array of old and new string values. Only PASS advances one version. FAIL retains the rejection. |
| shot_states | Map each shot ID to its intended state version. A take referencing a different moment fails even when its own observations match that version. |
| takes | Array of unique id, shot, state version, frames, observed fact subset, scores, critical boolean and omitted_reason when applicable |
| edit | Integer fps, clips in edit order, cue names mapped to zero-based timeline frames, before pairs and review status |

Development checks the question and continuity history only. Test and production also use these columns in order.

```csv
shot_id,scene_id,duration_s,camera_type,blocking_summary,set_id,char_ids,hero_tier,complexity_level,regen_risk_estimate,notes
```

Use A/B/C for hero tier, low/medium/high for complexity and risk. Separate character IDs with a vertical bar. Quote cells containing commas. Use a single common frame rate and straight cuts for this compact interchange. Conform variable-speed or mixed-rate sources before exporting it. Each clip uses `take`, inclusive `in` and exclusive `out` source frames. Each `before` pair requires its first cue to occur strictly earlier. Every cue must fall inside the assembled cut.

Use the [QC rules](../skills/qc-grader/SKILL.md). A declared fact mismatch vetoes a take. Unselected rejects may stay in the project. A numerical pass cannot detect a missing observation or judge a performance. Reviewers must inspect the underlying material. Test permits PENDING or PASS. FAIL blocks the cut.

For production add `"cleared": true` and `"proxy_pass": true` to every selected take after verification. Add `source` and `manifest` objects, each with a relative `path` inside the revision and its lower-case `sha256`. Add a named `approver`, `"review": "PASS"` and `"relinked": true` to the edit after the actual review and restore. The checker reads both files to verify their hashes. It cannot certify their contents or authenticate a declaration.

## Records

Each project may keep the following standalone exchanges alongside the compact folder. Use the [naming rules](artifact_naming.md). The CLI does not import these additional files automatically.

| Output | Fields or sections in order |
| --- | --- |
| SCENES | scene_id, summary, goal, conflict, outcome, location, time_of_day, characters_present |
| BREAKDOWN | scene_id, characters_present, new_characters_introduced, locations_used, new_locations_introduced, props_used, new_props_introduced, state_changes, continuity_risks, lock_requirements |
| WORLD_STATE and STATE_DIFF | Same shape as opening and one changes entry respectively. Preserve superseded versions. |
| SHOTLIST | Same header as shots.csv |
| GENPACK | STYLE, SET, CHARACTERS, ACTION, NEGATIVES / NO-DRIFT, SETTINGS. Keep draft status, lock IDs, shot state and workflow revision in settings. |
| QC_BATCH | shot_id, take_id, attempt_number, state, scores_json, omitted_reason, critical, verdict, notes |
| RUN_LOG | run_id, parent_run_id, timestamp, skill_name, scene_id, shot_id, model_used, tier, estimated_cost, actual_cost, duration_s, outcome, attempt_number, artifact_output, notes |

Use a unique event ID, UTC timestamp, explicit units and a reference to input versions and owner in notes. Leave unavailable optional values empty. Record actual charges on settlement. Keep approval evidence and private manifests in the project.

## Request and exit codes

See [budget.json](../examples/demo_short_film/budget.json). Supply a tier, attempts_used, optional positive limit and a nonempty map of resources. Each has positive cap and nonnegative spent, reserved and next in integer units. List every governed scope. See [budget policy](budget_policy.md).

Commands return 0 for completed structural checks, 1 for invalid records, 2 for a budget warning or command usage error, and 3 for a budget stop. Read the decision and the review separately. The checker writes only when initializing a new folder.
