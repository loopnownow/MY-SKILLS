# Literature

Use this file when searching, screening, or organizing radiology AI literature.

## Search stance

Search for concepts, not only exact titles. Combine:

- disease: lung cancer, HCC, glioma, breast cancer, rectal cancer, stroke, etc.
- modality: CT, MRI, PET/CT, ultrasound, mammography, pathology, multimodal
- task: classification, segmentation, prognosis, response prediction, survival, radiogenomics
- method: radiomics, deep learning, transformer, foundation model, self-supervised,
  multimodal fusion, domain adaptation, calibration
- standard: CLAIM, CLEAR, RQS, IBSI, TRIPOD+AI, PROBAST+AI, STARD-AI, METRICS

## Source hierarchy

1. Primary research articles and official guideline papers.
2. Systematic reviews or scoping reviews for landscape mapping.
3. Publisher pages, PubMed, arXiv, and conference proceedings for discovery.
4. Secondary databases only as discovery aids.

## 2023-2026 evidence layer

When the user asks for "近三年", "前沿", "高水平期刊", "发表规律", "选题依据",
or journal-fit evidence, load the in-domain frontier notes under `03_research/base/design-study/references/`
and `02_data-processing/base/stats-analysis/`, plus the advanced lit bank (`03_research/advanced/lit-bank.md`).
journal selection / where to submit → `03_research` (journal-selection). Do not use `05_manuscript/base/write-paper/`
as a journal-selection SOP (house style there applies after a venue is known).

Use this evidence layer as a PubMed-verified seed map. Do not call it exhaustive.
For final manuscript citation lists, run a fresh search and update the search date.

## Screening tiers

| Tier | Meaning |
|---|---|
| `direct` | Same disease, modality, task, and validation need |
| `method-transfer` | Different disease but method can transfer |
| `background` | Helps frame trend or clinical need |
| `weak` | Related keywords but not useful for the project |

## Reading depth after ranking

After retrieval, keep a ranked candidate list. Rank it with the existing screening tiers, evidence level, and year rules. A candidate list is not a verified conclusion.

Decide how many papers to read closely from the size of the question. From the ranked list, closely read the most important 3 to 5 papers. This close-read count does not replace the project-start target of about 30 related papers, and it does not replace the brainstorm rule of 1 to 2 closest comparator papers.

Do not cite a candidate until the source has been read. If only the abstract is available, keep the existing full-text rule, and do not treat the abstract as a verified reading of the paper.

Do not guess an abbreviation the owner did not use, and do not expand an abbreviation the owner did not use. Concept-combination search already in this file still applies.

## Appraisal during brainstorm / exploration

When the owner is brainstorming, exploring a topic, or running question-to-reference R1-R2, literature search is mandatory. Do not lock a study design on an un-searched brainstorm.

After retrieval, appraise each item on these axes (qualitative; do not invent a single numeric score):

1. **Relevance** to the keyword / PICO set and related content — use the screening tiers above (`direct` / `method-transfer` / `background` / `weak`).
2. **Evidence level** (highest first): current diagnostic criteria and guidelines; systematic review or meta-analysis; RCT; prospective cohort; retrospective or other observational; narrative review or case report / series.
3. **Diagnostic criteria and guidelines** — the current version of a relevant diagnostic standard or guideline is a must-keep, even if older than five years. Name the issuing body and year.
4. **Year** — the project-start target (about 30 related papers from the last 5 years) still applies to the related-paper set. Year is a tiebreaker among comparable primary studies, not a reason to drop a still-current guideline or diagnostic standard. Non-guideline primary studies are not invalidated by age alone (see `00_orchestrator/workflows/research-exploration-loop.md` freshness).

### Full text vs abstract

- If full text can be obtained (open access, or later provided by the owner), retrieve it and land it in the library via `lit-fulltext`.
- If it cannot, **keep the abstract and bibliographic record**. Do not drop the item from the worklist, `lit-bank`, or `ref/refer/` pointers solely because full text is missing. Overlap grade stays `Uncertain` when the abstract is insufficient (see the matrix below).
- **Important literature without full text must be reported to the owner** (title, DOI or PMID, and why it is important), so the owner can provide the file. After the owner provides it, land it in `{lib_root}` through the existing intake gate (`references/library-intake.md` and `lit-fulltext`). Do not silently skip these items or bury them only in `manual_needed.txt`.

**Important** (report and ask the owner to provide) means any of:

- the current relevant diagnostic criteria;
- the current relevant guideline;
- screening tier `direct` and evidence level at systematic review / meta-analysis, RCT, or a key prospective study.

Other paywalled or otherwise unavailable items stay as abstracts on the record. Do not hand the owner the entire `manual_needed.txt` list.

### Comparator contrast during brainstorm

- **Closest comparator papers.** Brainstorming must find the most relevant literature: at least 1-2 papers. Using the existing `direct` tier, evidence level, and year, choose the studies closest to this question's population, endpoint, and methods. If only one paper is truly close, use that one; do not fill the count with background literature. A current diagnostic standard or guideline that decides the endpoint is kept separately and does not count toward these 1-2 comparator studies.
- **Full text before contrast.** Download the full text before comparing. Check `{lib_root}\_references` first, then open access. If the full text cannot be downloaded, tell 城城 the title, DOI or PMID, and why that paper is the most relevant. When only the abstract is available, mark the contrast as unfinished, and do not write abstract conclusions as verified differences.
- **Sci-Hub.** Sci-Hub may be used for one article only after 城城 explicitly approves that article. Without that approval, do not download from Sci-Hub automatically and do not script it. Land an obtained PDF in the literature library under the existing intake rules; the project keeps only a `DOI_*.md` pointer and does not keep a PDF copy.
- **Candidate highlights from the full text.** From the full text, write the differences from the closest studies, the improvements, and the gap filled, as candidate highlights of the current article. Each item names which paper and which place in the full text supports it. Do not invent a difference that the full text does not state.
- **Highlights in the four-block output.** Put these highlights into the existing four-block brainstorm output as part of the candidate directions. Still ask 城城 numbered questions, each with a recommended default. Until 城城 answers, the directions stay draft: do not lock design and do not write `design-lock`.

## High-impact journal seed map

When a user asks for frontiers or a publishable topic, start with a current search, then
use this seed map to structure the synthesis. Verify details before citing in a final
manuscript because this list is a curated starting point, not an exhaustive review.

### Reporting and standards

| Theme | Example source |
|---|---|
| AI medical imaging reporting | CLAIM 2024 Update, Radiology: Artificial Intelligence, PMID 38809149 |
| Radiomics reproducibility | IBSI standardized convolutional filters, Radiology, PMID 38319168 |
| Generalizable segmentation benchmark | TotalSegmentator, Radiology: Artificial Intelligence, PMID 37795137 |

### Prospective, reader, or workflow studies

| Theme | Example source |
|---|---|
| Mammography screening AI prospective/paired-reader | Lancet Digital Health MASAI-related papers, PMIDs 37690911, 39904652 |
| Mammography real-world implementation | Nature Medicine, PMID 39775040 |
| Breast cancer detection with AI | Nature Medicine, PMID 40346277 |
| Prostate MRI reader comparison/non-inferiority | Lancet Oncology PI-CAI, PMID 38876123 |
| Pancreatic cancer CT AI and radiologists | Lancet Oncology PANORAMA, PMID 41275871 |
| Lung cancer pathway prioritization | Nature Medicine LungIMPACT, PMID 41876649 |

### Multicenter imaging AI and radiomics

| Theme | Example source |
|---|---|
| CT ensemble DL for immunotherapy benefit in NSCLC | Lancet Digital Health, PMID 37268451 |
| CT angiography intracranial aneurysm multicenter validation | Lancet Digital Health, PMID 38519154 |
| Three-phase CT deep learning radiomics for HCC warning | eClinicalMedicine, PMID 39070173 |
| 2D/3D/fusion model comparison for occult lymph node metastasis | eClinicalMedicine, PMID 38261897 |
| Deep learning radiomics for gastric cancer TME/response | Cell Reports Medicine, PMID 37557177 |
| Interpretable multimodal gastric cancer response model | Cell Reports Medicine, PMID 39637859 |
| Synthetic PET from CT for lung cancer | Cell Reports Medicine, PMID 38471502 |

### Multimodal, radiogenomics, and radiopathomics

| Theme | Example source |
|---|---|
| Radiology + pathology image features for lung cancer outcome | npj Precision Oncology, PMID 40467921 |
| Radio-multiomic breast cancer outcome | npj Precision Oncology, PMID 39244594 |
| Glioma molecular alterations, grade, and prognosis | npj Precision Oncology, PMID 39152182 |
| MRI transformer/radiomics for IDH-wildtype TERT-mutant glioma | npj Precision Oncology, PMID 40148588 |
| Multi-scale radiomics and deep learning for Ki-67 | npj Precision Oncology, PMID 41353523 |
| PET/CT biomarkers plus multi-omics in lymphoma | Cell Reports Medicine, PMID 41260205 |

### Foundation, generative, and generalist imaging AI

| Theme | Example source |
|---|---|
| Generalist biomedical vision-language model | Nature Medicine, PMID 39112796 |
| Echocardiogram vision-language foundation model | Nature Medicine, PMID 38689062 |
| Self-improving generative foundation model for synthetic medical imaging | Nature Medicine, PMID 39663467 |
| Lung CT vision foundation model | Nature Communications, PMID 41339572 |
| Universal full-body segmentation model | Nature Communications, PMID 41136445 |
| Low-data generative AI segmentation | Nature Communications, PMID 40659619 |
| Distributed medical imaging heterogeneity | Nature Communications, PMID 41136442 |

## Pre-search lock (before any query)

Do not start a search until `ref/design-lock.md` has a **Pre-search literature plan**: the search question, literature inclusion/exclusion, and evidence grade plan. That plan is required before `lit-search` and is **not** one of the six stats-lock acceptance fields. Literature I/E ≠ subject I/E in design-lock §5.

During the run, do not silently widen, shrink, or reframe that plan. If full-text reading shows a real need to change scope, stop, ask the owner, and only after a nod return to `design-study` to update the lock. Closest similar studies, and contrary or negative studies, stay on the record (see § Contradictions).

## Search log

Every `lit-search` run appends rows to the project file `ref/refer/search_log.csv` (copy the header from [search_log.template.csv](search_log.template.csv) on first use). This extends the scarcity_check search-log habit to **every** retrieval, not only scarcity cards.

| Column | Fill |
|---|---|
| `date` | Search date (Asia/Shanghai, `YYYY-MM-DD`) |
| `database` | PubMed, Europe PMC, Scopus, Web of Science, guideline site, etc. |
| `query` | Exact query string or concept combination as run |
| `hits` | Number returned before screening |
| `screened` | Number screened (title/abstract) |
| `kept` | Number kept for the worklist / Evidence Pack |
| `screen_reason` | Short inclusion/exclusion rationale for this run (or pointer to design-lock literature I/E) |
| `notes` | Optional (filters, date limits, why a database was added) |

Reuse the same rows when topping up literature later; do not invent a second undocumented strategy. The log is a **strategy ledger**. It is not a store of PDFs or retrieval snapshots — project side still keeps pointers only (`library-intake.md`).

## Complementary search directions

When judging relatedness or novelty of a study question, organize at least three complementary searches:

1. **Question search**: disease or population + clinical question or endpoint.
2. **Method search**: core method, model, modality, feature, or mechanism.
3. **Adjacent-field search**: a related disease, a related endpoint, or a similar technical path.

Record each leg in `ref/refer/search_log.csv`. Do not claim exhaustive coverage unless the pre-specified strategy was actually run. Citations recalled from model memory stay unverified until a real search confirms them; confirmation uses `verify-refs`, not a second literature skill.

## Medical comparison matrix (prior-art)

When comparing the planned study with retrieved work, use these axes. This is a qualitative comparison, not a novelty score, and not a new fine id.

| Axis | What to check | Common misjudgement |
|---|---|---|
| Clinical or scientific question | Disease, clinical scene, purpose, and target population | Same or different disease name alone decides overlap or novelty |
| Population and setting | Inclusion, disease stage, centre, and clinical scene | Ignoring population or setting differences |
| Data or modality | CT, MRI, US, PET, pathology, omics, clinical variables | Treating a modality change as scientific novelty |
| Feature or measurement | ROI, imaging feature, quantitative index, measurement protocol | Comparing model names only |
| Core mechanism | Biological mechanism, pathophysiological chain, or algorithm mechanism | Reading association as a causal mechanism |
| Method or model | Statistics, machine-learning model, feature selection, fusion | Calling a classifier swap a method innovation |
| Endpoint | Diagnosis, typing, prognosis, treatment response, survival | Ignoring endpoint-definition differences |
| Validation | Internal, temporal, external, multicentre, prospective | Calling a random split external validation |
| Clinical utility | Decision effect, net benefit, workflow, cost, access | Reading an AUC gain as clinical value |
| Evidence strength | Sample size, bias risk, confidence interval, independent repetition | Judging strength by paper count only |

Overlap grade (must name the overlapping axes and cite evidence):

- **High**: question, core method or mechanism, and endpoint are close, and population or data differences are not enough to make a clear contribution.
- **Moderate**: some key axes overlap, but a verifiable difference remains in population, mechanism, data, or validation.
- **Low**: the core question or mechanism is clearly different, and the difference has literature support.
- **Uncertain**: the abstract is insufficient or the key full text is unavailable; do not force a grade.

Do not treat a model-generated similarity score as objective evidence of novelty. Do not claim "first" or "fills a gap" solely because a search returned no exact match. Closest similar studies, and contrary or negative studies, stay on the record.

## Contradictions

When two or more retained sources disagree on a material point (effect direction, strength, population, or endpoint), write them into the project `ref/refer/contradictions.md` (template: [contradictions.md](contradictions.md)) and set `conflicts_with` on the Evidence Pack rows. 05 must present the conflict side by side in Introduction or Discussion. Do not rewrite disagreement as "studies have shown" or as settled consensus. Claim Map rows marked `conflicting` keep weaken / qualify / delete and should point here.

Honest definitions of "external" remain in `03_research/base/design-study/references/validation-strategy.md`. Do not restate that ladder here.

## Output

```text
Search strategy
- Date searched:
- Query concepts:
- Inclusion logic:
- Evidence seed boundary:
- search_log.csv rows appended: yes / no (path: ref/refer/search_log.csv)

Evidence map
| Theme | Representative papers | Why relevant | Transfer risk |

Contradictions
- ref/refer/contradictions.md updated: yes / no / none found

Actionable gap
- What remains under-addressed:
- What the user's data can test:
```

## Common mistakes

- Listing many papers without explaining how they change the study design.
- Treating arXiv performance as established clinical evidence.
- Ignoring negative, external-validation, or reproducibility papers.
- Using outdated guidelines when the user asks for current reporting standards.
- Equating "published in a high-impact journal" with suitability for the user's data.
- Claiming novelty from a single-database miss, or from "no exact title match".
- Equating a modality change or a classifier swap with scientific innovation.
- Calling a random split "external validation".
