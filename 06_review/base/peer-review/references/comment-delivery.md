# Comment delivery, localization, and conflicts (lab hard rules)

Framework-level rules for how 06 findings reach a manuscript. The advanced page keeps the English
review voice and comment habits. Sections keep the §0 / §0.1 / §0.2 labels so existing
cross-references still mean the same thing.

Ownership: see `00_orchestrator/references/ownership-contract.md`.

## 0. Comments and conflicts

- Word / manuscript-face comment **author field** is the executing seat's display name (`Aitor`, `Bai`, `Loopnow`, `Aitee`, `Victor`, `Lee`). Author **A** is the owner only. Do not newly write **Adm**. Local DeepSeek uses `D`, never **A**. Older author marks already on a manuscript are read as MY-RULES says. No yellow highlight. Author field ≠ source tag. Source tags stay in the comment body; they are not the author field.
- Source goes only in the comment **body prefix** (lead-in): which layer this judgment came from — not an envelope label.
  - **Format (live items):** `[source:in-pack-skill-id]`. Forbid source-only tags (bare `[Nature:]` / `[Scientific:]`). B uses v4 fine IDs: `[peer-review]`.
  - Examples: `[advanced]` · `[peer-review]` · `[Nature:simulate-reviewers]` · `[self-review]` · `[peer-review]` · `[lit-search]` (advanced / fine-ID tasks)
  - Fine id + advanced both apply → **dual tag**, e.g. `[Nature:simulate-reviewers] [advanced]` / `[self-review] [advanced]`
- **Mandatory:** when this round fine ids an external review source (Nature / peer-review / self-review, or non-advanced B), every finding/gate/checklist item from that fine id **must** carry a **skill-level** tag in the prefix (e.g. `[Nature:simulate-reviewers]`), not source-only. Forbid rewriting everything as `[advanced]` just because the advanced eight-chapter envelope was used. **Forbid defaulting to `[advanced]`** (Rules: `My rule.md` §3 交付落点 + this section).
- With no fine id, empty source prefixes must not appear. Pure lab sentence edits (grammar, Aitor punctuation) take `[advanced]` only. Use `[advanced]` only when the source cannot be determined.
- **When a fine-id suggestion conflicts with lab doctrine:** do not silently adopt the fine id fix. Put everything in the comment: conflict point + **fix plan** (before/after sentence, or “keep sentence + swap reference”). **The user decides.** After the user agrees, Aitee still lands Track Changes; Lee comments only.
- **Decidable issues:** Lee writes a clear comment (locus, defect, word or sentence to change) and hands Aitee a TC-fix. Lee does not edit the body by default.
- Undecidable facts (missing n, ethics, analysis not done): mark `cannot_invent`, ask the user. Chinese comment plus English suggested wording and/or suggested literature (see ownership-contract); comment language for every Word comment, decidable or not, follows §0.1. Victor supplies suggested literature. Lee does not land manuscript edits; after the user chooses, Aitee applies Track Changes to the body.
- **Process-negation / not-done class:** Process-negation, 不能解释为-class hedges, and CYA stacks («未做 / 没有执行 / 不能解释为» or *should not be interpreted as*) **must not enter the body** (manuscript, revision, response letter). Actively scan; Word **comments** only (author = executing seat name), and every comment must include **suggested replacement text**; report to the owner; do not silently delete or rewrite. Bare flags are forbidden. True negative study results (e.g. *no significant difference*, *was not associated with*) are not banned by this rule. QC: `05_manuscript/qc/anti-leak-placeholders.md` AL-5; `07_response/qc/disclaimer-comment-only.md`.
- Edit unit: **word or sentence**; forbid whole-paragraph rewrites.
- This-round new or changed citation sources on the review report: one `[cite-src]` Word comment on that report's major heading (`05_manuscript/base/write-paper/references/heading-source-comment.md`). Do not mix with comments aimed at the manuscript. Lee does not edit the manuscript body.

## 0.1 Opinion-item localization

- Every Major / Minor **body**: `Lines n-m:` (or figure/table/section locus) + what is wrong + Please how to fix.
- **Prefer:** Proof/manuscript line numbers, e.g. `Lines 76-79:` / `Line 216:`.
- **When no reliable line numbers:** `Introduction, paragraph 2, line 3:`; or `Table 1 legend:` / `Figure 5A:` / `Section 2.3, paragraph 1:`.
- **If line numbers are given, do not restate or quote the manuscript sentence.**
- **Source tags** (e.g. `[self-review][advanced]`) go only at the Word **comment** lead-in; author field is the executing seat name. Write the Chinese reason in the same comment after the source tag. Word comment text is Chinese; suggested content inside the comment is English, including suggested rewrites, suggested replacement text, and `Suggested` sentences. Source tags stay as they are. Quoted manuscript text stays in its original language and is not translated. The journal-facing review envelope stays English. `cannot_invent` / G-LIT dual-track also go in comments only (not the envelope body).
- **Forbid** burying line numbers mid-sentence or at the end; forbid unlocalized vague attacks (Opening summary excepted — Opening may omit line numbers).
- **When the locus is uncertain:** do not invent precise line numbers. In the Word **comment**, state why it is uncertain + suggested locator + suggested revision; comment **author field** = the executing seat's display name (never **A**). After the user confirms, change only that item in the review **envelope**. Do not Track-Change the manuscript body here (see ownership-contract).
- If the user pastes a source sentence: align line numbers on Proof/plain first, then write into the matching chapter; do not spawn a new review docx.

## 0.2 Standing — condensed findings → Word comments on the original text

For future **peer-review / pre-review / 06 re-review** on a manuscript `.docx`:

1. Collect review findings (envelope / simulate-reviewers / self-review / peer-review / owner-pasted comments).
2. **Condense** each item: keep locator + defect + actionable ask / suggested fix; strip fluff.
3. Land them as **Word comments** anchored on the **matching span of the manuscript text** — not a separate review-only dump as the sole deliverable.
4. Comment author field is the executing seat name. Source-tag lead-in and localization stay as in §0 / §0.1 (cross-ref only; do not restate those rules here).
5. Lee comments-only; Aitee still owns body Track Changes (`06_review/base/word-edit.md`). Do not silently rewrite the body when only annotating.
