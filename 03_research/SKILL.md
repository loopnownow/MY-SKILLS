---
name: medical-research-design-and-evidence
description: >
 Advanced research top layer: study design, literature, evidence, frontier,
 journal/topic selection, grants, ethics, translational/reader-study design.
 Base contracts for 03 fine ids live in 03_research/base/;
 house method in 03_research/advanced/.
 Triggers: 文献/literature, 选刊/journal select, 基金/grants, 伦理/ethics, 研究设计/study design,
 临床转化/clinical translation, reader study/读者研究, 前瞻性验证, lit-search, find-journal, fill-protocol,
 立项, 立项方法, 开题, 自拟标书, 超极化.
 Literature enters here only -- never via another seat.
 Manuscript prose -> 05. Review -> 06. Response -> 07. Stats -> 02.
---

# Research Design & Evidence -- advanced top layer

## Purpose

Turn a clinical/biomedical idea into a defensible protocol and evidence base.
**03 is the advanced top layer** (like 05/06): route, handoff, and post-QC triggers.
Ownership: see `00_orchestrator/references/ownership-contract.md`.
Capability **bodies** for lit/design fine ids live in **`03_research/base/`**.

## Layer model

Base / advanced / qc roles: `00_orchestrator/references/base-vs-advanced-top-loops.md`. Do not restate the layer table here.

## Three pillars

See `route.md` for the full pointer table.

| Pillar | Owns |
|---|---|
| Evidence & literature | citation-verify, intro-evidence-pack, journal-selection SOP, lit-search (`base/`) |
| Design & exploration | radiology-design/frontier, ethics, intake, grants, study blueprints/design; clinical utility / reader study (`base/design-study/` § Clinical utility); ethics forms -> `03_research/base/fill-protocol/` (Bai) |
| Journal selection | Journal selection routes through 03 `find-journal`; Victor seats `03_research/base/find-journal/` (list gates in base/; runtime pools in `{doc_root}`) |

## Literature rule

- Introduction evidence pack: on 05 cards -> `advanced/intro-evidence-pack.md`. Candidates only; 05 decides.
- **Literature research -> 03 only.** Do not route literature through 05 or 06.
- Brainstorming / topic exploration must include `lit-search`. Obtain full text when available; otherwise keep the abstract. Important missing full texts are reported to the owner, then landed in `{lib_root}`. Appraisal: `base/lit-search/references/literature.md` § Appraisal during brainstorm / exploration. Owner questions during brainstorming: `00_orchestrator/workflows/question-to-reference.md` § R1 Brainstorming.
- **Citation verify (required on writing and review).** G-LIT before G-05; G-LIT inside 06. See `advanced/verify-refs.md`. 05 and 06 call/require 03 citation-verify — do not self-certify lit.
- **Post-QC (03-triggered, bodies in `base/`):** when refs changed / G-LIT fail / 00 check (c) says needed -> run live `verify-refs` (integrity stage) and `lit-fulltext` when on the project-start chain.

## Advanced assets (top layer)

| Task | Path |
|---|---|
| Routing / handoff | `route.md`, `handoff.md` |
| Verify refs (advanced protocol) | `advanced/verify-refs.md` |
| Intro evidence pack | `advanced/intro-evidence-pack.md` |
| Journal-selection SOP | `advanced/journal-selection.md` |
| Grants / ethics / intake / multicenter / radiology | under `advanced/` |
| Clinical translation | `base/design-study/` § Clinical utility & translation + `references/clinical-translation/` |
| Ethics forms | Bai seats `03_research/base/fill-protocol/`; Jinshan PHI in `advanced/fill-protocol/` |
| Find-journal pack | engine `03_research/base/find-journal/` |
| Question-to-reference spine | `00_orchestrator/workflows/question-to-reference.md` |

Do not rewrite live literature/systematic-review capability bodies inside these files.
Where a base pack carries a long procedure, the procedure belongs in `03_research/advanced/` and the base pack keeps the scope, bans, phase names, and pointer. A pack data library (`rules/`, `data/`, `references/`) stays where it is and is not the contract.

## Live capability ids (bodies under `NN_slug/base/`)

**This-run pick:** wait for the 00 session-fine-id pick. Registry fine-id menu (SSOT) = pick list.

Live fine ids in `00_orchestrator/registry.yaml` (e.g. `lit-search`, `design-study`, `verify-refs`, `lit-fulltext`).

**Post-QC 03-triggered:**

- `verify-refs` -- literature verify / cite hygiene
- `lit-fulltext` -- OA full-text gate after verify-refs

## Default research spine

`R1 Question -> R2 Evidence & Mechanism -> R3 Design -> R4 Data need -> R5 Research Brief`

Full rules: `00_orchestrator/workflows/question-to-reference.md`. 00 chooses mid-chain entry / rollback / STOP.

## Boundaries

- Manuscript prose -> `05_manuscript`
- Do not write process-negation / disclaimer / CYA / 不能解释为-class language into a protocol, research brief, evidence pack, journal note, or any manuscript-adjacent prose (`05_manuscript/qc/anti-leak-placeholders.md` AL-5). 03 does not draft these sentences and does not plant them for 05 to copy. Scanning and commenting is 05/06/07.
- Review -> `06_review`; Response -> `07_response`
- Statistics / figures -> `02_data-processing`
- Data prep -> `02_data-processing`
- Project journal lists -> `<project>/ref/` only
