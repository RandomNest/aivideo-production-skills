# Names and revisions

Use one private directory per branch of the work. Freeze each accepted revision, such as `film-v001/`. Copy it to `film-v002/` before editing. The compact checker expects stable names inside that directory, including `project.json` and `shots.csv`. Use a distinct snapshot of `budget.json` for each proposed reservation.

For separate department handoffs use uppercase identifiers and a three-digit sequential revision, for example `SCENES_v001.csv`, `CHAR_REN_LOCK_v002.txt`, `STATE_DIFF_S01_v003.json`, `SCENE_S01_v002.md`, `GENPACK_S01_SH03_v002.txt` or `CUT_REVIEW_ACT_1_v003.md`. A schema version and a creative revision are separate. Never overwrite an accepted version.

Use stable scene IDs like `S01` and shot IDs like `S01_SH02`. Zero-pad to at least two digits. Do not renumber existing IDs when inserting a scene. Store story and edit order as data. Name each take uniquely even for a retry. Distinguish proxy, final and derived media by separate IDs.

Keep an append-only run log with unique event IDs. Correct a prior event by linking a new one to it. Record source hashes and relative paths to make a restore possible without the original workstation.
