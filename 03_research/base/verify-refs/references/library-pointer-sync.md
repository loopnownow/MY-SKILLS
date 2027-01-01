# Pointer and library-landing sync

The library entity, the index row, and the project-side pointer are three positions of one paper; changing one requires changing all three. The sync rule serves one purpose: a citation must land on the physical object.

## Pointer form

- A pointer `DOI_<doi>.md` sits at the same level as the entity, in the same directory; a `/` in the DOI becomes `_` on disk, for example `DOI_10.1016_s0140-6736(10)60279-6.md`.
- The pointer `.md` shares the entity's name with a different extension; that is by design, so do not unify them into same-name files.
- A DOI-less item `NOID_<sha8>_<slug>.pdf` goes to `other/theses`; after intake the count in `{lib_root}/_library/INDEX.md` is synced.

## DOI correction, three-part sync

Missing any part breaks the chain:

1. rename the entity PDF (new name = the corrected DOI, `/` becomes `_`).
2. change `rel_path` in `references\index.csv`.
3. change the file name of the pointer `DOI_<doi>.md` and the link inside it.

All three must be done in one operation. Changing the entity but not the pointer = broken chain; changing the index but not the entity = false green.

## Assertion discipline

Assert two things before renaming: the old file exists and the new name does not. Stop if either fails, and first establish whether this is a duplicate or a naming conflict; do not guess.

## Text fidelity

When reading or writing index, pointer or ledger, use `newline=''` and write back with the original EOL; do not change CRLF and do not add a BOM. A changed text line is amplified into a whole-file diff, and real changes can no longer be told apart.

## Change ledger

Every DOI or file-name change records one line: from / to / sha256. The ledger is the only traceable record of this round; do not rely on memory.

## Target-journal reference-format criterion

When changing citation format, spot-check 5 items against the target journal's criterion: in-text numbering `[n]` not superscript; all authors listed, no et al; the last two authors joined by and; no doi, PMID or PMCID inside the entry; journal names abbreviated per PubMed. Align the EndNote output style with that journal; do not hand-build a style.

## Procedure

1. Align the three positions by set difference: the DOI list ledger, the manuscript citations, the pointer directory.
2. Verify item by item: for a hit compare rel_path and sha256; for a miss fix the state; record `unchecked` when uncertain.
3. Spot-check 5 items for the target-journal format (author count, punctuation, abbreviation, presence of doi or PMID).
4. A DOI or file-name change goes through the three-part sync: assert first, then rename.
5. Re-run `validate_citations.py` and `retraction_scan.py`; at the end check that the index row count equals the entity count on disk.
6. Record the change in the ledger (from / to / sha256).

## Cautions

- The same DOI in different layers is a different key; do not merge.
- Changing the entity but not the pointer = broken chain; changing the index but not the entity = false green; all three must be done in one operation.
- A pointer `.md` and an entity `.pdf` sharing a name with different endings is by design; do not unify them.
- Do not invent a DOI; when it cannot be retrieved record `unchecked`, never a guessed value.
- `retraction_scan.py` must run every round; a hit is downgraded immediately and the previous round's PASS is not carried over.
- Corpus PDF body text is not extracted; only metadata and the destination are checked.
- Silent skipping without a reason is forbidden. `NOT_APPLICABLE` among the six states (the manuscript has no citations; see `05_manuscript/qc/citation-audit-gate.md`) must be written into the ledger; it does not mean unchecked. If the hash of the input (manuscript citation list or bib) changed, the previous round's `PASS` is void and the run must be repeated.
