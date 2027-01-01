---
name: verify-refs
owner: 03_research
audience: Victor
required_before:
  - gate_05_done
  - gate_06
self_certify: forbidden
outputs:
  - claim_ref_table
  - strong_claim_spot_check
---

# Verify refs (Victor)

Required before a 05 deliverable is done (**G-LIT**, before G-05) and inside every 06 review (**G-LIT** inside 06). A 05 pass does not waive the 06 pass. These are the same gate id, not new labels. 05 and 06 **call/require 03 citation-verify — do not self-certify lit** (human trigger; runtime id is `verify-refs`). Mid-entry into 05 or 06 does not waive it.

The `verify-refs` body may check metadata. Victor owns this pass. He does not apply manuscript Track Changes. Aitee keeps Accept / Weaken / Delete on the sentence after the table comes back and applies Track Changes. Lee keeps statement consistency, then data consistency. Literature accuracy is joint with Victor.

Ownership: see `00_orchestrator/references/ownership-contract.md`.

## Output

No manuscript prose. Return a claim→ref table and a spot-check note.

| claim_id | locus | claim | ref | doi or pmid | level | match |
|---|---|---|---|---|---|---|

`level` is L1 metadata, L2 abstract or full text for numbers, L3 full text for guideline definitions and appraisals. `match` is yes, weaken, or fail.

## Support records and writing models

Keep two uses apart. A paper read as a model of how to write is a writing model. It is not evidence for a sentence unless it is also checked as support for that sentence.

Each support record corresponds to one sentence in the manuscript. Give that record a stable `claim_id`, and keep the same id when the sentence is checked again. Record the check method with the existing levels: L1 metadata, L2 abstract or full text for numbers, L3 full text for guideline definitions and appraisals. Record whether the cited work supports that sentence in `match`.

Do not start a separate evidence ledger or literature library for these records. Use the existing claim-to-reference table.

## Steps

0. **Reference-list uniqueness.** Before the claim→ref table, extract the manuscript's numbered reference list and all in-text citation markers. Group entries by DOI, PMID, and normalized title/first author/year. The same work at two numbers is a **FAIL**, not an advisory. Keep one number, remove the duplicate entry, and renumber the remaining list and every in-text citation; verify the first-appearance order remains 1..N with no gaps. Return the renumbering to 05 for Track Changes. A reference defect found during 05/06/07 review is returned here and closed in the same revision round unless CC explicitly defers it.
1. **Claim→ref table.** One row for every literature claim in the Introduction and Discussion, including a literature claim with no citation (`ref = none`; `match = fail` unless it is a study finding or an explicit author recommendation). Methods stay uncited. Element 6 of the Introduction and the Discussion's first paragraph stay uncited (`Aitor-format.md`).
2. **Spot-check strong claims against the source.** Population, modality, direction of effect, author list, year, volume, DOI. A string copied from a sister manuscript is not a check. A year or volume "correction" counts only after the source confirms it.
3. **Fail the row** when the sentence asserts something the cited work does not claim, when consecutive sentences cite the same paper without a new claim, or when the DOI or author list was not read against the work. Do not invent a PMID or DOI.
4. **Hand back.** Fails return to 05 for wording (Accept / Weaken / Delete) or stay as 06 comments with the G-LIT dual plan. When a comment needs a substitute or supporting ref, Victor supplies suggested literature. Ownership: see `00_orchestrator/references/ownership-contract.md`. 00 may still decide whether a further substitute-ref search runs. 00 does not waive this verify pass.

## Not this file

- New Introduction search → `intro-evidence-pack.md`
- Number conflicts inside the cohort → `02_data-processing/qc/report-checks.md` and `05_manuscript/qc/manuscript-local-qc.md` (annotate only; do not invent the number)
- Citation coverage/quota → `05_manuscript/qc/citation-coverage.md` (G-05; a G-LIT PASS does not satisfy it)
