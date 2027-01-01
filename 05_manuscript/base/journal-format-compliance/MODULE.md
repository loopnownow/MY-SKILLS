---
name: journal-format-compliance
owner: "05_manuscript/base/journal-format-compliance/MODULE.md"
---

# Journal Format Compliance

Contract only for journal-format-compliance (author instructions): scope, bans, phase names, and pointers. Publisher-guideline quirks live in `03_research/base/find-journal/rules/`. House typography baseline: `references/house-style-defaults.md`. 05 applies the guideline Track Changes. This file does not restate a procedure.

Bring an existing manuscript (usually a .docx) into compliance with a specific journal's author guidelines, deliver a plan before touching the file, and produce a submission-ready .docx with the changes visible as Word tracked changes.

Applying a journal or changing the layout must be named in that turn; follow the Rules 「目标刊格式版（母本不动，按刊另存）」 and save a separate copy, never change the master copy in place. Hard-gate SSOT: `{RULES}\projects\manuscript-docx.md` §1 版式.

This skill assumes the `docx` skill is available for the actual file editing (unzip → edit `word/document.xml` → rezip → validate). Use the lab Word Track Changes workflow (`06_review/base/word-edit.md` + existing docx tooling). This skill covers journal-rule finding, planning, and knowing when to stop and ask.

## Workflow

### 1. Identify the journal and find its guidelines

- If given a URL, `web_fetch` it. Author-guidelines pages are frequently bot-blocked (this is common for Wiley's `onlinelibrary.wiley.com` pages) — if `web_fetch` is refused, fall back to `web_search` with the URL or journal name as the query; snippets from the guidelines page usually surface even when direct fetch fails. Issue several targeted searches (title page elements, abstract structure/word limit, keyword count, reference style, article-type word limits) rather than one broad query — guideline pages are long and a single search rarely surfaces everything.
- If only a journal name is given, search for `"<journal name>" author guidelines` and confirm the publisher/journal identity (ISSN, submission-system code, e.g. Wiley's CAM4 for *Cancer Medicine*) before proceeding — don't assume from the name alone if it's ambiguous.
- **Never infer the journal's identity from an uploaded manuscript's filename, a prior formatted version, or an offhand name mentioned earlier in the conversation — confirm it from the URL/journal number/ISSN itself.** A Springer `link.springer.com/journal/<number>` link does not tell you which journal *family* it belongs to by the number alone, and files are routinely misnamed after the wrong target (e.g. a file called `..._BMC_Cancer_....docx` submitted alongside a link to journal `12672`, which is actually *Discover Oncology*, not *BMC Cancer* — two journals with materially different formatting rules, see `03_research/base/find-journal/rules/journal-format-publisher-notes.md`). Fetch/search the actual guidelines page and check the journal's real name and publisher "brand" (Springer / BMC / Palgrave / Apress / Discover — shown in the page footer) before planning any edits. If the confirmed journal differs from what the file name or earlier conversation implied, say so plainly before proceeding.
- **Local format record first.** Before looking up the official page, check the local journal format record in `{lib_root}\_journals\format-records\`. Use it in ordinary runs. When preparing a submission, or when 城城 names the recheck, open the official author instructions and compare. If the official requirements changed, report the differences to 城城 first and do not overwrite the local record directly. If the official page cannot be opened, keep using the local record and state that this run did not recheck. A journal that was selected has only the journal name, ISSN, official author-instructions URL, check date, and article type in the record, so its layout still comes from the official instructions. A journal that was submitted also has the layout itself and an excerpt or page copy of the instructions. When the journal prescribes no format, the submission version uses 城城's standard format. When the journal states some items and not others, the stated items follow the journal, and the unstated items keep the standard format. Do not invent layout requirements. Details: `05_manuscript/qc/venue-currency.md`, "Local journal format record".
- See `03_research/base/find-journal/rules/journal-format-publisher-notes.md` for known quirks of specific publishers' guideline pages, including the BMC-series vs. Springer "Discover"-series template differences.

### 2. Read the manuscript

- Convert to markdown for easy inspection: `pandoc -t markdown file.docx`.
- Extract: title page block, abstract (and its structure/word count), keywords, section headings, reference style actually used, figure/table order and placement, and check explicitly for the presence/absence of each required statement (Conflict of Interest / Competing Interests, Ethics approval, Data availability, Funding, Author contributions). Missing statements are a very common finding — always check for COI specifically, since it's easy to overlook and manuscripts frequently lack it.

### 3. Build the compliance table and plan — before editing anything

Produce a short table: requirement → what the journal wants → what the manuscript currently has. Then a bullet list of the concrete edits you intend to make.

Where the guidelines are silent on a structural element, the house baseline is the left column of that comparison: page setup, per-paragraph typography, label bolding, running title, keyword count, abstract labels, Methods/Results section order, reference style — all in [references/house-style-defaults.md](references/house-style-defaults.md). Journal values override the baseline when stated; anything the guidelines do not state stays at baseline and is marked as such in the change list instead of being presented as journal-compliant.

**Critical rule:** if anything you find is a *factual/content* inconsistency rather than a pure formatting gap — mismatched corresponding-author names, a funding recipient not on the author list, contradictory dates, author-order disputes, etc. — do NOT resolve it yourself, and do NOT silently pick the version that looks more plausible. List it separately as an open question and ask the user directly. Proceed to editing only for the items that are unambiguous formatting fixes; hold everything touching facts about people, money, or attribution until the user answers. Getting one of these wrong in a real submission is a much worse failure than asking one extra question.

Also respect lab rule: if corresponding author, funding, ethics, or affiliations already exist in the manuscript, do not overwrite them with defaults/templates (`Aitor-format.md` / `06_review/base/word-edit.md`).

Present the plan and, if there are open questions, stop and wait for the user's answers before editing the file.

### 4. Apply changes as tracked changes

Once confirmed:
- Use the `track-changes` fine id (`06_review/base/track-changes/`): unzip, locate the exact paragraph/run in `word/document.xml`, wrap changed text in `<w:ins>`/`<w:del>` (with `<w:delText>` inside deletions), rezip.
- Deleting a whole paragraph requires marking its paragraph mark as deleted too (see `06_review/base/track-changes/MODULE.md`) so it doesn't leave a stray empty line.
- Inserting a new paragraph requires marking the *preceding* paragraph's mark as inserted, since that's the break being introduced.
- Author field is **`A`** for every edit in the pass (`06_review/base/track-changes/`).
- After editing, run `python {CODES}\tools\office\validate.py out.docx --original original.docx --author <executing-seat-name>`; it must exit `0`, which confirms every changed run is wrapped in a revision tag by that seat.
- Render to PDF/JPEG and visually check the tracked-changes markup looks right before delivering — especially for paragraph insertions/deletions, which are the easiest place to get the XML subtly wrong. Also render an "all changes accepted" preview and check it too — the tracked-changes view can look fine while the accepted result still has a defect (see the nested-revision caution below, which specifically breaks silently in the tracked view and only shows up once accepted).

**Converting a structured abstract to unstructured (or vice versa).** A common cross-publisher edit (e.g. BMC's headed Background/Methods/Results/Conclusions abstract vs. Springer "Discover"-series' single unstructured paragraph) is a paragraph-merge, not a text swap: pick one surviving paragraph, replace its content with the new combined text, then for every other paragraph being folded in, delete all of its runs *and* mark its paragraph mark as deleted (this merges the now-empty paragraph into the next one on accept, so it collapses away rather than leaving a stray blank line). Do this for each paragraph in sequence so they all fold forward into the final surviving one.

**Editing content from an earlier, still-unaccepted tracked-changes round.** If a prior pass in the same session already wrapped some text in `<w:ins>` and this pass needs to remove or replace that same text, do **not** nest a new `<w:del>` inside the existing `<w:ins>` — `w:ins`/`w:del` run-track-change containers don't validly nest inside each other, and even where a tool accepts the XML, downstream processing (e.g. LibreOffice's accept-all-changes conversion) does not reliably resolve it, silently leaving the "deleted" text present in the final accepted document. Since that earlier insertion hasn't been accepted by anyone yet, the correct fix is simpler: remove the whole `<w:ins>` element outright to retract it. The original `<w:del>` from the earlier round (wrapping the true original text) is untouched and still shows the correct diff against the real original.

**Reformatting a numbered reference list's date placement.** A frequent gap regardless of target journal: manuscripts that write `Journal Abbrev. Vol(Issue):Pages (Year).` when the actual house style (BMC and Springer "Discover" series both use this) is `Journal Abbrev. Year;Vol(Issue):Pages.`. To convert reliably even when the journal abbreviation itself contains parentheses (e.g. `Cancers (Basel).`), don't parse left-to-right — match the trailing `(YYYY).` first, take everything before it as the prefix, then find the *last* `". "` in that prefix (volume/page segments don't contain periods) to split the journal name from the volume/pages segment. Reassemble as `<journal name>. <year>;<volume/pages>.`.

### 5. Deliver

Present the final .docx via `present_files`. Summarize what was changed and, separately, what was left untouched because it already complied — don't just list the diffs.

**Submission-wording gate for upload files.** Every upload file (clean manuscript docx or PDF, cover letter, Additional file or supplementary material, figures, and text pasted into the submission system) must contain submission-ready wording only. Remove internal working text such as `待确认`, `待 CC`, `未核实`, `占位`, `TODO`, `TBD`, placeholder, internal note, or pre-submission removal reminders. Keep such notes only in the non-uploaded tracked manuscript's Word comments or internal records (`ref\review\` reports, `ref\README.md`, `manuscript-revision.md`). Before delivery, sweep every upload file and pasted text for this internal wording and resolve any hit. Run the upload-file four checks in `00_orchestrator/workflows/pre-submit-qc.md` with `{CODES}\tools\checks\check_submission_hygiene.py`. Hard-gate SSOT: `{RULES}\projects\manuscript-docx.md`.

**Effect-size wording gate.** When regression models are reported, check that each effect measure matches the model and design. Logistic regression reports odds ratios (OR) and uses higher/lower odds wording; it must not say risk, relative risk, risk ratio, RR, risk of, increased risk, or risk percentages. Cox regression reports hazard ratios (HR) and must not use risk or RR wording. Risk ratios (RR) are allowed only for cohort studies or trials that truly estimate risk with a defined denominator or risk set; cross-sectional and denominator-free analyses must not use risk wording or present OR as RR. Apply the same wording across the Abstract, Results, Discussion, Conclusion, table notes, figure legends, and figure text, and do not relabel OR as RR. Hard gate: `{RULES}\projects\manuscript-docx.md` §M6. Report-only scan: `{CODES}\tools\checks\check_effect_size_wording.py`.

## House style defaults (baseline)

[references/house-style-defaults.md](references/house-style-defaults.md) holds the group's baseline: A4 page with 2.54 cm margins; every paragraph `Normal` + justified + 1.5 line spacing (`line=360`) + 12 pt Times New Roman; Title bold-italic, Authors/Affiliation italic, statement labels bold with italic placeholders; running title ≤50 characters without abbreviation or colon; keywords 5–8 lowercase; alphabetical abbreviations used at least twice; three single-sentence highlights without numbers; six abstract labels with the abstract Methods sentence mirroring the Methods subsection names; Methods in a fixed 14-section order carrying no citations; Results subsections matching Methods titles and order; Vancouver references numbered by first appearance with a DOI on every entry. It also lists the conflict options (journal value / keep baseline and mark / author decision) and the acceptance evidence for a tracked pass (`w:ins` / `w:del` counts, paragraph and table counts, per-paragraph accepted spot-check). The baseline was distilled from five manuscripts and is not mapped journal by journal — a target journal's own guidelines always win.

## Things not to touch without being asked

- Scientific content, results, or interpretation — this skill is about compliance formatting, not scientific editing.
- Abstract/text length purely to hit a word limit, if trimming would require cutting substantive content — flag the overage and ask, rather than cutting text on your own judgment.
- Reference list content (only formatting/style, not which references are cited).
