# text-harvest-by-fine-id

**Standing (2026-12-01, t2487u; updates t2378u):** harvest tracks are not fine-id-only. A draft may sit on a live fine id, a destination class (rules / live `{doc_root}` folders / codes), or 待定 (procedure: `00_orchestrator/harvest/SKILL.md` §3). This file remains the thin card for **fine-id** tracks. Reusable how-to with no live fine id and no ready destination class is 待定, not H2. Do not invent a fine id. Glossary may dest to `{doc_root}\glossary`. A draft may also dest to a library folder.

**Standing (2026-10-23, the owner):** when the owner gives free-form text to harvest onto a fine-id track, classify by **fine-ID** and extract only three buckets per track.

**Standing (2026-10-24, the owner):** harvest **task flow** lives in the harvest pack (`00_orchestrator/harvest/SKILL.md`); this file is the thin lane card. Candidate/evidence fields → collection standard §8.


**Workspace (t1840u):** when/where harvest may run, and harvest ≠ closeout → `{RULES}\zones\zone-projects.md` 「工作区关系：阶段 · 分流 · harvest · 冷库」 (same-turn owner auth; pointer only).

**Decide first (t1952u):** classify H1–H4 before extracting; **H2 (data / PHI / third-party source / build output / profiles / single-use one-off patches / logs) is never harvested — it goes straight to `harvested`**. Objects: `{DEL}`, `{lib_root}`, `_DataBase` (scope: harvest skill §1); fine-id tracks use existing fine ids only; destination-class and 待定 tracks follow harvest skill §3; no mirror snapshots. Authority: `{RULES}\zones\zone-docs.md` §1 (H1–H4) + §3 (objects and layout).

**Standing (2026-12-01, t2479u, the owner; updates t2445u):** Word comments and tracked changes whose author is **A** are the owner's own marks and first-class harvest content. Harvest the marks (decisions, wording, traps), never the full manuscript body. Helper/agent marks use the executing seat's display name (`Aitor`, `Bai`, `Loopnow`, `Aitee`, `Victor`, `Lee`) or `DSH` / `Cline`; those are not the owner and are not this lane's primary source. Do not newly write **Adm**. The owner confirmed previously processed **A** marks are the owner. Do not rewrite existing `w:author` values.

**Standing (2026-11-19, t2154u, the owner):** one-off scripts that have been used more than once for similar work are harvest objects (H1). Extract the reusable procedure, interface and traps, and propose them to MY-CODES; do not treat them as H2 merely because they were written as one-offs. A truly single-use patch remains H2.

**Evidence source priority by lane (t1953u, owner 2026-11-11):**

| Lane | Primary | Secondary | Last resort |
|---|---|---|---|
| `calc-sample-size` | **LLM-derived** (formula / assumption set / worked example) | — | own archives |
| `design-study` | **LLM-derived** | `{lib_root}\\references` method sections | our own published methods |
| `draw-flowchart`, `plot-figures` | **our published Figure 1** (`{lib_root}\\references` full text) | — | — |
| `track-changes` | **Owner comments and tracked changes** in our manuscripts / replies (author **A**; live or `archived`) | project `ref\\review` | — |

**LLM-sourced drafts are not evidence of our practice.** Header must carry `evidence_type: AI hypothesis` and
`ownership: Cap`; keep only "what the rule is / when it breaks"; never invent numbers, cutoffs, citations or
DOIs. Promotion needs owner approval plus a real verification run. Figure-derived lanes record **layout
parameters and criteria only** — never copy the image (copyright) — and cite the source DOI in the draft.

Disk SSOT: `{doc_root}\\harvest\\HARVEST-STANDARD.md` §7 + §8.

| Bucket | Store |
|---|---|
| **bank elements** | schemas, field lists, enums, short reusable patterns, hard constraints for that fine-ID |
| **process** | ordered steps, checklists, gates, path pointers (not whole script trees) |
| **cautions** | bans, gotchas, PHI/ethics walls, mix-up traps |

Optional add-on (does not replace the three buckets): `## candidates` — evidence type / ownership (R·S·Reg·Cap·Bank) / strength / disposition / summary. See standard §8.

## Rules

1. For a fine-id track, resolve the fine-ID via `00_orchestrator` / skill tree (`NN_slug/base/<fine-id>/`). Never invent a fine id.
2. One text → possibly many tracks; **split** — do not paste the whole text into every track.
3. Draft under `{DEL}\harvest-park\` (prefer `<fine-id>-harvest.md` with the three bucket `##` headings for fine-id tracks). Do not treat `harvest\rounds` + `by-fine-id` as a live SSOT under `{doc_root}`. Absorb into skills only when the owner says 「进skills」, and into `{doc_root}` only when the owner says 「进库」 or 「放 _Library」 (**extract ≠ promote**). After that absorb is done, move the round folder to `{DEL}\harvested\rounds\` (抽完即搬). Extraction and intake QC alone are not enough. 待定 stays in the live harvest-park until dest and absorb. Promote still updates the ledger and destinations first.
4. Drop sentences that fit no bucket for the claimed track (or park as owner triage notes). Reusable how-to with no live fine id is 待定, not dropped for lack of a fine id.
5. Never harvest ethics/PHI, full grant/manuscript bodies, or `_code` `.py` trees into skills.
6. Success cases default into bank; AI hypotheses never auto-change runtime. Dispatch and regression four questions → `00_orchestrator/harvest/SKILL.md`.

## Related

- Cut methods: `HARVEST-STANDARD.md` §2
- Link verify: `HARVEST-STANDARD.md` §3
- Task flow and intake gates: `00_orchestrator/harvest/SKILL.md`
- Park copyable skeleton (three buckets + candidates): [text-by-fineid-park-template.md](text-by-fineid-park-template.md) (t2922u)
