# Session pick · Empty path · Resolution

## In-repo bodies

Capability bodies live under `NN_slug/base/` (`source: my-skills`), except the non-routable `check-reporting` body at `05_manuscript/qc/check-reporting/`.

Agents propose catalog fine ids from `registry.yaml`. Still ask each run; the user may change picks. Attribution is per skill path.

**A listed id is not loaded until this run selects it.**

Advertised seats are `00`-`07` only.

## Session fine-id pick

`session_picked_fine_ids` = selected this run. Active = actually loaded this run. Catalog listing is not the same as selected.

Every independent run needs a selection. If `session_picked_fine_ids` already covers the fine ids this task needs, reuse the session lock and do not ask. Otherwise enter this section. A single-node advanced-layer task with no in-repo dependency does not ask (example: polish one sentence). **Advanced layers are not capability fine ids.**

1. Classify the task. Propose the **relevant seat(s)** (`a_domain`) then **candidate fine ids**.
2. Show each candidate as one line: **fine ID · seat (a_domain) · registry path · role**. Paths are `NN_slug/base/...` except the non-routable `check-reporting` body at `05_manuscript/qc/check-reporting/`.
3. **Ask the user to multi-select fine ids**. Also offer: select all candidates / advanced layer only. Empty picked path -> tell the user; do not silent-fallback.
4. Load **only** the picked fine ids from their registry paths (`NN_slug/base/...`, or the non-routable `check-reporting` body under `05_manuscript/qc/`). Unpicked stay unloaded.
5. If a picked path is empty -> empty-path protocol. Do not silently substitute another path.
6. Do not change `registry.yaml` just because this run wanted a path that is not in the index.

Silence is not approval. Advanced layers are not session picks.
Say **bodies are in-repo under NN_slug/base/**.

After merge: `git pull` on the MY-SKILLS clone (`{SKILLS}` / `{skills_runtime}` / `{skills_git}` are the same working tree). Do not copy into a second runtime folder, and do not edit live skill bodies outside PR/merge.

Local DeepSeek (DSH) fine-id directories under `D:\DS\.dsh\skills` are directory junctions into this same `{SKILLS}` tree, not a second copy. After a path cutover, repoint those junctions as in [dsh-skills-junction.md](dsh-skills-junction.md). The retired GitHub folder that used to sit under `{doc_root}` is not a live path; `journal-format-compliance` has a special-case target under `05_manuscript\base\`.

## Empty-path protocol

If a listed path is empty (path missing, zero files, id points nowhere):

1. **Notify the user first.** Do not silently skip, substitute, or fall back.
2. Re-search in-repo `NN_slug/base/` first, then ask for a local path.
3. **Confirm with the user** before changing `registry.yaml`.

Never invent a local copy.

## Resolution order

1. Read this skill's `registry.yaml` (the five seat rows + fine `fine ids:`).
2. Resolve each fine id against `source: my-skills` (registry path; `NN_slug/base/` except `05_manuscript/qc/check-reporting/`). Retired ids are not on the menu (listed in `tests/retired_ids.py`). 激发词 at entry text are not runtime ids.
3. If that path is empty or missing -> empty-path protocol.
4. Evaluate capability, boundaries, dependencies, and overlap.
5. Update `registry.yaml` only when the user confirms a catalog change (no generated mirror).
