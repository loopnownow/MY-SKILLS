# DSH skill junctions

`D:\DS\.dsh\skills` holds **directory junctions** into `{SKILLS}`. It is not a second skill tree. Skill edits still go only through a MY-SKILLS PR; a junction update is a local pointer change only.

## Junction classes

`00_orchestrator/registry.yaml` is the SSOT for ids and paths. The junction set has four classes:

1. **LIVE fine ids** — every `fine_ids` row with `status: LIVE` has one junction named after the id, targeting that row's `path`. A newly promoted fine id needs its own junction; a LIVE row with no junction is reported MISSING, not silently skipped.
2. **Local packs** — every `local_packs` row has one junction named after the id (currently `vocab` → `05_manuscript/base/vocab/`). A local pack is not a fine id and is not counted in `fine_id_count_canonical`.
3. **Layer entry packs** — the six seat roots are linked under their layer names: `medical-research-orchestrator` → `00_orchestrator`, `medical-data-processing` → `02_data-processing`, `medical-research-design-and-evidence` → `03_research`, `medical-scientific-writing` → `05_manuscript`, `medical-manuscript-review` → `06_review`, `medical-manuscript-response` → `07_response`. These are advanced-layer entry points, not fine ids.
4. **Approved extra entries** — the sub-capability `impute` (under `clean-data`) and the non-routable `check-reporting` body (`05_manuscript/qc/check-reporting`, `routable: false`, not a session-pick id).

When a fine id is absorbed (for example `clinical-translation` into `design-study`, 2026-12-11) or a local pack is removed, its junction is removed in the same operation, otherwise the catalog keeps a dangling entry.

## Live root and stale prefix

- Live root: `{SKILLS}` (`{github_root}\MY-SKILLS`).
- The retired layout that used to place MY-SKILLS under the GitHub folder of `{doc_root}` is not a live path. Snapshot `.bak` files may still mention `{RULES}` / `{SKILLS}` / `{doc_root}` under that old layout; do not treat those aliases as current. Live trees are `{github_root}` and `{lib_root}`.

## Special-case path

- `journal-format-compliance` → `05_manuscript\base\journal-format-compliance`. Do not join the old Target's relative path for this id.

## Repoint procedure

1. Touch only children whose link type is Junction.
2. Prefer an explicit override (including the special case above). Otherwise, if the current Target starts with that retired GitHub-folder prefix under `{doc_root}`, take the path after that prefix.
3. New target = live root + relative path. If that directory does not exist, record MISSING and leave the item unchanged.
4. Remove the old junction, then `New-Item -ItemType Junction` to the new target.
5. Report counts: repointed / skipped / missing.

Skip a junction that has neither the retired prefix nor an override; do not change it blindly. Do not vendor a full repoint script into this skill tree.
