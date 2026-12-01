---
name: "track-changes"
domain: "06_review"
trigger: ["Word 修订", "Track Changes", "w:ins", "w:del", "修订痕迹", "docx 校验"]
inputs: ["docx", "pre_edit_original"]
outputs: ["validated_docx", "revision_audit"]
tools: ["Python", "defusedxml", "lxml"]
quality_control: "every text change wrapped in w:ins / w:del; author = executing seat name; no silent overwrite"
owner: "06_review/base/track-changes/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Word Track Changes: unpack, edit, verify, pack

Mechanical tooling for the rule in MY-RULES `My rule.md` §3 交付落点,
`{RULES}\projects\manuscript-docx.md` (稿件硬闸), and
`06_review/advanced/word-edit.md`: **every `.docx` edit lands under Track Changes with the executing seat's
author name; word/sentence grain; never a silent overwrite.** This pack proves that rule was followed. Author `A` is the owner only.
Contract only: the invariant plus the unpack / validate / pack commands; every text decision belongs to `05_manuscript/advanced/`, `06_review/advanced/`, or `07_response/advanced/`.

Not a Word editor. Text decisions belong to `05_manuscript` (`Aitor-format.md`, advanced De-AI), to
`06_review/advanced/review.md` for findings, and to `07_response/base/revise/` for letters. This
pack only inspects and repacks the file.

**Scripts moved out (2026-11-01, t1521u P3).** They used to sit in `scripts/office/` as a
deliberate exception to the "code goes to MY-CODES" rule: Word-format mechanics, no patient data,
and they travel with the redlining contract. They now live in `{code_stats}\tools\office\`, and the
Anthropic attribution moved with them (`{code_stats}\tools\office\LICENSE.txt`). This pack keeps the
contract plus a pointer (`scripts/README.md`) — no second copy in this repo.

## Tools

```text
{code_stats}\tools\office\
  unpack.py     # .docx -> directory of XML (optionally merge runs / simplify redlines)
  validate.py   # structural checks + "was every change tracked by --author?"
  pack.py       # directory -> .docx (condense XML, validate, write)
  helpers/merge_runs.py        # collapse adjacent identical runs
  helpers/simplify_redlines.py # merge adjacent w:ins / w:del by same author
  validators/{base,docx,redlining}.py
```

## The check that matters

`validate.py --original <pre-edit.docx>` compares the text of the two files **after** removing the
requested author's revisions. If anything still differs, the edit was not tracked:

```bash
python {code_stats}\tools\office\validate.py edited.docx --original comments-org.docx --author <executing-seat-name>
```

Exit `0` = every new change versus the original is under Track Changes by that seat; pre-existing revisions or comments by `A`, `Adm`, or other seat names already in the file are allowed. Exit `1` = something was overwritten silently
and the caller must go back and redo it as a revision. This is a hard gate, not advice.

Without `--original` only structural checks run (well-formed XML, namespace prefixes, unique IDs,
relationship targets, whitespace preservation, `w:del`/`w:ins` nesting, comment markers).

## Workflow

1. **Keep the original.** The pre-edit file is `*-org.docx` and stays in the project
   (`ref/review/`); `{RULES}\projects\project-ref-layout.md`.
2. **Unpack** when an edit needs XML-level surgery:
   ```bash
   python {code_stats}\tools\office\unpack.py comments-org.docx unpacked/
   ```
3. Edit the XML. Every changed run goes inside `<w:ins w:author="A" …>`; every removed run inside
   `<w:del w:author="A" …>`. To reject someone else's insertion, nest `<w:del>` inside their
   `<w:ins>` rather than deleting their tag.
4. **Pack** back:
   ```bash
   python {code_stats}\tools\office\pack.py unpacked/ revised.docx --original comments-org.docx
   ```
   `pack.py` re-validates before writing and refuses on failure.
5. **Re-validate** the delivered file against the original (step above). Record the outcome in the
   project's `ref/manuscript-revision.md`.

## Revision-round deliverable set

A revision round is not one file.

| File | Role |
|---|---|
| `Manuscript_<slug>_R<n>.<m>[_tracked].docx` | latest versioned copy at the project root (same token rule for V / P); `_tracked` = changes retained, the marked copy for the editor |
| `Manuscript_<slug>_clean.docx` | accepted view of that same version: no revisions, no comments, no version number; the article file |
| `Response to Reviewers` | point-by-point letter; body owned by `07_response/base/revise/` |
| `_BLINDED` marked copy | only when the round is blind |

1. Marked and clean come from the same round and the same source file. Continuing to edit the
   clean copy and presenting it as marked is a false record, not a shortcut.
2. Project names: `Manuscript_<slug>_V<n>.docx`, `Response_<slug>_V<n>.docx`,
   `Supplementary_<slug>_V1.docx`. The project root keeps exactly two manuscript files:
   `Manuscript_<slug>_clean.docx` (latest, all revisions accepted, no marks, no version number)
   and the latest versioned `Manuscript_<slug>_{V|R|P}<x>[.<y>][_tracked].docx` (`_tracked` =
   marks kept). Older versioned copies, older tracked copies and root PDFs go to `ref/tmp/`
   (kept, not deleted, not `{DEL}`); other retired originals follow the `{DEL}` rule with the
   relative path kept.
3. Renames run from an explicit plan (project, source name, target name, root or tmp). Dry-run by
   default, write only on an explicit apply flag; a missing source or an occupied target is
   reported, never overwritten.
4. Move ledger: one row per file with from, to, bytes, sha256.

## Rules

1. Author field is always **`A`**; source tags are a separate axis (`06_review/advanced/review.md`
   §0). `--author` defaults to `A` for this reason.
2. Word or sentence grain. Never rewrap a whole paragraph in one `w:ins`.
3. If the owner already edited that span, ask before touching it again — do not revert their text
   (`My rule.md` §W2 "城城已改先问").
4. Do not restyle. Fonts, spacing, margins and table geometry change only when the owner names them
   this turn.
5. No new files to hold an intermediate — unpack into a `{DEL}` scratch directory and remove it.
6. After revisions that address comments are finished, mark each addressed comment with Word's Resolve / 解决 mark. Do not delete the comment on the tracked file. Unaddressed or pending (`待裁断`) comments stay unresolved. This is a comment state, not Accept/Reject of `w:ins` / `w:del`. Workflow → `06_review/advanced/word-edit.md`.

## Handoffs

- What to change and how to phrase it → `06_review/advanced/word-edit.md`,
  `06_review/advanced/review.md`
- Response letters → `07_response/base/revise/`
- Formatting contract → `05_manuscript/advanced/Aitor-format.md`

## Reading archived manuscripts for harvest (t1953u)

When a `harvest` round targets `archived\<family>\<slug>\`:

| Source | Weight | What to count | What never leaves the machine |
|---|---|---|---|
| `Manuscript_*.docx` (with revisions) | **primary** | `w:ins` / `w:del` counts, author names on revisions, granularity (word / clause / whole paragraph), comment density | manuscript text, figures, patient-level numbers |
| `Response_*.docx` | secondary | how edits are pointed at (section / line / table), wording of "we revised X" | reviewer text, identifying metadata |

Procedure: unzip `word/document.xml` → count `w:ins`/`w:del`/`w:commentRangeStart` → derive ratios
(revisions per 1,000 words, paragraph-level vs word-level share) → record the **pattern**, never the prose.
Output to `harvest/rounds/<round>/evidence/` as counts plus `sha256`; the fine-id draft keeps the
three buckets only.

Cautions: revision authors may include the reviewer or a co-author — record roles as `A` / `other`,
not real names; archived trees are read-only (no saves back); a document with zero `w:ins` is not proof
of "no changes" (edits may have been accepted already).

More counting cautions:

- Removed text sits in `w:delText`, not `w:t`; parse by element name instead of regexing the XML.
- Formatting-only revisions (`rPrChange`, `pPrChange`) carry no `w:ins` / `w:del`; a count built only
  from body insertions undercounts the real revision volume.
- Comment count is not edit count: a heavily edited round can carry few comments, and a comment-only
  file still changes the manuscript.
- Proof rounds are typesetting; their revision density is not comparable with author-revision rounds
  and must not enter the same baseline.

