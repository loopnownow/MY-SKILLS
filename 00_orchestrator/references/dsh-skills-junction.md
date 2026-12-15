# DSH skill junctions

`D:\DS\.dsh\skills` holds **directory junctions** into `{SKILLS}`. It is not a second skill tree. Skill edits still go only through a MY-SKILLS PR; a junction update is a local pointer change only.

## Junction classes

`00_orchestrator/registry.yaml` is the SSOT for ids and paths. The junction set has four classes:

1. **LIVE fine ids** — every `fine_ids` row with `status: LIVE` has one junction named after the id, targeting that row's `path`. A newly promoted fine id needs its own junction; a LIVE row with no junction is reported MISSING, not silently skipped.
2. **Local packs** — every `local_packs` row has one junction named after the id (currently `vocab` → `05_manuscript/base/vocab/`). A local pack is not a fine id and is not counted in `fine_id_count_canonical`.
3. **Layer entry packs** — the six seat roots are linked under their layer names: `medical-research-orchestrator` → `00_orchestrator`, `medical-data-processing` → `02_data-processing`, `medical-research-design-and-evidence` → `03_research`, `medical-scientific-writing` → `05_manuscript`, `medical-manuscript-review` → `06_review`, `medical-manuscript-response` → `07_response`. These are advanced-layer entry points, not fine ids.
4. **Approved extra entries** — the sub-capability `impute` (under `clean-data`) and the non-routable `check-reporting` body (`05_manuscript/qc/check-reporting`, `routable: false`, not a session-pick id).

When a fine id is absorbed or a local pack is removed, its junction is removed in the same operation, otherwise the catalog keeps a dangling entry.

## Live root

- Live root: `{SKILLS}` (`{github_root}\MY-SKILLS`). Live trees are `{github_root}` and `{lib_root}`.

## Special-case path

- `journal-format-compliance` → `05_manuscript\base\journal-format-compliance`. Use this target for the id.

## Repoint procedure

1. Touch only children whose link type is Junction.
2. Use the registry row's `path` for fine ids and local packs, the class mapping above for layer entries and approved extra entries, and the special case above for `journal-format-compliance`.
3. Target = live root + relative path. If that directory does not exist, record MISSING and leave the item unchanged.
4. Remove the junction, then `New-Item -ItemType Junction` to the target.
5. Report counts: repointed / skipped / missing.

Skip a junction that matches none of the classes above and has no override; do not change it blindly. Do not vendor a full repoint script into this skill tree.
