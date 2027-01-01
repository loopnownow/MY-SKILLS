# LaTeX templates for revision correspondence

Use this file when the user asks for a LaTeX cover letter, a LaTeX response-to-reviewers
letter, a rebuttal `.tex`, a red-marked revised manuscript, or a complete revision
package in LaTeX.

## Templates

| Template | Use for |
|---|---|
| `templates/cover-letter.tex` | Editor-facing revision cover letter |
| `templates/response-to-reviewers.tex` | Standalone point-by-point reply for one mutually blind reviewer; fill one copy per reviewer |
| `templates/revised-manuscript-redline.tex` | Backed-up manuscript copy with changed text marked in red |

## Filling rules

1. Copy the relevant template content and replace a placeholder only when the user
   supplied the fact.
2. Keep visible placeholders such as `Manuscript ID to be supplied` for an unknown
   manuscript ID, editor name, author list, line numbers, figure panels, dates,
   or an unresolved manuscript change.
3. Escape LaTeX-sensitive characters in user content: `&`, `%`, `$`, `#`, `_`,
   `{`, `}`, `~`, `^`, and backslash.
4. Keep reviewer comments faithful and complete. If a comment is long, keep the quoted
   comment in the reply document and summarize only in tracker tables.
5. Use `\ReviewerComment{...}` and `\AuthorResponse{...}` blocks in the reply
   template for each numbered item.
6. After answering a reviewer comment, put any pasted revised manuscript text in
   `\RevisedExcerpt{...}` so it appears in italics, and only when that text is confirmed.
7. Fill one copy of the reply template per reviewer. Do not combine mutually blind reviewer
   reports in one outward-facing `.tex` file.
8. When editing manuscript text, work on a backup copy of the original manuscript
   and wrap changed text in `\revised{...}` so it appears in red.
9. Do not move unresolved issues into LaTeX comments. They must remain visible in
   the compiled document.
10. Do not fill a reply with a claim that the manuscript was changed unless the author confirmed that change.

## Output options

- If the user asks for files, create filled `.tex` files based on the templates.
- If the user asks only for a template, return the template path and summarize
  which placeholders still need to be filled.
- If the user asks for the cover letter, the reply, and the marked manuscript together,
  use all relevant templates and keep the manuscript metadata the same across them.

## QA before delivery

- No invented manuscript ID, editor name, line numbers, figure panels, data
  values, or author facts.
- Every comment assigned to that reviewer appears in that reviewer's reply, with the full comment text.
- No reply file contains another reviewer's IDs, comments, recommendation, or reply wording.
- A repeated concern is answered fully in each relevant reviewer file rather than cross-referenced across files.
- The cover letter summarizes the revision but does not replace the detailed
  point-by-point reply. That point skeleton stays with `revise`.
- Revised manuscript excerpts pasted in the reply are italic.
- Each mutually blind reviewer receives a separate LaTeX or print-oriented reply file unless explicit journal instructions require a combined submission file.
- Manuscript changes in the backed-up manuscript copy are marked in red.
- LaTeX-sensitive characters from user-provided text are escaped.
- If LaTeX compilation is available, compile once and report any errors.
