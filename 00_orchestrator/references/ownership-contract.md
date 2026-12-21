# Ownership contract

Skill-level contract for seat-by-object dispatch, manuscript Track Changes, and citation-verify. Lab roles and seat ownership stay in `{RULES}\core\execution.md` §6; other skill files point here and do not paste this text.

**Boundary:** This file plus domain `qc/` own standing manuscript/review policy. Standing bans live in `05_manuscript/qc/manuscript-local-qc.md`; review-side consistency in `06_review/qc/cross-manuscript-qc.md`. Rules `My rule.md` keeps only the minimal invariants and a pointer. Do not paste Rules text here.

## Roles

Seat ownership and lab roles → `{RULES}\core\execution.md` §6. The roster is `specialist_hint` on each `coarse_ids` row in [`../registry.yaml`](../registry.yaml); the only executor exception is `fill-protocol` → Bai (body stays under 03). Do not maintain a separate bot-name table.

Every role, plus CloudAgent, carries and obeys `{RULES}`; `{RULES}\My rule.md` is authoritative. This contract governs who may revise what within a seat and does not restate Rules text. Skills attach on concrete work only.

Per-paper channel seats all six (max).

## Seat by object, not by action

Owner ruling. A task goes to the seat that owns its **object**; the verb (write / review / reply) never moves it.

| Object | Write | Review | Reply |
|---|---|---|---|
| manuscript | 05 | 06 | 07 |
| grant / protocol (NSFC, 开题, IRB protocol) | 03 (Voice B) | 03 (Voice A) | 03 |
| data / statistics / figures | 02 | 02 `qc/` | — |

Consequences, so this is not re-litigated:

- Writing your own grant stays in 03. 05 prose authority covers the English IMRAD manuscript only; VOCAB L1/L2 and de-AI are borrowed as a text layer, not as a venue for grant drafts.
- Reviewing someone else's NSFC stays in 03. 06 criteria are journal / reporting-guideline based; the NSFC axes (scientific question attributes, the five steps of the project rationale, two innovation columns, three feasibility blocks) are a different checklist and must not be merged into 06.
- Borrow the mechanism, never the body: 06 supplies blind isolation / per-item comments / severity / annotate-don't-edit; 05 supplies the text layer. 03 keeps the grant-specific axes and sentence banks.

## Dispatch

- One task → one executor (this line is authoritative). Short tasks Aitor can finish locally: do not hand to local DSH / Cline.
- Wall-clock estimate and sub-agent policy → `{RULES}\core\execution.md` §4. Write-disk authorization and three-repo merge → `{RULES}\My rule.md` §2 / §6 (§S2). No gate is relaxed here.
- Coding / scripts / `MY-CODES` default to **Loopnow** (02). Local DSH / Cline are not the default coding seat; they take tidying / extraction / form-fill / local IDE work when the owner says 「交给 DS / DeepSeek / Cline」 or approves their use.
- Aitee and Lee generally do not call local DSH / Cline. Any seat using local DSH or Cline needs prior user approval. Bots may call local DSH and Cline.
- External-pack watch: `00_orchestrator/references/handoff-monitor.md` (only for that task window).

## Word Track Changes

All manuscript Track Changes are owned by Aitee (05). Lee must not self-revise as default. Lee marks/comments; Aitee applies Track Changes.

05 applies Word Track Changes on the manuscript. 06 only mechanically unpacks, validates, and packs a `.docx` (`06_review/base/track-changes/`). 07 writes response letters; letters never route to 06.

Decidable issues: Lee annotates for Aitee to TC-fix and does not apply the body revisions as default.

Undecidable / missing-fact issues: state the reason in a Chinese comment, then an English suggestion line that starts with `Suggested …` (or equivalent Suggested wording), and/or suggested literature. Comment language for every Word comment, not only undecidable items, follows `06_review/base/peer-review/references/comment-delivery.md` §0.1. Invent or disclaimer language stays in the comment. Never put it in the manuscript body.

Helper Word comments / Track Changes use the executing seat's display name (`Aitor`, `Bai`, `Loopnow`, `Aitee`, `Victor`, `Lee`; never `Grok`, never yellow, never `A`). Author **A** is the owner only. Local DeepSeek / Cline manuscript edits use `DSH` / `Cline`, never `A`. Source tags such as `[self-review]` stay in the comment body; they are not the author field. Do not rewrite existing `w:author` values in manuscript docx files. Do not harvest bot-named comments as owner corrections.

**Verify, do not assume.** Before a `.docx` is delivered, run the tracked-changes gate:
`python {CODES}\tools\office\validate.py <edited.docx> --original <pre-edit.docx> --author <executing-seat-name>`.
Exit `0` = every new text difference versus the original is wrapped in a revision by that seat; pre-existing revisions or comments by `A`, `Adm`, or other seat names already in the file are allowed. Exit `1` = a silent overwrite
happened and that span must be redone as a revision. Mechanics → `06_review/base/track-changes/`.

## Citation verify

Victor owns citation-verify (Lit05/Lit06) and supplies suggested literature for comments when needed.

The literature gate is **G-LIT** only: required before G-05 is done and again inside 06. A 05 pass does not waive the 06 pass. Do not invent G-LIT labels.

05 and 06 call/require 03 citation-verify — do not self-certify lit.

Checklist: `03_research/advanced/verify-refs.md`.

## `{doc_root}` library lookup

**Owner:** Victor. **Router:** Aitor (does not self-search for general lookup/search/inventory asks).

When the owner asks to search, look up, locate, or inventory materials in the lab document database `{doc_root}` / `{lib_root}` (live tops: flattened library seats including `glossary` / `references` / `ethics` / `journals`, plus `templates`, `test`, `harvest`; mem is `{mem_root}`; ethics under `{doc_ethics}`; tree map in `03_research/advanced/docs-db.md`), Aitor hands the ask to **Victor**.

Victor returns: exact paths, short Chinese summary, and approval numbers / filenames when ethics-related. Treat `{doc_ethics}` as PHI-capable: summarize in chat, do not paste identifiers into public channels or GitHub.

**Does not replace:** Victor (web/literature search); Aitee (manuscript Track Changes); Lee (re-review marks); Loopnow (stats/figures/scripts/coding). Local DSH / Cline take work when the owner says 「交给 DS / DeepSeek / Cline」 or approves their use (tidying / extraction / form-fill / IDE work), never as the script or coding default. Live project folders under `{lab_root}\` outside `{doc_root}` stay with the seat that owns that workstream.

Procedure: `03_research/advanced/docs-db.md`.
