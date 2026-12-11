# Full-text cataloguing addendum

The only storage place for full-text entities: `references\<L1>\<L2>\<file>`. Bibliography stays in `lit-bank\index.csv`. For L1/L2 and the three-library division of labour, see `{RULES}\library\library-taxonomy.md`. Do not extract PDF full text into the skill. Other landing destinations and pointer conventions: [library-landing.md](library-landing.md).

## Naming and index

- With a DOI, replace `/` with `_`, lowercase the rest, and keep the `.pdf` / `.html` extension. Without a DOI: `NOID_<sha8>_<slug>.pdf` (the slug is ASCII only). A Chinese original file name is not the formal name; write it into `notes`.
- `references\index.csv` columns: `doi, pmid, l1, l2, rel_path, sha256, source_project, fetched_at, notes`. `rel_path` is relative to `references\` and uses backslashes. Dedupe key: DOI (sha256 when there is no DOI).
- `notes` records `original_name=` / `moved_from=` / `doi_source=` / `doi_confirmed=` / `needs_owner=`.
- Subproject `ref\refer\` holds one pointer file per paper and no full-text copy.

## Procedure

1. Intake always **copies, never moves** the downloaded source file (unless the owner names otherwise); write one `index.csv` row and a pointer in the subproject.
2. Extract the DOI evidence first (PDF text layer or metadata), then catalogue. When the DOI cannot be found and there is no PMID, do not take intake into your own hands: move the whole batch to `{DEL}` on the owner's decision and keep a migration ledger.
3. L1/L2 classifies by primary specialty, not by imaging method; a secondary topic goes into `notes` only.
4. Objects that are not literature full text must not enter this library: own figures, old manuscript versions and plagiarism checks, theses or grant applications, other people's unpublished manuscripts, submission attachments, and scans with no text layer belong in the matching subproject folder or the reject seat.
5. Moves go to `{DEL}` with the relative name preserved; never delete silently.

## Cautions

- This library stores no bibliography cards, ethics approval letters, manuscripts, or submission files.
- The L2 enumeration in README may lag; `{RULES}\library\library-taxonomy.md` and a new L2 named by the owner are authoritative. When L2 cannot be judged, land the directory under `<L1>\_unmapped\` and mark the index `needs_owner=l2_unmapped`; do not force it into the index.
- The owner's decision that Chinese-language journals without a DOI and the like are 「整批不入库」 must not be overridden by an automatic rule.
