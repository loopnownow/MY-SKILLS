# Library intake destination and count reconciliation

Policy for landing OA full text after retrieval: one file per paper, the file name is the key, sha256 decides the same file, and the three counts must agree. A failed retrieval is not a failure; landing in the wrong place is.

## Entity destination

- Path: `{lib_root}\_references\<L1>\<L2>\<DOI>.pdf`; a `/` in the DOI becomes `_` on disk (for example `10.1016/j.eurrad.2020.1089` → `10.1016_j.eurrad.2020.1089.pdf`).
- Flat within one family and level; do not split further by journal or year: the level is decided by L1/L2 alone.
- Item without a DOI: `NOID_<sha8>_<slug>.pdf`, sha8 = the first 8 characters of sha256; L1/L2 go to the fallback layer `other/theses`.
- A subproject holds only the pointer `ref\refer\DOI_<doi>.md`; no second PDF copy.

## sha256 is the only criterion

Every item is hashed with sha256 on intake and written into the index. Whether two items are the same file is judged by sha256 alone, never by file name, size, or download time: a file name can change, and unchanged content is the same item.

## Index, nine columns

`doi,pmid,l1,l2,rel_path,sha256,source_project,fetched_at,notes`. The nine fields are the registration contract; an entry with a missing field does not enter the library (see the MODULE intake precheck).

## Three counts stay in sync

Entity file count = index row count = the count in `{lib_root}/_library/INDEX.md`. Stop when the three differ, and reconcile before continuing; a written 行数 must carry a date, because it changes next round.

## Multiple versions of one paper keep the final version only

A preprint, an accepted manuscript and the publisher final version are different versions of one paper; keep the final version only and record the rest in notes as 「同文旧版不存」. Multiple versions do not count as multiple items and cannot become multiple index rows.

## Procedure

1. Take the DOI|PMID list and check the index sha256 first; a hit is skipped (the same file already exists).
2. Go through OA sources: PMC, publisher OA, institutional or subject repositories; record `unavailable` when retrieval fails, and write down the sources tried.
3. Land it under the matching `<L1>\<L2>`, with the DOI converted to underscores; a DOI-less item is named by NOID and enters the fallback layer.
4. Compute sha256 and write the nine index columns.
5. Reconcile the three counts; stop on any mismatch.
6. Before intake check that all three are complete: DOI (or NOID), L1/L2, source_project.

## Cautions

- A second copy is forbidden: one sha256 appears once in the library, and the project side keeps a pointer only.
- Multiple versions of one paper do not count as multiple items; keep the final version only.
- For an item whose file name was changed, fix the DOI before intake; the fix must keep three places in sync: the entity file name, the index `rel_path`, and the pointer file name (rule in the verify-refs pointer-sync entry).
- Do not create a 0-byte placeholder PDF for a failed retrieval; record it as unavailable and keep the list in manual_needed.
- A written 「行数」 must carry a date, and a cross-round citation must state the date.
- This file does not extract PDF body text; it registers entities only.
