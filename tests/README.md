# Contract tests

One file per contract domain; shared fixtures live in `support.py`. A guard must
fail on the state it forbids before it passes on the fixed state.

Run:

```
python -B -m unittest discover -s tests -v          # whole suite
python -B -m unittest tests.test_gates_contract -v  # one domain
```

Cross-repo tests (`test_cross_repo_contract.py`) expect **MY-RULES** and **MY-CODES**
beside **MY-SKILLS** (or on lab drive aliases). On a partial checkout only, set
`MY_SKILLS_ALLOW_MISSING_SIBLINGS=1` to skip those tests; default is **fail** (no silent skip).

The same switch governs the other cross-repo guards: call
`tests.support.require_resolved(value, what)` instead of `if value is None: raise
unittest.SkipTest(...)`, so a deleted MY-CODES tool reddens the suite while a partial
checkout can still opt out explicitly.

| File | Covers |
|---|---|
| `test_registry_contract.py` | registry mirrors, fine id paths, alias targets, ledger freshness |
| `test_gates_contract.py` | gate table / mmd parity, Mermaid node integrity, viz seat ban, state templates, verdict vocabulary |
| `test_lab_paths.py` | lab path aliases, fine-id board, raw-lab-path hygiene |
| `test_cross_repo_contract.py` | E3 cross-repo: Rules->Skills cites, {CODES} layout, retired ids not LIVE, version markers |
| `test_paths_resolve.py` | documented paths and owners resolve; bare relative pointers resolve from the citing file (else seat-prefixed); no external renderer |
| `test_retirements.py` | retired ids, seats, packs, absorbed 03 packs and absorption residue stay dead |
| `test_doc_structure.py` | pack layout, headers, registry-state match, one H1 per file |
| `test_frontmatter.py` | YAML / frontmatter parses, cited contract files exist |
| `test_language_style.py` | language lint contract (vocabulary, sections, constructions) |
| `test_seat_packs.py` | seat packs, routing, review interaction, pack dedupe |
| `test_no_old_bucket_paths.py` | old bucket paths (`_db/`, `_share/`, bare `_db`, `modal_` prefix) stay out of skill docs; ledger lines with `PR #` exempt |
| `test_repo_hygiene.py` | BOM, empty stubs, retired folders, mount vocabulary, pack side docs, test index match, cleanup invariants |
| `test_code_boundary.py` | runnable code stays in MY-CODES; only the `tests/` tree may hold code in MY-SKILLS |
| `test_qc_guards.py` | retired lab tree, anchors, flow steps, punctuation wording |
| `test_skill_descriptions.py` | live frontmatter descriptions stay current-state (no history tags, dates, or change tickets) |
| `test_history_policy.py` | live prose stays free of history wording and change ids (fixed manuals/audit/evidence exceptions preserved) |
| `test_claim_map.py` | Claim Map file, hard constraints, write-paper / evidence pointers; not a new fine id |
| `test_study_type.py` | Study-type route file, coarse classes, hard constraints, write-paper / route pointers; not a new fine id or second router |
| `test_figure_table_plan.py` | Figure/table plan file, hard constraints, write-paper / route / Claim Map pointers; not a new fine id or QC gate |
| `test_style_qc_metrics.py` | Style QC locatable metrics and section checks in existing style-qc.md; same QCV verdicts, not a second score or new fine id |
| `test_method_experiment_align.py` | Method-experiment alignment file, two-way check, hard constraints, write-paper / QC pointers; not a new fine id or gate |
| `test_intake_brief.py` | Intake Brief file, thin writing-entry summary, hard constraints, write-paper / route pointers; not a new form, fine id, or gate |
| `test_office_track_changes.py` | track-changes validator rejects a silent overwrite |
| `test_draw_flowchart_scripts.py` | expanded STROBE spec, fail-closed n-audit, CLI writes / exits nonzero |
| `test_vocab_harvest_sections.py` | paragraph-layer section rebuild and phrase counter |
| `test_banned_words.py` | banned leftover tokens (retired seats, pack slugs, mount/PROPOSED, machine-path stems) stay out of the live tree |
| `test_stub_policy.py` | pointer-only stubs must have a live consumer (else deleted) |
| `test_section_refs.py` | every in-repo `§ Name` section citation resolves to a heading in the file it names (MY-RULES / `{doc_root}` anchors and numbered sections exempt) |
| `test_rules_section_refs.py` | every live `{RULES}` section citation resolves to a numbered heading or unique `**§ID**` definition in MY-RULES (cross-repo sibling required; fenced code and skill-local refs exempt) |

Conventions: `unittest` only, `from __future__ import annotations`, constants at the
top of each file, no network or LLM calls, failure lists truncated to 20-40 items.
