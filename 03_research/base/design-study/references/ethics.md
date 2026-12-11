# Ethics — protocol-stage frames and statements

Use when the user asks about ethics approval, consent waiver, retrospective clinical imaging
research, privacy, de-identification, data sharing restrictions, multi-center data-use
agreements, or the ethics statement a protocol/manuscript must carry.

Goal: help authors state existing approvals and limits accurately. This does not replace an
IRB/ethics-committee opinion and must not invent approvals that do not exist.

**The ethics validity period (approval validity window) is not general knowledge.** The design/fill-stage check
lives in `03_research/advanced/ethics.md` § Ethics validity period; the manuscript
window check's main clause is `05_manuscript/base/write-paper/SKILL.md` § Ethics collection-window check.

## First questions

- Is the study retrospective, prospective, registry, or multi-center retrospective analysis?
- Is ethics approval already in place? Which body, number, date, and which centers does it cover?
- Is informed consent waived? Who approved the waiver basis?
- Does it involve imaging, clinical, pathology, genomics, transcriptomics, single-cell, or
  spatial-omics data?
- Does it involve cross-institution transfer, cloud training, model deployment, or public sharing?
- Are data de-identified? Which fields cannot be shared?
- Does the target journal require a specific Ethics/Consent/Data Availability format?

## Ethics statement elements

Include only true facts:

- approving ethics committee or IRB
- approval number
- study design
- consent status or waiver
- data de-identification
- compliance with institutional rules
- multi-center approval or local approvals when applicable
- controlled-access restrictions if data cannot be public

## Retrospective study skeleton

```text
This retrospective study was approved by [ethics committee/institutional review board]
of [institution] (approval No. [number]), and the requirement for written informed
consent was waived due to the retrospective nature of the study. All imaging and
clinical data were de-identified before analysis.
```

Use only if the user confirms approval and waiver. If not confirmed, ask for the facts.

## Multicenter wording

```text
Each participating center obtained local ethics approval or was covered by the
central approval according to institutional requirements. Data were transferred and
analyzed under approved data-use agreements after de-identification.
```

Use only when true. If centers have different approvals, list them in the supplement or state
that center-specific approvals were obtained (each with its own validity window).

## Consent and privacy

Check:

- direct identifiers removed
- dates shifted or generalized where needed
- DICOM metadata scrubbed
- accession numbers removed
- rare disease and small-cell privacy risk
- genetic and omics data re-identification risk
- data-use agreement restrictions
- cloud or third-party processing approval

## Data sharing ethics

Possible positions:

- public open sharing: only when allowed and de-identified
- controlled access: common for clinical imaging and omics data
- no public sharing: acceptable when justified by consent, law, or institutional policy
- derived data sharing: feature tables, aggregate statistics, trained weights, or code

Use live `clean-data` (`data.md`) and live `preprocess-imaging`
(`02_data-processing/base/preprocess-imaging/references/reproducibility-qc.md`) together for
availability wording.

## Output format

```text
Ethics framing
- Study type:
- Approval status:
- Data types and privacy risks:

Needs author confirmation
- [IRB, approval number, validity start/end, consent waiver, data-use agreement, sharing limits]

Ethics / informed-consent text
[only after facts are supplied]

Data-sharing limits
- Shareable:
- Controlled access:
- Not shareable:

Pre-submission risks
- [missing approval, unclear waiver, window outside validity period, identifiable metadata, omics privacy]
```

## Red lines

- Do not invent ethics approval, waiver, approval numbers, committee names, or dates.
- Do not provide legal advice; recommend checking institutional IRB and journal requirements.
- Do not recommend sharing identifiable DICOM, genetic, or clinical data.
- Do not imply consent waiver unless confirmed.
- Do not ignore multi-center approval and data-use agreement differences.
