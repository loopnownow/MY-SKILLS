# Source basis

Use this file to keep `tighten-response` tied to publication-process sources. The labels separate formal policy, journal instructions, and editorial advice. Do not copy an internal package name into a reply.

## Source hierarchy

1. Target journal instructions and the specific editor decision letter.
2. Nature / Nature Portfolio / Springer Nature peer-review and editorial-process pages.
3. Springer Nature editorial advice on rebuttal letters.
4. Local manuscript facts supplied by the author.

If a current journal page conflicts with this file, follow the current journal page.

## Sources and rules

| Source | URL | Source type | Local rule summary |
|---|---|---|---|
| Nature editorial criteria and processes | https://www.nature.com/nature/for-authors/editorial-criteria-and-processes | Formal journal process | A revised paper that needs technical work is accompanied by a point-by-point reply to the referee comments. A resubmitted manuscript addresses the referee criticisms unless the editor says otherwise. The point-by-point skeleton itself stays with `revise`. |
| Nature transparent peer review information | https://www.nature.com/nature/for-authors/editorial-criteria-and-processes | Formal journal process | For some published original research articles, reviewer comments and the author reply may be available as transparent peer-review files. Write the reply as a document that may be audited, without assuming that every reply is published. |
| Nature Electronics editorial process | https://www.nature.com/natelectron/submission-guidelines/editorial-process | Journal instruction | A revision package commonly includes the revised manuscript, a reply to each reviewer, and a cover letter. `tighten-response` can draft the point-by-point reply and an editor-facing revision cover letter when requested, without taking the point skeleton away from `revise`. |
| Springer Nature rebuttal guidance | https://communities.springernature.com/posts/how-to-write-a-rebuttal-letter | Editorial advice | Keep the reviewer comments, reply immediately after each concern, number or clearly separate the replies, state where a confirmed change appears, and avoid venting, accusations, ignored requests, or a distorted paraphrase. |
| Scientific Reviews peer-review policies | https://www.nature.com/scirev/journal-policies/peer-review | Journal policy | A revision includes point-by-point replies that explain confirmed manuscript changes. An appeal and a revision reply follow different logic, so an appeal-like case is routed separately instead of being treated as an ordinary revision reply. |

## Implementation implications

- A point-by-point reply is the default structure for a revision case, and that structure stays with `revise`.
- Every referee criticism is answered, justified, or flagged as unresolved. A cross-reference is allowed only inside the same reviewer's own reply, never across mutually blind reviewers.
- A cover letter sits beside the revision package. Draft it when the user asks for a cover letter or a complete revision package, and do not repeat the full point-by-point reply inside it.
- Copy or preserve the reviewer wording supplied by the user, unless the user asks for anonymization or summarization.
- Tone, accuracy, and traceability should meet the standard of material that editors, reviewers, or public readers may later see.
- Do not overstate source authority. Springer Nature advice is writing guidance, not binding policy for every journal.
- Do not claim a manuscript change the author has not confirmed.
