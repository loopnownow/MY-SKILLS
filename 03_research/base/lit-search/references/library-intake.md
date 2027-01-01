# Search-result intake gate

Search results do not enter the library directly: pass the three-part gate first, then register. The rules listed here control "what may enter `_library`, which layer it enters, and which ledger it enters".

## The three-part intake set

All three items are mandatory for intake; a missing item stays project-side:

1. DOI (genuinely verified; unverifiable does not count).
2. L1/L2 level.
3. `source_project` registration (which project this reference was collected for).

Only when all three are present, write `references\index.csv` and sync the `{lib_root}/_library/INDEX.md` count (verify the total after +N).

## L1/L2 follows the family taxonomy

Levels follow the family taxonomy (gynecologic oncology → `obgyn`) and are not set up by personal preference. Stop before adding a new L2 and let CC name it; a search agent must not build levels of its own, and must not treat `radiology` as a self-made L1.

## Items without a DOI

Use the fallback layer `other/theses` + `NOID_<sha8>_<slug>.pdf` (sha8 = the first 8 characters of sha256) and still register the row in index as usual; a missing DOI is no reason to leave it project-side.

## Project side keeps pointers only

A subproject holds only the `ref\refer\DOI_<doi>.md` pointer; it stores no PDF copy and no search snapshot. The index holds bibliographic fields only; the library entity is the file itself.

`ref\refer\search_log.csv` is the search-strategy ledger (database, query, date, hits and screening reason), not a retrieval snapshot, and it replaces neither the pointer nor the entity file. `ref\refer\contradictions.md` is likewise a project-side ledger and holds no PDF.

## The two ledgers are not mixed

| Ledger | What it stores |
|---|---|
| `lit-bank\index.csv` | bibliography pool: citation, conclusion, themes, including layer/kind/edition |
| `references\index.csv` | entity files: rel_path, sha256, L1/L2, source_project |

One paper may appear in both, but each ledger fills its own fields; writing entity fields into the bibliography pool (or the reverse) breaks counting and dedupe at the same time.

## Routing

Literature search and literature replacement belong to the search seat; the writing seat only routes and does not search itself. Search results go to `lit-fulltext` for full text and to `verify-refs` for citation checks.

## Procedure

1. Dedupe first: compare DOI, PMID and title against the two existing ledgers.
2. Results land in a candidate list first, then each DOI is checked for authenticity; an unverifiable one is not written into the formal results.
3. Fix the layer (advanced / base / other) and L1/L2; stop and get a name before a new L2.
4. After dedupe, one row per item: citation_nlm, result_conclusion (one sentence), themes, plus verified_at.
5. Hand full text to `lit-fulltext`; hand citation checks to `verify-refs`. When full text cannot be obtained, the citation and abstract still stay in the worklist / `lit-bank` bibliography pool; do not delete the row for lack of full text. Important items without full text (current diagnostic criteria or guidelines, or `direct` relevance with evidence level at systematic review / RCT / key prospective study) must be reported to CC and landed through the three-part gate only after he provides them; do not merely note them in `manual_needed.txt` and say nothing.
6. Check the three-part set before intake; send back an item with a missing part rather than registering it with the gap.

## Cautions

- No PDF copies and no search snapshots are stored; the project side keeps pointers only.
- l1/l2 must not invent a first level (for example treating `radiology` as L1).
- Do not invent a DOI or a title; when it cannot be retrieved write 「未找到」, never a guessed value.
- Multiple sources of the same paper keep one row; record the rest in notes.
- Row counts change between rounds; date any specific number you cite.
