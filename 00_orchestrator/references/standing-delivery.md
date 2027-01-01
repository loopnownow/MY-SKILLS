# Standing delivery rules (00 pointers)

## HTML

Whenever this lab **creates or edits** `.html`, follow [`html-visual-design.md`](html-visual-design.md) (structure, a11y, no CDN, palette). Full-repo HTML architecture audits are **off** until the user asks. Do **not** vendor lab console / starter HTML pages into MY-SKILLS (rules only).

## Visualization compiler

Visualization is rendered locally from the repository's own IR. It is not a skill and not a top-level `07` layer, and no external renderer runs. MY-SKILLS sources stay authoritative. Contract lives under **`02_data-processing/advanced/visualization/`**: `visualization-architecture.md`, `visualization-source-contract.yaml`. Rebuild: `python -B {CODES}\tools\visualization\gen_visualization.py` (offline; nothing is downloaded or unpacked). Generated HTML under the dir given by `--out` / env `MY_SKILLS_VIZ_OUT` (required; no default) is disposable and is not a fact source. It is **not** committed under MY-SKILLS. Diagrams use the in-repo registry. Do not crawl outside this repo for skill bodies.

## Deliverable drop points

Pointer only. Final / intermediate / report / QC / manuscript / table drop points → `{RULES}\zones\zone-projects.md`「文件落点」. Project `ref/` map → `{RULES}\projects\project-ref-layout.md`. Write-disk authorization and the new-file / new-folder limits → `{RULES}\My rule.md` §2. Reporting levels → `{RULES}\core\execution.md` §5.

任务完成消息不带完整地址，正文 → `{RULES}\core\execution.md` §5。

## closeout (paper landing)

Pointer only. **Relations / harvest authorization / divert map** → `{RULES}\zones\zone-projects.md` 「工作区关系：阶段 · 分流 · harvest · 冷库」 (harvest ≠ closeout; harvest needs same-turn owner auth from drafting / pre-submit / reviewing / `{RAW}\<family>\<slug>\paper\` / `.Del`; closeout does not replace harvest; harvest does not replace disk moves).

**Landing detail** → `{RULES}\zones\zone-projects.md` 「closeout 收工」: after authorized harvest (or `skill_ref=none`), slim `reviewing\<prefix_suffix>\`, then move it directly into `{RAW}\<family>\<prefix_suffix>\paper\` + `ARCHIVED.md` (`accepted` / `archived` retired). `paper\` hard-keep is only `FinalData_*.xlsx` (or data.xlsx pinned in `ref/README`), `ref/settings.ini`, `ARCHIVED.md`, and `ref/refer/` `DOI_*.md` / `NOID_*.md` pointers. Final Word (the latest `Manuscript_<slug>_{V|R|P}<x>[.<y>][_tracked].docx`, plus a `Manuscript_<slug>_clean.docx` only if the owner named one) and other non-reproduction files move to `{DEL}\_by-project\<slug>\` after harvest; not deleted. Project-tree `R*` / `P*` folders no longer go whole into `_DataBase`; they move to `{DEL}\_by-project\<slug>\` after harvest. Missing `FinalData` or `settings.ini` is not recreated.

Disease shortcode + family L1 SSOT: `_DataBase\_diseases.csv` (`family` column). `paper\` sits inside the `_DataBase\<family>\<slug>\` leaf, L1 = `<family>` (same-source aggregation). Leaf suffix still base shortcode. Shared raw once: family raw pool `<family>\__zip\<leaf>\` (archives), thesis raw `<family>\_thesis\<slug>\`, ethics material out of `_DataBase`, or primary leaf + `ref/settings.ini` pointer. Rules: `{RULES}\zones\zone-database.md` §2（非课题分支与家族分桶）/ `{RULES}\database\db-library-layout.md` §4（家族桶三类落点）; closeout landing → `{RULES}\zones\zone-projects.md` 「paper 收工落点」.


## ethics retention

Pointer only. **Retention of ethics material** → `{RULES}\library\library-taxonomy.md` §3:
approval-letter originals with date ≥ 2023-11-10 only into `{lib_root}\_ethics\approvals\` (no ethics folder kept on the `_DataBase` side);
clinical protocol + ICF keep all there; any remaining `_DataBase\_lab\ethics` content moves to `.Del` (Bai moves disk).
`{lib_root}\_ethics\approvals` remains library SSOT for indexed approval-letter PDF.
