# 03_research\base\verify-refs\scripts

**Runnable code moved out of this repo (2026-11-01, t1521u P3-B).** No second copy lives here.

| Original location | Current location | Attribution |
|---|---|---|
| `scripts/*.py` (`_common.py` + 8 CLIs) | `{CODES}\tools\verify-refs\` | MIT; upstream notice and copyright: `{CODES}\tools\verify-refs\LICENSE_NOTE.txt` |

Network gate: network-reaching scripts refuse to run by default (`network disabled`, exit 1); add `--allow-network` per call, or set
`SKILLS_ALLOW_NETWORK=1` for the whole shell. Offline scripts (`format_bibtex.py`, `search_google_scholar.py`) need no flag.

Run instructions: `03_research/base/verify-refs/MODULE.md` (Phase 1–4 commands) and
`03_research/base/verify-refs/references/script_reference.md` (per-script arguments).
