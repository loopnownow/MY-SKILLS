# Bibliography library (`{lib_root}\_references\_lit-bank`)

`lit-bank\index.csv` is the single formal entry point for bibliography; this library stores no PDF. The authoritative pointers for the identity gate and the window details remain the lit-bank READMEs. Do not write bibliography rows, author identifiers, or ledger body text into the skill.

## Columns and layering

Columns: `doi, pmid, year, citation_nlm, result_conclusion, themes, layer, kind, edition, verified_at, source_project, group_authors, notes`.

`layer` is an index field, not a directory:

- `personal`: published English SCI from this group with a confirmed identity (all years, not registered again under `base`). Chinese-language journals do not enter that layer (record them one by one in the off-library leftover, and leave no row in the live index).
- `base`: external references that passed DOI verification (research-article publication year ≥ current year − 5; for guidelines / standards take the current version only, with `kind` + `edition` mandatory). A row in this layer must carry `verified_at` and a non-empty `result_conclusion`.

`themes`: the pipe `|` joins slugs already defined in `themes.md`; multiple tags are allowed and are not mutually exclusive. Tags organize retrieval only; they indicate no evidence level or quality. To add a tag, first add the slug and a one-line description in `themes.md`, then write it into the index. Undefined slugs are forbidden.

`notes` joins fixed tokens with `; ` (for example `identity=confirmed`, and the various `metadata=` / `content=`), and does not extend the field set. Intake for a second affiliation must carry an affiliation token that can be withdrawn as a whole batch.

A disposition or ledger excerpt inside a subdirectory is not a second bibliography SSOT. The short table for identity-pending items stays off-library and is not a library record.

## Procedure

1. New publications from this group are written as `layer=personal`: name + affiliation under that author's node + topic / associated authors form the evidence chain, and only `identity=confirmed` may enter the library. Assemble `citation_nlm` from public bibliographic sources; distil `result_conclusion` from the abstract; register a tag in `themes.md` before writing it; dedupe on the normalized `doi` (update the original row for the same DOI). A search hit alone is not identity confirmation.
2. Verified external references are written as `layer=base`: citations triggered from the project `ref\citation\` or judged pass by `verify-refs`. A guideline past its window or replaced by a new edition does not enter the library: move it to `{DEL}` and record the count in `{lib_root}\_library\MOVED-FROM.md`.
3. When drafting needs evidence from this group, search `layer=personal` first, then the external `base`.
4. `result_conclusion` is always written as `结果：…；结论：…；限制：…` (the limitation segment may be omitted; separate segments with a full-width semicolon). Never infer a conclusion from the title, never write a correlation as causation, and never paste an abstract paragraph.
5. A research article past its window (at QC, `kind=research` and year < current year −10) and a replaced guideline: move to `{DEL}`, never delete silently, and leave no archive folder in the library.
