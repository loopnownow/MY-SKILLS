---
name: "lit-fulltext"
domain: "03_research"
trigger: ["lit-fulltext", "全文", "fulltext", "PDF download", "open access PDF"]
outputs: ["fulltext_files", "retrieval_report", "manual_needed"]
owner: "03_research/base/lit-fulltext/MODULE.md"
---

Batch open-access full-text retrieval for a DOI/PMID worklist from `lit-search` / `verify-refs`.
Source: Aperivue `medsci-skills/skills/fulltext-retrieval`.
Seat: `03_research`. Path: `03_research/base/lit-fulltext/`.

> **Source**: [https://github.com/Aperivue/medsci-skills/tree/main/skills/fulltext-retrieval](https://github.com/Aperivue/medsci-skills/tree/main/skills/fulltext-retrieval)

# lit-fulltext

Contract only for lit-fulltext (full-text retrieval): scope, bans, phase names, and pointers. The house working method and the revision authority live in `03_research/advanced/`; this file does not restate a procedure. Pack data (`rules/`, `data/`, `references/`) stays beside it as data.

## Project-start chain

Fixed order (do not skip when this id is on the chain):

1. `design-study` (light: keywords; materials prefer `ref/refer/`, else ask owner)
2. `lit-search`
3. `verify-refs`
4. `lit-fulltext` (gate first, then fetch gaps)
5. Return to `design-study` when full text forces a design change

## Step 0 — gate (every run)

Before any download, inspect `ref/refer/` (pointers) **and** the library (`{lib_root}\references\index.csv`) for non-duplicate fulltext entities (`.pdf` | `.html`).
Deduplicate by DOI, PMID, and file hash (sha256).

**Skip download and only ledger/account** when **all** hold:

- distinct fulltext file count >= 5
- set covers highly relevant papers from the last 5 years
- set includes the latest diagnostic criteria
- set includes the latest international guideline

Otherwise fill **gaps only** (do not blindly download a ~30-item abstract/NLM cite list).

## Inputs

- Prefer the DOI|PMID table produced by `lit-search` / `verify-refs` (TSV/CSV/Markdown with a `DOI` column; `PMID` / `Title` / `FirstAuthor` when available).
- Do not invent a second worklist.

## Outputs (always under `ref/refer/`)

- Full-text **entities land in the library**, not the project: `{doc_library_references}\<L1>\<L2>\<doi-slug>.pdf` (or `.html`), one physical file per paper; register the row in `{doc_library_references}\index.csv` (`doi,pmid,l1,l2,rel_path,sha256,source_project,fetched_at,notes`). L1/L2 per `{RULES}\library\library-taxonomy.md`.
- `ref/refer/` keeps **pointers only**: `DOI_<doi>.md` per paper (`fulltext:` = library path), plus `fulltext-pointers.csv`; optional `ref/refer/retrieval_report.json` (per-DOI `source_identity` + `file_sha256`) and `ref/refer/manual_needed.txt` (paywalled / not-OA items).
- Never keep a second copy of the PDF inside the project; the library file is the SSOT.
- **Filename key:** DOI with `/` → `_` in the on-disk name. Items without a DOI use
  `NOID_<sha8>_<slug>.pdf` (sha8 = first 8 hex chars of sha256) under the `other/theses`
  fallback layer, and are registered in the index like any other entity.
- **sha256 is the only "same file" test:** one sha256 = one entity row, regardless of the
  filename. Preprint / accepted / publisher-final versions of one paper are **one paper**:
  keep the final version, note the older ones in `notes`.

## Library accounting gate

Every landing run ends with three equal numbers: entity files on disk, rows in
`{doc_library_references}\index.csv`, and the count in `{lib_root}/INDEX.md`. If they differ,
stop and reconcile before continuing — do not add rows to make the numbers agree. Never
create a 0-byte placeholder PDF for a failed fetch; record `unavailable` with the sources
tried. Full landing recipe and naming rules: [references/library-landing.md](references/library-landing.md).

## Scripts

| Script | Role |
|---|---|
| `{CODES}\tools\lit-fulltext\fetch.py` | **Required.** OA resolvers only (Unpaywall / PMC / EuropePMC / OpenAlex / Crossref / arXiv; optional DOAJ / medRxiv / bioRxiv). Paywalled -> `manual_needed.txt`. |

The script and its `LICENSE_NOTE.txt` live in `{CODES}\tools\lit-fulltext\`. **Network gate:** the script refuses to run by default
(`network disabled`, exit 1) — add `--allow-network` per call or set `SKILLS_ALLOW_NETWORK=1`.

Contact email for Unpaywall ToS: read from **Vault** (owner contact / corresponding). Never hard-code an address in this pack.

This fine id does **not** convert PDF to Markdown; use a separate skill when needed.

```bash
python {CODES}\tools\lit-fulltext\fetch.py worklist.tsv --output "{doc_library_references}\<L1>\<L2>" --email "$(vault-contact-email)" --allow-network
```
Then write `DOI_<doi>.md` pointers into `ref/refer/` and append rows to `{lib_root}\references\index.csv`.

## Hard rules

- OA only. Never bypass a paywall or publisher access control.
- Do not attach Zotero "Find Available PDF" or lit-sync flows in this pack.
- Do not blind-download the full ~30 abstract/NLM cite list; gate first, then gap-fill.
- No PDF→md in this pack.
- **Sci-Hub** may be used for one article only after 城城 explicitly approves that article. Without that approval, do not download from Sci-Hub automatically, and do not script, link, or automate it. No other shadow / pirate full-text sites.
- Library account credentials stay in **Vault only**. Never write username/password into this pack, `fetch.py`, env examples, or chat-bound skill text.

## Paywalled after OA fail (owner handoff)

When `fetch.py` cannot land OA:

1. Keep the item in `ref/refer/manual_needed.txt` (DOI|PMID|Title).
2. Stop automated download for that item.
3. Owner fetches manually via the institutional library portal or its OpenURL resolver:
   - Portal home: `https://fdjslib.yuntsg.com/official/neindex.html`
   - SSO login (browser): `https://user.tsgyun.com/user/login?insid=1235` — use Vault login; slider captcha is human-only.
4. Optional ILL / document delivery through the same library channels if OpenURL fails.
5. Bots may open the portal for the owner and remind Vault, but must not use Sci-Hub unless 城城 explicitly approved that article, must not automate Sci-Hub, and must not embed library secrets in skills.
6. Keep the abstract and bibliographic record for every item that remains without full text. Do not drop it from the worklist, `lit-bank`, or `ref/refer/` pointers.
7. **Important** missing full texts (current diagnostic criteria or guideline; or screening tier `direct` at systematic review / meta-analysis, RCT, or a key prospective study) must be reported to the owner with title, DOI or PMID, and why they are important, so the owner can provide the file. After the owner provides it, land it in `{lib_root}` through the existing intake gate. Do not silently skip these items, and do not hand the owner the entire `manual_needed.txt` list. Appraisal rule: `03_research/base/lit-search/references/literature.md` § Appraisal during brainstorm / exploration.

## Handoffs

- Need citations / NLM + abstracts only -> `verify-refs`
- Need search expansion -> `lit-search`
- Design change after reading full text -> `design-study`
- Paywalled after OA fail -> owner library portal / OpenURL (Vault) / ILL; Sci-Hub only after 城城 explicitly approves that article

Full-text cataloguing addendum: [references/fulltext-catalog.md](references/fulltext-catalog.md).
