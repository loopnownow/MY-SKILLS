---
name: "lit-fulltext"
description: "OA full-text retrieval for DOI|PMID tables from lit-search/verify-refs; gate then gap-fill into ref/refer/."
---

# lit-fulltext

Capability body: [MODULE.md](MODULE.md).

- Required script: `{CODES}\tools\lit-fulltext\fetch.py` (OA only; paywalled -> `manual_needed.txt`; report with `source_identity` / sha256).
- Output root: always `ref/refer/`.
- Contact email: Vault only. No Zotero / lit-sync. No PDF→md in this pack.
- OA fail: list in `manual_needed.txt` → owner library portal / OpenURL (Vault login); Sci-Hub only after 城城 explicitly approves that article (no approval: no automatic download, no scripting); never put library credentials in this pack.
- If full text cannot be obtained, keep the abstract and bibliographic record. Do not drop the item.
- Important items without full text (current diagnostic criteria or guideline; or `direct` relevance at systematic review / RCT / key prospective level) must be reported to the owner (title, DOI or PMID, and why important) so the owner can provide the file; then land it in the library. Do not hand the owner the entire `manual_needed.txt` list. Appraisal rule: `03_research/base/lit-search/references/literature.md` § Appraisal during brainstorm / exploration.

Full-text cataloguing addendum: [references/fulltext-catalog.md](references/fulltext-catalog.md).

Exhibit audit (figures and tables for evidence reading; method only):
[`03_research/advanced/exhibit-audit.md`](../../advanced/exhibit-audit.md).
