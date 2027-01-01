# Contract tests

One file per contract domain; shared fixtures live in `support.py`. A guard must
fail on the state it forbids before it passes on the fixed state.

Run:

```
python -B -m unittest discover -s tests -v          # whole suite
python -B -m unittest tests.test_gates_contract -v  # one domain
```

Cross-repo tests (`test_paths_resolve.py`) expect **MY-RULES** and **MY-CODES**
beside **MY-SKILLS** (or on lab drive aliases). On a partial checkout only, set
`MY_SKILLS_ALLOW_MISSING_SIBLINGS=1` to skip those tests; default is **fail** (no silent skip).

The same switch governs the other cross-repo guards: call
`tests.support.require_resolved(value, what)` instead of `if value is None: raise
unittest.SkipTest(...)`, so a deleted MY-CODES tool reddens the suite while a partial
checkout can still opt out explicitly.

| File | Covers |
|---|---|
| `test_registry_contract.py` | registry mirrors, fine id paths, alias targets, ledger freshness, pack layout, headers, one H1 per file |
| `test_gates_contract.py` | gate table / mmd parity, Mermaid node integrity, viz seat ban, state templates, verdict vocabulary, retired ids, seats, packs and absorption residue |
| `test_paths_resolve.py` | documented paths and owners resolve; bare relative pointers resolve from the citing file (else seat-prefixed); no external renderer; cross-repo cites and layout |
| `test_lab_paths.py` | lab path aliases, fine-id board, license and NOTICE, raw-lab-path hygiene |
| `test_frontmatter.py` | YAML / frontmatter parses, cited contract files exist |
| `test_language_style.py` | language lint contract (vocabulary, sections, constructions) |
| `test_seat_packs.py` | seat packs, routing, review interaction, pack dedupe |
| `test_repo_hygiene.py` | BOM, empty stubs, retired folders, mount vocabulary, pack side docs, test index match, code boundary |
| `test_live_prose.py` | banned leftover tokens, history wording, skill descriptions, old bucket paths, pointer-only stubs, retired lab tree, anchors, flow steps, punctuation wording |
| `test_writing_refs.py` | Claim map, study-type route, figure/table plan, style QC metrics, method-experiment alignment, and intake brief; shared file and fine-id checks |
| `test_script_contracts.py` | track-changes validator, paragraph-layer section rebuild and phrase counter |
| `test_draw_flowchart_scripts.py` | expanded STROBE spec, fail-closed n-audit, straight connectors, CLI writes / exits nonzero |
| `test_section_refs.py` | in-repo section citations and live `{RULES}` section citations resolve to headings |

Conventions: `unittest` only, `from __future__ import annotations`, constants at the
top of each file, no network or LLM calls, failure lists truncated to 20-40 items.
