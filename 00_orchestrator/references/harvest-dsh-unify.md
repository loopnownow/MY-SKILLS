# Harvest digest — DSH dotdir unify (DSH dotdir merge)

- harvest: t2901u round `{DEL}\harvest-park\rounds\20261208a-del-floor\HARVEST-destination-class-dsh-unify.md`; 「进skills」 by the owner t2903u
- track: destination class (rules / codes disk-alias policy)
- evidence_type: successful case + failed rework (the trap is fixed)
- ownership: R / Cap
- disposition: promoted into skills, proposal (t2903u PR)
- sources (now under harvested): `{DEL}\harvested\_by-function\ds-unify-20261204\README.md`, `{DEL}\harvested\_by-function\ds-unify-20261204\unify-dsh-dotdirs.bat`

Thin how-to digest. No library content from old `.dsh` trees.

## Corpus elements

- `DSH_HOME` may sit at `D:\DS\.dsh`, but mneme / office-kit often follow `HOME` → `%USERPROFILE%\.dsh`, splitting memory / office away from profiles across drives.
- The unify move when drives are split: **copy** the C-side `memory` / `office` to the D-side `DSH_HOME`, verify the sizes; rename the C side to `*.old-unified`; then create a **junction** at the original path pointing back to the D side.
- Identify a junction with PowerShell `(Get-Item -Force -LiteralPath '...').LinkType`; do **not** use `fsutil reparsepoint query` (on this machine it often returns errorlevel 0 even for a non-reparse point).
- Keep batch files **all ASCII**; Chinese explanations go in the README only.

## Procedure

1. **Fully exit DSH** before touching anything (quit from the tray; confirm nothing is listening on the relevant ports).
2. Run the unify script (dry-run / sandbox verification first).
3. Verify: the copy is complete, `LinkType=Junction`, reads and writes pass through the junction, and a repeat run is idempotent and skips.
4. Rollback order (must not be reversed):
   1. Remove the junction first: `Remove-Item -Force -LiteralPath 'C:\Users\loopn\.dsh\memory'` (**`-Recurse` forbidden**, or it may delete D-side content).
   2. Rename `memory.old-unified` back to `memory` (the same for office).
   3. Keep the D-side copy as a backup; rollback does not delete it.

## Cautions

- `chcp 65001` plus a non-ASCII batch file splits lines wrongly (`xecutionPolicy`-class errors).
- Do not insert `rem` next to the PowerShell one-liners in the `:Verify` block (cmd joins the next line into the command).
- Do not delete a junction with `rmdir` / a Git-Bash wildcard.
- A stale old `memory.db` in `{DEL}` may be larger than the live database; when early memories are missing, use it for comparison and do not purge it in a hurry.
- Extract the how-to only; the old `.dsh` tree is classed H2 and goes to `harvested`, with no library content extracted.
