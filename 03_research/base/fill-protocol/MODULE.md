---
name: "fill-protocol"
domain: "03_research"
description: "Fill institutional Word form templates (.doc/.docx) for IRB protocols, ethics applications and grant proposals, preserving original styles, table layouts, fonts and page geometry. Draft protocol content then fill the template."
trigger: ["IRB", "伦理", "知情同意", "表单填充", "fill protocol", "fill template", "fill IRB form", "ethics template", "grant template", "申请包", "基金申请"]
inputs: ["protocol_template"]
outputs: ["filled_protocol"]
tools: ["Read", "Write", "Edit", "Bash", "Grep", "Glob"]
quality_control: "placeholders only; no patient data; never invent ethics numbers"
owner: "03_research/base/fill-protocol/MODULE.md"
---

# Fill-Protocol Skill

Contract only for fill-protocol (ethics form intake): scope, bans, phase names, and pointers. The house working method and the revision authority live in `03_research/advanced/`; this file does not restate a procedure. Pack data (`rules/`, `data/`, `references/`) stays beside it as data.

## Draft first, then fill

One chain: draft the protocol body (generic study-protocol text; not experimental design blueprints -- those stay in design-study), then lay that content into the institutional Word template with the principles below.



> **On-disk status:**
> In-repo body under `03_research/base/fill-protocol/`. Runnable tools: `{code_fill_protocol}`.
> This MODULE keeps **principles + paths only**. The following assets are **not present**
> in `03_research/base/fill-protocol/` — do not pretend they exist; do not invent paths:
> - `setup.sh`
> - `scripts/doc_to_docx.py`, `scripts/inspect_template.py`, `scripts/fill_form.py`
> - `examples/`
> - `03_research/base/verify-refs/references/best_practices.md`
> Advanced/Jinshan: `03_research/advanced/fill-protocol/`. Registry path: `03_research/base/fill-protocol/`.

You are helping a researcher populate an institutional Word form (IRB protocol,
ethics application, grant proposal, etc.) without breaking the original document
formatting. This skill is the template-fill step after drafting: where
this pack drafts content then lays it into the
institutional template.

## 立论依据

- 课题申请和伦理申请的立论依据，正文按 `05_manuscript` 的写作技能撰写（`05_manuscript/base/write-paper/`）。
- fill-protocol 只做填表：把已经写好的立论依据文字放进原模板的对应栏目。
- 填表不改原模板的版式、样式、表格结构和页面设置。
- 本条不把立论依据的起草留在 fill-protocol 内，也不授权直接改 live 技能。

## Core Principles (Do Not Violate)

1. **Open the existing template — never create from scratch.** Use
   `Document(template_path)`, not `Document()`.
2. **Convert .doc → .docx via LibreOffice headless** before any editing.
   `pandoc -f doc` is not supported; `textutil` corrupts table structure.
3. **Match cells by left-label text**, not row/column coordinates. Templates
   evolve and coordinate matching breaks silently.
4. **Apply `cantSplit` to every filled row** so a row never breaks across pages.
5. **For CJK languages, set the `eastAsia` font attribute**, not just
   `run.font.name`. Hangul/Kanji/Hanzi will render in fallback fonts otherwise.
6. **Validate** every fill operation: report unmatched labels, count empty cells,
   and surface mismatches before saving.

## Paths

| Role | Path |
|---|---|
| Capability body (this file) | `03_research/base/fill-protocol/MODULE.md` |
| Thin skill pointer | `03_research/base/fill-protocol/SKILL.md` |
| Advanced / Jinshan / PHI packs | `03_research/advanced/fill-protocol/` |
| Registry fine id | `fill-protocol` (live under `03_research/base/fill-protocol/`) |

**Companion body:** `05_manuscript/qc/check-reporting/`,
`calc-sample-size`. Do not vendor missing scripts into this pack; if automation is
needed later, add runnable files under `{CODES}\tools\fill-protocol\` and update this MODULE in the same PR.

## Anti-Patterns (summary)

| Anti-pattern | Consequence |
|---|---|
| `Document()` then rebuild table | Loss of header logo, margins, footer, page numbering |
| `pandoc -f doc` / `textutil -convert docx` | Unsupported or corrupted tables |
| `cell.text = "value"` single assign | Erases run-level styles / eastAsia font |
| Coordinate-based `table.cell(r, c)` | Silent breakage when template rows reorder |

## Application packets and intake (gate)

When the job is an ethics application packet, a grant application, or archiving received forms,
open [references/application-packets.md](references/application-packets.md). Gates it enforces:
one packet per funder (templates from different funders have different fields and are never
merged); packet file numbering follows review order (project form `0-`, initial review form
`1-`, staff summary, ICF, protocol); received files are archived unmodified in a dated folder
under the project's `ref/refer/` tree, same-name different versions kept side by side; CV and
GCP certificates live in per-person subfolders; an approval is citable for a new application
only at or after the current date cut-off (earlier ones move out, unreadable dates stay `待判`);
count the four attachment classes (approval, protocol, ICF, other) and mark every gap `待补`.

## Anti-Hallucination

- Never fabricate references, clinical definitions, or numerical results.
- Never invent paths to `setup.sh` / `scripts/*.py` / `examples/` until they exist on disk.
- If a reporting guideline or form field is uncertain, flag `[VERIFY]` rather than guessing.

Library ethics intake (approvals, sections, rebuild order): [references/ethics-library.md](references/ethics-library.md).
