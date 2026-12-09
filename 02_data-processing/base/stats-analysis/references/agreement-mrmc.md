# Agreement and multi-reader multi-case (MRMC)

Pick the statistic by data type; state the model, not just the number.

## Pick by data type

| Data | Statistic |
|---|---|
| 2 readers, nominal categories | **Cohen's kappa** |
| 2 readers, **ordered** categories (e.g. BI-RADS, Likert) | **weighted kappa** (linear or quadratic — state which) |
| ≥ 3 readers, nominal | **Fleiss' kappa** |
| Continuous (size, SUV, volume) | **ICC** + **Bland-Altman** |
| Ordinal/continuous, rank concordance | Kendall's W |

- Report kappa with 95% CI and an interpretation band, but note kappa depends on prevalence /
  marginal distributions (report observed agreement too).
- For continuous measurements, kappa is the wrong statistic — use ICC and Bland-Altman.

## ICC — specify the model

Report the full specification (McGraw & Wong / Koo & Li form), e.g. *"ICC(A,1), two-way
mixed-effects, absolute agreement, single rater."* State the model (one-way random / two-way
random / two-way mixed), the type (absolute agreement vs consistency), and the unit (single rater
vs mean of k raters). Using "consistency" when absolute agreement is needed silently hides
systematic bias.

The lab radiomics reproducibility filter's exact ICC form and cut-off are a house rule in
`02_data-processing/advanced/analysis/pipeline.md`; do not restate it as a generic threshold here.

## Bland-Altman (continuous, two methods/readers)

Plot mean vs difference; report **bias** (mean difference) and **95% limits of agreement**
(bias ± 1.96·SD). Check for proportional bias (trend vs magnitude). Hand the plot to live
`plot-figures`.

## MRMC — the right framework for reader studies

When **multiple readers** each read **multiple cases** (e.g. AI-vs-no-AI, or comparing
modalities), both readers and cases are random effects. Averaging readers and running a plain
DeLong **underestimates variance** and overstates significance.

- **Designs**: fully crossed (every reader reads every case) is most powerful; report the design.
- **Analysis**: **Obuchowski-Rockette (OR)** and **Dorfman-Berbaum-Metz (DBM)** (now unified,
  "OR-DBM") for AUC/figure-of-merit differences.
- **Endpoints**: ROC AUC, or location-specific (JAFROC/wAFROC) when localisation matters.
- **Reader-averaged** estimate with CI; the conclusion is about the reader population, not just
  these readers.
- **Power/sample size** before the study (number of readers × cases) → `calc-sample-size`.

## Reporting sentences

*"Radiomic features with ICC below the reproducibility cut-off were excluded. Inter-reader
agreement was substantial (ICC(A,1) = 0.82; 95% CI: 0.75, 0.87; two-way mixed, absolute
agreement, single rater)."*

*"In the MRMC analysis (6 readers, 300 cases, fully crossed), reader-averaged AUC improved from
0.81 to 0.87 with AI assistance (difference 0.06; 95% CI: 0.02, 0.10; P = .005;
Obuchowski-Rockette)."*

## Reviewer hot-spots

ICC model unspecified; kappa used for continuous data; readers averaged then DeLong'd;
fixed-reader conclusion generalised to all radiologists; no pre-study power for the reader study.
