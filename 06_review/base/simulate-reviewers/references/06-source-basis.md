# Source basis

## Authoritative local source

- Primary local source: `references/editorial criteria and processes.md`
- Scope of authority:
  - publication criteria used for `Nature` Articles
  - peer-review entry criteria that editors use before external review
  - basis used when referees are selected
  - content expected in an ideal referee report
- This pack treats that file as the only authoritative local source for reviewer-facing behaviour in the current lab workflow.

## Direct source extracts converted into working rules

- Publication criteria for Articles:
  - the paper should report `original scientific research`
  - the paper should be of `outstanding scientific importance`
  - the paper should `reach a conclusion of interest to an interdisciplinary readership`
- Peer-review entry criteria used by editors:
  - the results seem `novel`
  - the results are `arresting`, meaning illuminating, unexpected, or surprising
  - the work has `immediate and far-reaching implications`
  - this first decision is `not a reflection on technical validity` or on importance inside the same field
- Readability expectation that matters for reviewer assessment:
  - submitted material receives `special attention` for readability
  - highly technical work should explain the background and the field impact clearly enough for `nonspecialist readers`
- Referee selection basis:
  - `independence` from the authors and their institutions
  - ability to evaluate `technical aspects` fully and fairly
  - may be `currently or recently assessing related submissions`
  - `availability` within the requested review time
- Ideal referee report content:
  - indicate `who will be interested in the new results and why`
  - indicate `technical failings` that must be addressed before the authors' case is established
- Editor-versus-referee boundary in the local criteria:
  - editors judge whether the work is likely to interest readers `outside its immediate field`
  - referees may still help when significance was overestimated or `undersold`
  - editors treat it as essential that `technical failings` be addressed
  - editors are `not strictly bound` by referee opinions on whether the work belongs in `Nature`

## Local rule summary

- Reviewer outputs evaluate the manuscript against the lab axes grounded in that local file only:
  - `originality`
  - `scientific importance / significance`
  - `interest beyond the immediate field / interdisciplinary readership`
  - `technical soundness / technical failings`
  - `readability for nonspecialists` when that can be inferred from the manuscript
- Reviewer outputs must not pretend to make the editor's acceptance decision.
- Reviewer outputs may comment on whether significance seems overstated or understated, because the local criteria allow helpful referee advice there.
- Reviewer outputs must distinguish:
  - what the manuscript evidence supports
  - what is missing or technically weak
  - what cannot be assessed from the provided material
- When the manuscript packet is incomplete, use `AUTHOR_INPUT_NEEDED` or an equivalent missing-evidence flag. Do not invent facts.

## Conservative implementation choices

- By default the pack returns exactly `3 mutually blind reviewer reports + 1 post-review synthesis`.
  - This is a lab implementation choice, not a requirement stated by the local criteria file.
- The three reviewers receive the same immutable source packet, but they work in mutually blind contexts with preassigned emphasis briefs. They do not receive shared concerns or other reports.
  - Mutual blindness is a lab simulation rule for review integrity. It is not a claim about every journal workflow.
- Reviewer differences must not rely on invented identity, seniority, institution, demographic profile, or a narrow specialty role.
  - This is a conservative anti-hallucination rule, chosen because the local criteria do not define reviewer personas.
- The output includes an explicit `Risk / unsupported claims` section.
  - This is a local QA device, not an official journal format requirement.
- The pack uses a 12-axis technical concern taxonomy as an internal coverage checklist.
  - This is a lab organizing device. It is not an official journal taxonomy, and it is not a claim about how often concerns appear in past reviews.
- Each substantive concern carries a claim pointer and an evidence pointer.
  - This is a local traceability rule. It must never cause the pack to invent locations or manuscript facts.
- Pairwise reviewer concern overlap is measured only after reports are frozen.
  - It is descriptive evidence for the synthesis. It is never a target used to redistribute concerns or to manufacture diversity.
- The pack uses explicit section labels such as `Review setup`, `Reviewer 1`, and `Cross-review synthesis (post-review; not shown to reviewers)`.
  - This is a formatting contract for usability, not a claim about an external source.

## Implementation implications

- If the user asks for an author rebuttal, route to `tighten-response`, not this skill.
- If the user asks for simulated peer review, stay in reviewer mode:
  - assess claims
  - identify the likely interested readership
  - identify technical failings
  - avoid drafting editorial decision language as the default output
- If the manuscript seems technically valid but not clearly of broad interest, the reports may say so. The local criteria separate technical validity from editorial selection.
- If the manuscript is of broad interest but the evidence is incomplete, the reports must still foreground technical failings, because those failings have to be addressed before the authors' case is established.
