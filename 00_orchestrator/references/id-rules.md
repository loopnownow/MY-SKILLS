# Canonical ID Rule

Hard rule. Do not rename fine ids to match a folder.

1. `id` is the only runtime and session-pick identifier.
2. `path` is a physical location and must not be used as a fine id.
3. `label` is descriptive and must not be used for routing.
4. The coarse id **is** the execution seat and the session-pick bucket; a fine id declares no `coarse` field, its bucket is its `a_domain`.
5. `a_domain` is the execution owner.
6. One path may back several fine ids (`path_shared`). Currently no live fine id does: `batch-cohort` was absorbed into `clean-data` and is a retired name only, not a runtime id.
7. Renaming a physical path does not rename the fine id. Alignment runs the other way: the directory takes the fine id name (`base/<fine_id>/`). Seat QC bodies are non-routable: the `check-reporting` body lives at `05_manuscript/qc/check-reporting/` with `routable: false` and is not a session-pick id. `tests/test_registry_contract.py` enforces directory name = fine id for routable packs.
8. Renaming a fine id requires an explicit registry migration.
9. The live identity is `fine_id` / seat (`a_domain`, which is the coarse id) / `path`, plus A pack when the note names one (`find-journal` → `03_research/base/find-journal/`; `fill-protocol` → `03_research/base/fill-protocol/`). There is no separate coarse field, so a fine id cannot sit in a bucket its owner does not serve.

A path must never be used to infer an id. QC tools use `registry.yaml` `id` as the only canonical identifier. Legacy call-site names (for example `02-tables` → `clean-data`) are not runtime ids. Do not reverse that direction. Retired names live in `tests/retired_ids.py` and in entry trigger words only.

## Promotion and absorption (owner rule, 2026-12-11)

10. **Promotion threshold.** A candidate becomes a live fine id only when **all four** hold: (a) it was actually invoked at least 3 times in the last quarter — a mention, a plan or a one-off does not count; (b) it has its own trigger words that the parent pack would not catch; (c) it has its own output contract, not a section of the parent's; (d) it has its own gate, or a written reason why it needs none. Two of four is not enough: keep it as a section or a reference page of the parent pack.
11. **Absorption threshold.** A live fine id is absorbed back when it produced no output in the last quarter and its decision nodes are a continuation of the parent pack's workflow. Record the date in the parent contract, in the seat's `handoff.md`, and in `CHANGELOG.md`; do not leave a fine id that exists only because it was once promoted.
12. **Promotion and absorption are one operation with five touchpoints** — the registry row (plus `meta.fine_id_count_canonical`; its `code` list must point at `{CODES}\tools\<fine-id>\` when the pack has a code half, and any `{RULES}\paths.yaml` alias moves with it), the DSH junction under `D:\DS\.dsh\skills`, `00_orchestrator/route-contract.yaml`, the seat's `SKILL.md` / `route.md` / `handoff.md`, and the test that pins the layout. A junction that outlives its row (or the reverse) is a defect, not a leftover; see `dsh-skills-junction.md`.
13. **Absorbing does not delete a body.** Move the pages under the parent pack's `references/` (git history preserved), park the absorbed contract in `{DEL}` before `git rm`, and keep the trigger words in the parent's `SKILL.md` description so the door survives.
