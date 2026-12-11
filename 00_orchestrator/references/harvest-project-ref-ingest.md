# Harvest digest — project-ref ingest (manuscript master intake)

- harvest: t2901u round `{DEL}\harvest-park\rounds\20261208a-del-floor\HARVEST-destination-class-project-ingest.md`; 「进skills」 by the owner t2903u
- track: destination class (project-ref; script proposal `{CODES}\tools`)
- evidence_type: user correction + successful case
- ownership: R / Cap
- disposition: promoted into skills, proposal (t2903u PR)
- sources (script bodies, now under harvested): `{DEL}\harvested\_by-function\ingest_downloads_20261205.py`, `{DEL}\harvested\_by-function\ingest_fill_20261205.py`, `{DEL}\harvested\_by-function\append_ingest_ledger_20261205.py`

Thin digest: policy and gates only. No unpublished manuscript text.

## Bank elements

- Owner ruling 2026-12-05: **intake of a subproject file = into `<subproject>/ref/tmp`**.
- An intake item = the received master original itself: keep the original name, keep the bytes; do not rename, do not change content, do not overwrite an existing item.
- Already-intaken criterion: a `.docx` with the same sha256 exists at **any level** under `ref/tmp` (including round subfolders); the flat level `<as-received filename>` is the official destination.
- Leftovers in the Downloads folder / duplicate items: move to `{DEL}` only (§X1 move, never delete).
- dry-run by default; only `--apply` writes to disk.
- Ledger: append-only intake rows in the subproject CHANGELOG, keeping the row style; if a ledger row with the same hash already exists, do not append.

## Process

1. List the Downloads (or recycle bin) candidates: `(original name, subproject relative path, expected sha256)`.
2. Verify the source item exists and its sha256 matches the expectation; on a mismatch, ABORT that item.
3. Scan `<proj>/ref/tmp/**/*.docx` for the same hash:
   - present → judge it already intaken; plan to MOVE the Downloads leftover to `{DEL}`.
   - absent → plan to MOVE it to the flat level `ref/tmp/<original name>`; if that flat-level name is already taken → ABORT and hand it to a human.
4. Print the summary; without `--apply`, exit.
5. `--apply`: `mkdir` the target parent directory → move → hash the target again and confirm the source has left its original place.
6. When needed, run the append-only ledger separately and append one row per subproject (path, bytes, sha256, source).

## Cautions

- Intake ≠ the renamed project file, and ≠ the `-org` copy under `ref/review`.
- Overwriting is forbidden; if the target becomes occupied unexpectedly, skip it and mark FAIL.
- Unpublished manuscript full text and comment bodies do not enter the harvest draft / skills; this extract keeps the process ruling only.
- The body of a one-off script with hardcoded ITEMS may stay in `{DEL}`; **what is reusable is the ruling and the gate**.
- Only **A** counts as an owner mark; do not newly write Adm; do not extract PHI.
