# DSH skill junctions

`D:\DS\.dsh\skills` holds per-fine-id **directory junctions** into `{SKILLS}`. It is not a second skill tree. Skill edits still go only through a MY-SKILLS PR; a junction update is a local pointer change only.

The junction set follows `00_orchestrator/registry.yaml`: every LIVE fine id has one junction whose
name is the fine id and whose target is that row's `path`. A newly promoted fine id needs its own
junction; a LIVE row with no junction is reported MISSING, not silently skipped. When a fine id is
absorbed (for example `clinical-translation` into `design-study`, 2026-12-11), its junction is
removed in the same operation, otherwise the catalog keeps a dangling entry.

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
