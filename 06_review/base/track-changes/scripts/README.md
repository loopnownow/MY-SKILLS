# 06_review\base\track-changes\scripts

**Runnable code moved out of this repo (2026-11-01, t1521u P3).** No second copy lives here.

| Original location | Current location | Ownership |
|---|---|---|
| `scripts/office/**` (`pack` / `unpack` / `validate` + `helpers/` + `validators/`) | `{CODES}\tools\office\` | Anthropic, see `{CODES}\tools\office\LICENSE.txt` |

How to run: see `06_review/base/track-changes/MODULE.md` (`## Tools` / `## The check that matters` / `## Workflow`):
`validate.py --original <pre-edit.docx> --author <executing-seat-name>` is the hard gate; a silent overwrite must exit 1.
