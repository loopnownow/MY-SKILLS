# 03_research / advanced / references — snapshot pointers

These were **snapshots** (facts that change with the world, not with the method). They left the
skill repo on 2026-12-11 so the skill keeps only `pointer + schema + as_of` and the data lives in
`{doc_root}`. This file is the only index; do not re-create the data inside the skill.

| Contents | New home | as_of | Refresh when |
|---|---|---|---|
| Grant index (doc inventory) | `{doc_grants}\_digests\grant-index-digest.md` | 2026-10-23 | a new application is archived |
| Grant outline by scheme | `{doc_grants}\_digests\grant-fulltext-skeleton.md` | 2026-10-23 | a funder changes its outline |
| Lab reference-range method | `{lib_root}\lab-ref-ranges\method-digest.md` | 2026-10-19 | RI policy / instrument changes |
| Lit bank rebuild method | `{lib_root}\lit-bank\method-digest.md` | 2026-10-23 | the bank is rebuilt |
| Paper card schema | `{lib_root}\lit-bank\papers-card-schema.md` | 2026-10-23 | the card schema changes |
| Scanner registry coverage | `{lib_root}\scanner-registry\method-digest.md` | 2026-10-17 | a scanner is added |
| Lit bank CSV header template | `03_research/base/lit-search/references/lit-bank-index.template.csv` | — | template, not a snapshot |

What stayed in the skill (do not move these out):

- the lab-reference-range **hard bans** → `02_data-processing/advanced/lab-ref-review.md`;
- the grant **Voice B chapter skeleton** and sentence bank → `03_research/advanced/intake.md`;
- the lit-bank **procedure** → `03_research/advanced/lit-bank.md`.

If a pointer resolves to nothing, report `unavailable` and ask the owner. Never invent the missing
values, and never copy snapshot content back into this repo.
