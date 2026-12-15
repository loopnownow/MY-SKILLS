# Standing delivery rules (00 pointers)

## HTML

Whenever this lab **creates or edits** `.html`, follow [`html-visual-design.md`](html-visual-design.md) (structure, a11y, no CDN, palette). Full-repo HTML architecture audits are **off** until the user asks. Do **not** vendor lab console / starter HTML pages into MY-SKILLS (rules only).

## Visualization compiler

Visualization is rendered locally from the repository's own IR. It is not a skill and not a top-level `07` layer, and no external renderer runs. MY-SKILLS sources stay authoritative. Contract lives under **`02_data-processing/advanced/visualization/`**: `visualization-architecture.md`, `visualization-source-contract.yaml`. Rebuild: `python -B {CODES}\tools\visualization\gen_visualization.py` (offline; nothing is downloaded or unpacked). Generated HTML under the dir given by `--out` / env `MY_SKILLS_VIZ_OUT` (required; no default; former `my-skills-viz` retired 2026-10-20) is disposable and is not a fact source. It is **not** committed under MY-SKILLS (`docs/` removed). Diagrams use the in-repo registry. Do not crawl outside this repo for skill bodies.

## Deliverable drop points

Pointer only. Final / intermediate / report / QC / manuscript / table drop points → `{RULES}\zones\zone-projects.md`「文件落点」. Project `ref/` map → `{RULES}\projects\project-ref-layout.md`. Write-disk authorization and the new-file / new-folder limits → `{RULES}\My rule.md` §2. Reporting levels → `{RULES}\core\execution.md` §5.

## accepted closeout (t1806u / t1809u / t1840u)

Pointer only. **Relations / harvest authorization / divert map** → `{RULES}\zones\zone-projects.md` 「工作区关系：阶段 · 分流 · harvest · 冷库」 (harvest ≠ closeout; harvest needs same-turn owner auth from drafting / pre-submit / reviewing / accepted / archived / `.Del`; closeout does not replace harvest; harvest does not replace disk moves).

**Landing detail** → `{RULES}\zones\zone-projects.md` 「accepted 收工」: after authorized harvest (or `skill_ref=none`), slim `accepted\<prefix_suffix>\`, then move into `archived\<family>\<prefix_suffix>\` + `ARCHIVED.md`. Hard-keep: `Manuscript_<slug>_clean.docx` (latest, all revisions accepted, no marks, no version number) + the latest `Manuscript_<slug>_{V|R|P}<x>[.<y>][_tracked].docx` (`_tracked` = marks kept; older versioned / tracked copies and root PDFs → `ref/tmp/`, kept) + `FinalData_<slug>.xlsx` (or data.xlsx pinned in `ref/README`) + optional `ref/settings.ini` → `_DataBase\<family>\<prefix_suffix>\`. Project-tree `R*` / `P*` folders go whole into `_DataBase\<family>\<prefix_suffix>\` (>=20 loose → zip-first); after QC originals → `.Del\_by-project\<slug>\`.

Disease shortcode + family L1 SSOT: `_DataBase\_diseases.csv` (`family` column). archived / `_DataBase` L1 = `<family>` (same-source aggregation; t1829u). Leaf suffix still base shortcode. Shared raw once: family raw pool `<family>\__zip\<leaf>\` (archives), thesis raw `<family>\_thesis\<slug>\`, ethics material out of `_DataBase`, or primary leaf + `ref/settings.ini` pointer. Rules: `{RULES}\zones\zone-database.md` §2（非课题分支与家族分桶）/ `{RULES}\database\db-library-layout.md` §4（家族桶三类落点）; cold store → `{RULES}\zones\zone-projects.md` 「archived 冷库」.


## ethics retention (t1849u)

Pointer only. **Retention / retire `_lab\ethics`** → `{RULES}\library\library-taxonomy.md` §3:
approval-letter originals with date ≥ 2023-11-10 only into `{lib_root}\ethics\approvals\` (no ethics folder kept on the `_DataBase` side);
clinical protocol + ICF keep all there; `_DataBase\_lab\ethics` retired → `.Del` (Bai moves disk).
`{lib_root}\ethics\approvals` remains library SSOT for indexed approval-letter PDF.
