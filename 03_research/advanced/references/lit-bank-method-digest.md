# lit-bank-method-digest

**Absorbed:** 2026-10-23 from `lit-bank-method\README.md` — retired; now in park `{DEL}\_keep-do-not-purge\_by-function\harvest-park-retired-20261114\harvest-sources-park\library-methods-20261023\lit-bank-method\README.md`.
**Role:** how to rebuild / verify the lit bank. **No literature rows, no author names.**
**Procedure SSOT (skills):** `03_research/advanced/lit-bank.md`

## Live pointers (after move)

| Role | Path |
|---|---|
| Durable original | a retired harvest-sources park under `{del_root}` |
| Park (retired originals; `{DEL}\_by-project\library-methods-20261023\lit-bank-method\` **absent**) | `{DEL}\_keep-do-not-purge\_by-function\20261129-intake\_lab\originals\_Docs-library-methods-20261023\lit-corpus-method` (retired lit-corpus-method originals; live bank name remains **lit-bank**) |
| Data SSOT (stays live) | `{lib_root}\lit-bank\` (`index.csv`, `themes.md`, layer READMEs) |
| CSV header template | `03_research/advanced/references/lit-bank-index.template.csv` |
| One-shot scripts (not in skills; archive leftover) | `{DEL}\_keep-do-not-purge\_lab\originals\_leftover-20261024\_by-project\lit-corpus\*.py` (working park `{DEL}\_by-project\lit-bank\` **absent**; leftover folder still named lit-corpus) |

## Invariant rules

1. **No PDF/HTML/XML full text** in the bank — only `index.csv`, `themes.md`, short cards.
2. **`index.csv` is the only formal metadata ingress** (SSOT). Layer folders hold notes/cards only — **do not duplicate CSV**.
3. **`doi` primary key** (lowercase, normalized); one DOI → one row.
4. Every row needs `result_conclusion` as `结果：…；结论：…；限制：…` (限制 optional; fullwidth `；`). Ban: paste abstract; infer from title; correlation→causation.
5. Store **NLM** in `citation_nlm` (+ trailing `doi:`); convert to **Vancouver** at cite time — no second stored string.
6. `base` rows require `verified_at` (ISO date of last metadata verify).
7. Layers/windows: group SCI → `advanced` (keep all); external DOI-verified → `base` (research year ≥ now−5; guidelines/standards = current edition + `kind`/`edition`); QC drops research rows older than `now−5` from the active ledger, and retired material goes to `{DEL}` per Rules §5 — no `_archived` folder.

## Rebuild order (one full round)

```text
1  prepare_base / survey_todo / analyze_advanced      # local inventory
2  gen_selection / gen_todo / gen_base_batches        # batch todos
3  fetch_advanced --net | verify_crossref --net | verify_base --net
4  merge_ann / merge_base_ann
5  fix_base_rc / fix_base_tags
6  build_index / build_base
7  check_index / validate_index / make_report
```

Batch artifacts (`ann-NN.tsv`, `batch-NN.txt`, `base-todo.csv`) live under the **archive leftover** `{DEL}\_keep-do-not-purge\_lab\originals\_leftover-20261024\_by-project\lit-corpus\` (working park `{DEL}\_by-project\lit-bank\` **absent**; leftover still named lit-corpus) — never inside `{lib_root}\lit-bank\`.

## Script groups (26 one-shots — path pointers only)

| Group | Examples | Net? |
|---|---|---|
| A candidates | `prepare_base`, `survey_*`, `gen_*`, `analyze_advanced`, `list_*` | no |
| B metadata | `fetch_advanced`, `fetch_base_abstracts`, `verify_crossref`, `verify_base` | **`--net` required** |
| C annotate/fix | `merge_ann`, `merge_base_ann`, `fix_base_rc`, `fix_base_tags`, `gen_needs_check` | no |
| D ingest/QC | `build_index`, `build_base`, `validate_index`, `check_index`, `make_report` | no (report → `{del_root}`) |

Hosts when `--net`: `eutils.ncbi.nlm.nih.gov:443`, `api.crossref.org:443` only. Scripts default `NET_ENABLED = False`. Fail → leave field empty + `notes=待补`; **never invent** DOI/pages/authors. Log each round: host, port, data class, whether written.

## Do not put in skills / `_library` method tree

- The 26 script bodies (middleware → `{del_root}` park)
- Intermediate TSV/JSONL/xlsx batches
- Identity-filter person/org specifics (keep in `lit-bank.md` / advanced data only)
- Any PDF / full text


## Script catalog detail (t2922u keep harvest)

Fuller name list from the retired park method page (bodies stay in keep leftover; skills keep names + order only). Naming note: park leftover still uses `*_personal` / lit-corpus labels in places; live bank / digest prefer `*_advanced` / lit-bank — treat as aliases for the same step.

| Group | Full names (path pointers only) | Net? |
|---|---|---|
| A candidates (local read-only) | `prepare_base`, `survey_base`, `survey_base_verified`, `survey_todo`, `peek_xlsx`, `build_candidates_base`, `gen_selection`, `gen_todo`, `gen_base_batches`, `analyze_personal` / `analyze_advanced`, `list_probable_homonym`, `list_reject_sets` | no |
| B metadata verify | `fetch_personal` / `fetch_advanced`, `fetch_base_abstracts`, `verify_crossref`, `verify_base` | **`--net` required** (hosts: `eutils.ncbi.nlm.nih.gov:443`, `api.crossref.org:443`) |
| C annotate / fix | `merge_ann`, `merge_base_ann`, `fix_base_rc`, `fix_base_tags`, `gen_needs_check` | no |
| D ingest / QC | `build_index`, `build_base`, `validate_index`, `check_index`, `make_report` | no (report → `{DEL}`) |

**NET gate:** scripts default `NET_ENABLED=False`; pass `--net` explicitly. Never invent DOI / pages / authors — leave empty + `notes=待补` on failure. Do not mirror the 26 script bodies, ann shards, JSONL, or refs xlsx into `{lib_root}` or GitHub.

## Related

- Skill procedure: `../lit-bank.md`
- Needs-owner shortlist (data tree): `{lib_root}\lit-bank\needs-owner-check.md`
