# Evidence Request (request protocol)

## Evidence Request protocol (thin)

**Owner:** `05_manuscript` advanced. Final claim/citation QC lives here (Aitor-format / overclaim rules). **Not** a literature-research route and **not** a B05 upgrade.

**Loop (lab):**

```text
Live pack (this-run pick: session fine ids from the 00 registry menu)
  → Evidence Request card (gap discovery only)
  → 03_research (Victor) searches
  → Candidate evidence
  → A 05 advanced (Aitee): Accept / Weaken / Delete
  → if still insufficient → G-LIT dual plan (00 may call 03 again)
```

Live packs **propose**; they do **not** choose the final citation or keep an over-strong verb. 03 **searches** only. A 05 **judges** whether a candidate supports the claim. 00 owns whether to invoke 03 again (G-LIT).

Related: consume verified I/D rows via `05_manuscript/advanced/process/evidence.md` (Part B); quotas in `Aitor-format.md`; citation mechanics in `citation-and-language.md`. Pre-draft claim planning (this study's results, wording, and location) is `05_manuscript/base/write-paper/references/claim-map.md`; it calls this file for literature gaps and does not replace it.

### When to raise a card

- A live writing/review skill flags a claim with missing, associative-only, wrong-population, or second-hand-only support
- 05/06 literature verify fails on a factual sentence that still needs a source
- User asks to 补文献 / 核对引用 for a specific sentence (not “search the topic”)

Do **not** use this file for 选题 / journal selection / systematic review / Embase+Cochrane default sweeps.

The manuscript SSOT remains the Word `.docx` master manuscript. Do not switch the draft to a Markdown manuscript file as SSOT. An optional inline `[EVIDENCE NEEDED]` marker is allowed only as a short equivalent of an Evidence Request card; it is not required in the body. Prefer the Word comment card above.


### Card fields (required)

Copy into a Word comment (author = executing seat name) and/or handoff note. Prefix the discoverer when a fine id raised it (`[Nature:…]` / `[self-review:…]` / `[peer-review:…]` / `[…]`); dual-tag with `[advanced]` when 05 also judges.

```text
Evidence Request
────────────────
Claim: <exact sentence or claim atom>
Problem: <missing | associative_only | wrong_population | second_hand | contradictory | overclaim
          | guideline_definition | missing_prior_result | related_work_appraisal | scarcity_check>
Required: <what would count as adequate support>
Section: <Intro | Discussion | other>
Source: <fine id or A:advanced>
Status: open
```

Optional: `PMID/DOI candidates` (only if already verified; never invent).

#### Introduction card types

| Problem | Raise when | 03 returns |
|---|---|---|
| `guideline_definition` | Element 2 has no dated guideline, or cites an edition that may be superseded | Latest edition (body, year, date checked); where the definition sits; the recommendation and its level of evidence; one open issue the guideline states; full-text level (L3) |
| `missing_prior_result` | Element 3 or 4 states a limit or a gap with no prior quantitative finding | One source per class (`mri_accuracy`, `radiomics_endpoint`, `habitat_or_nearest`): design, n, effect with CI; at least one weaker or limited result if one exists |
| `related_work_appraisal` | Element 4 has results but no judgement | For each returned study: strength, and the weakness relevant to this study (endpoint definition, validation type, region of interest, comparator, sample), so A 05 can write one or two group-appraisal sentences |
| `scarcity_check` | A sentence says "few", "uncommon", or "limited" about published work | Search log: PubMed plus one other source, query strings, dates, counts screened; the closest studies found |

03 returns rows in the Evidence Pack format (`05_manuscript/advanced/process/evidence.md` (Part B)), not prose. A 05 decides with the three exits below. Draft elements 2-5 only after every card has an exit.


### Roles

| Step | Who | May | Must not |
|---|---|---|---|
| Discover gap | Live pack (this-run) or A 05/06 | Raise card | Pick final ref; rewrite whole paragraph; auto-add another source |
| Search | `03_research` (Victor) only | PubMed / DOI verify; return candidates | Change manuscript wording; invent PMID/DOI |
| Judge | **A 05 advanced (Aitee)** | Accept / Weaken / Delete (below) | Treat fine-id suggestion as silent apply; run a second lit-research route inside 05 |
| Re-invoke 03 | `00_orchestrator` (G-LIT) | Call 03 after dual-plan comment | Skip dual plan; invent citations |

05 stays the writing skill entry / advanced upper layer. It is **not** a permanent three-pack writing sub-dispatcher. Session fine-id pick stays in 00.

### Three exits (A 05)

After 03 returns candidates (or when none exist):

#### A. Accept
Candidate design / population / effect actually support the claim → keep claim strength; cite per `citation-and-language.md` (new `[n]` = max existing + 1, unused).

#### B. Weaken
Evidence is associative or partial → lower the verb/hedge (e.g. *causes* → *has been associated with*); cite only what remains true.

#### C. Delete
Cannot support even a weakened form safely → remove the claim (word/sentence unit); do not pad with a vaguely related paper.

Never keep a strong claim because a “nearby” paper looks topical.

### Hand-off to G-LIT

If verify still fails after one search pass, comment with **both**:

1. Revise/weaken/delete the sentence now
2. Keep the sentence and ask whether 00 should call `03_research` (Victor) again for substitute refs

No invented PMID/DOI. User decides which plan when both remain open.

### Out of scope

- Upgrading base into an advanced writing orchestrator or Evidence QC home
- Hard-wiring external review packs under 05 every run
- New coarse ids or `ocms-*` writing fine ids
- Letting any backup become default

## Intro / Discussion consumption

The Aitor Intro/Discussion quotas, verification levels, and claim coverage live in `05_manuscript/advanced/process/evidence.md` (Part B). This file is the request card + judge protocol only.
