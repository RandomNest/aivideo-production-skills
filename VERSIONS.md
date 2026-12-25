# V2 preview

V2 adds eleven assignments, three working modes and a local rehearsal checker. The [V1 snapshot](https://github.com/RandomNest/aivideo-production-skills/tree/77b3dc44266bb7a52e675ab50ebf3f5d67db1cdb) remains available for existing productions.

## Moving a project from V1

1. Retain a read-only copy of the old project. Start a separate revision with `studio.py init`. Keep scene, shot, take and reference IDs stable.
2. Convert the opening world state to flat named facts. For example, map a prop owner to `key.holder`. Declare all tracked facts in the opening inventory. Convert old updates to explicit before and after values with a base revision and review. Resolve missing history with the owner before marking any change accepted.
3. Copy the current shot list to `shots.csv` and align the header with the [format guide](docs/data_spine_templates.md). Review older raw QC totals against the applicable categories and critical vetoes. Attach observed facts and state versions.
4. Reconcile job history. Convert retry counts to total submissions only where the original attempt is documented. Record outstanding reservations separately from settled cost. Recheck thresholds and tier choices.
5. Rebuild the edit with source frame ranges and cue tests. Validate a copy in test mode before seeking production approval. Production adds source hashes, clearance and recovery checks.

V2 uses a different state and QC format. Do not mix historical and current rows in one log.
