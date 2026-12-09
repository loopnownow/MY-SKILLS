---
name: "clinical-translation"
domain: "03_research"
trigger: ["转化", "clinical translation", "reader study", "读者研究", "临床转化", "前瞻性验证", "PACS/RIS"]
inputs: ["retrospective_model", "use_scenario", "reader_plan"]
outputs: ["translation_plan", "claim_ladder", "reader_study_design"]
tools: ["checklist"]
quality_control: "retrospective AUC is not clinical readiness; threshold maps to an action"
owner: "03_research/base/clinical-translation/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Clinical translation, reader studies & prospective validation

Contract only for clinical-translation: scope, bans, decision nodes, and pointers. It does not
restate a step recipe; the opened reference pages carry the working detail. Translational
**design** only — statistics go to `02_data-processing` (`stats-analysis` / `model-evaluation`),
reporting checklists to `05_manuscript/qc/check-reporting/`.

## Core stance (never relaxed)

- **Retrospective AUC ≠ clinical utility.** Discrimination on a curated set says nothing about
  patient benefit. The claim must be earned with utility evidence, not asserted.
- **Define the use scenario first.** Screening, triage, diagnosis, staging, prognosis,
  treatment-response, surveillance, or MDT support — each fixes the output, the threshold, and
  the cost of errors.
- **Reader studies are designed, not improvised.** MRMC with washout, randomised order,
  radiologist-alone vs radiologist+AI, reader experience reported.
- **Thresholds map to actions.** Every operating point implies a clinical action and a cost of
  false positives/negatives; net-benefit/decision-curve quantifies it.
- **Prospective beats retrospective; real-world beats curated.** Plan temporal / prospective /
  real-world validation and the PACS/RIS workflow position.
- **Integrity & safety.** Plan only; never claim deployment readiness without the evidence, and
  never give individual-patient clinical or diagnostic recommendations.

## When to use

- "Design a reader study / clinician+AI gain study." / 「帮我设计读者研究 / 医生+AI 增益研究。」
- "What does it take to claim clinical utility / move toward deployment?"
- "Plan a prospective / real-world validation." / 「前瞻性验证、真实世界验证怎么设计？」
- "Map my model's threshold to a clinical action / net benefit."
- "Where does this sit in the PACS/RIS workflow?"

## Decision nodes

1. **Use scenario** — pathway position, decision-maker, output type, error costs →
   [references/use-scenario.md](references/use-scenario.md).
2. **Threshold-to-action map** — operating point(s), the action each triggers, net-benefit
   framing → [references/threshold-to-action.md](references/threshold-to-action.md).
3. **Reader study, if clinician impact is claimed** — MRMC, washout, randomisation, arms,
   outcomes → [references/reader-study.md](references/reader-study.md).
4. **Regulatory / deployment framing** — bound the claim by intended use, model lock/
   adaptation, human oversight, monitoring, evidence level →
   [references/regulatory-and-deployment-readiness.md](references/regulatory-and-deployment-readiness.md).
5. **Prospective / real-world plan** — temporal/prospective/RWE design, workflow position,
   drift monitoring, failure handling → [references/prospective-deployment.md](references/prospective-deployment.md).
6. **Bound the claim** — state exactly which evidence level licenses which claim; mark the
   current honest claim on the ladder.

## Constraints

- Never let a retrospective AUC masquerade as clinical readiness.
- Never claim deployment readiness without prospective/real-world evidence.
- Never compute MRMC/net-benefit statistics in this pack; hand them to `02_data-processing`.
- Never give individual-patient clinical or diagnostic advice.
- Never invent a planned reader count, case count, or workflow metric.

## Output contract

1. **`Use scenario`** — pathway position, decision-maker, output type, error costs.
2. **`Threshold-to-action map`** — operating point(s) → action; net-benefit/DCA framing.
3. **`Reader-study design`** (if applicable) — readers, washout, randomisation, arms, outcomes,
   statistic (MRMC → `stats-analysis`).
4. **`Regulatory/deployment readiness`** — intended use, locked/adaptive status, oversight,
   change-control/revalidation, monitoring, items needing live verification.
5. **`Prospective/real-world plan`** — design, workflow integration, monitoring, drift.
6. **`Claim ladder`** — what each evidence level licenses (retrospective → reader → prospective →
   deployment), with the current honest claim marked.

## Handoffs

- MRMC / net-benefit / decision-curve statistics → `02_data-processing` (`stats-analysis` /
  `model-evaluation`).
- Reader-study reporting (DECIDE-AI / CONSORT-AI) → `05_manuscript` (`05_manuscript/qc/check-reporting/`).
- The validation cohort / temporal design → `03_research` (`design-study` / `fill-protocol`).
- Reader-study figures, net-benefit plots → `02_data-processing` (live `plot-figures`).
