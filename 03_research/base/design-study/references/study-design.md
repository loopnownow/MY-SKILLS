# Study design — contract and feasibility order

Turn the user's data and clinical interest into a feasible imaging study. Choose the design
skeleton from [study-blueprints.md](study-blueprints.md); validation from
[validation-strategy.md](validation-strategy.md). House archetypes and venue tiering live in
`03_research/advanced/design/study-design.md`.

## Study design contract

Fill this in before any modelling; the fields are the design, not a summary of it.

```text
Clinical question:
Target population:
Imaging modality:
Prediction/segmentation target:
Label source:
Analysis unit:
Training data:
Internal validation:
External validation:
Primary metric:
Secondary metrics:
Clinical use scenario:
Main risk:
```

## Feasibility ranking

Rank project ideas by:

1. label reliability
2. sample size and event count
3. external or temporal validation availability
4. segmentation burden
5. clinical usefulness
6. method novelty
7. reporting and reproducibility burden

Method novelty cannot rescue weak labels or invalid validation.

## Before fixing the design

- Fix the endpoint and estimand first (→ [endpoints-and-estimands.md](endpoints-and-estimands.md)).
- Triage feasibility before blueprint choice (→ [feasibility-triage.md](feasibility-triage.md)).
- Run the design-fidelity check (one design name in four places, case-control's three parts,
  sampling window, selection bias) → [design-fidelity.md](design-fidelity.md).
- Name the single binding constraint; hand n/EPV to `calc-sample-size`.
