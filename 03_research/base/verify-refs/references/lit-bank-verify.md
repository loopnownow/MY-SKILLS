# Bibliography verification (lit-bank / full-text index)

## Primary key and fields

- Bibliography primary key: normalized lowercase `doi`; one row per DOI. A full-text entity without a DOI is deduped by sha256 (see `lit-fulltext`); never fabricate a DOI.
- The in-library citation field `citation_nlm` (one NLM string, with `doi: 10.…` appended at the end); the `doi` column holds the normalized value separately. When drafting or replying in Vancouver style, use that field as the base text and do not keep a second string.
- A `base` row must carry `verified_at` (the date of the most recent metadata check).
- Verification-related tokens in `notes`: `metadata=crossref-title-match` / `pubmed-metadata-verified` / `crossref-doi-resolved` / `crossref-conflict`. When there is a full journal title but no authoritative abbreviation, mark `journal-fullname`; do not abbreviate on your own.
- When `kind=guideline` or `standard`, `edition` is mandatory; keep the current version only.

## Procedure

1. An external citation must resolve its DOI before intake; a failed resolution (nonexistent, truncated, out of the target field, preprint DOI, and so on) is not written into the live index, and the list stays off-library in leftover.
2. Check title, authors, year and journal against authoritative bibliographic sources before writing `citation_nlm`; do not fabricate volume, issue or pages. With no abstract, still write `result_conclusion` per the procedure; do not copy an empty value or fabricate one.
3. An external row whose DOI matches a `layer=personal` row is skipped and not registered twice.
4. When periodically consolidating the project `ref\citation\` ledger, update `verified_at` and `source_project` in the central `lit-bank\index.csv`. The central SSOT remains lit-bank, not the project ledger.
5. Full-text side: only a DOI qualifies an item for the formal name in `references\index.csv`; a batch whose PDF yields no DOI and that has no PMID is moved out on the owner's decision and is not catalogued on your own initiative.

## Cautions

- Fabricating a DOI, volume, issue, pages, a conclusion or a journal abbreviation is forbidden.
- A link-similar or text-similar candidate is not verified truth: skill consumption trusts only rows that a human marked as verified.
- Do not copy titles or document numbers from the leftover candidate table or the pending-verification short table into the skill.
