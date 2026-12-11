---
name: "harvest"
routable: false
status: internal-harvest-body
domain: "00_orchestrator"
description: "Harvest how-to extraction: authorization gate, H1-H4 triage, three buckets, evidence, intake QC, destination routing. Absorb into skills or the library first, then move the round folder (抽完即搬)."
owner: "00_orchestrator/harvest/SKILL.md"
---

# harvest

Turn an authorized source into **how-to drafts**, route each draft to its one authority home, and stop there.
This body owns the harvest procedure only. Rules, the skill tree, `{doc_root}` and `_DataBase` each keep their own
SSOT (`{RULES}`, `{SKILLS}`, `{doc_root}`, `_DataBase`); harvest is not their steward.

- `extract ≠ promote`: extraction writes drafts only. Only the owner saying 「进skills」 may change live skills, and only 「进库」 or 「放 _Library」 may write durable entries into `{doc_root}`.
- `抽完即搬`: absorb into skills or `{doc_root}` first, then move the round working folder from `{DEL}\harvest-park\rounds\<round>\` to `{DEL}\harvested\rounds\<round>\`, and record the left date and harvested path on the ledger row. Extraction and intake QC alone are not enough to move the folder. 待定 stays in the live harvest-park until a destination is assigned and absorbed. Harvest still does not empty `{DEL}`, and does not move, rename, delete, or ingest any other tree (project closeout stays in `{RULES}\zones\zone-projects.md`).
- 00 keeps scheduling, routing, gates and the round review; this body holds the extraction how-to and the
  intake gates.

## 1 Run gate (before opening any source)

| Gate | Pass condition |
|---|---|
| Same-turn authorization | the owner named this round, this source, and this track set in the current turn |
| Source in scope | standing focuses: `{DEL}`, `{lib_root}` (schema, taxonomy, and fill-or-inventory how-to only; skip data bodies), `_DataBase\Family` (family contracts, QC/how-to, readmes, schema notes, and reusable scripts; not only `_PHI` / `__zip` / leaf readme). Also a named project or archived tree, or downloads folder. Each source must be named. Still exclude identity DBs, dict rows, measured values, and PHI |
| Not other closeout | no byte move, rename, delete, or warehouse ingest except the post-absorb 抽完即搬 of this round folder |
| No PHI / PII | no patient identifiers, identifiable images, ethics annexes, or unpublished grant / manuscript bodies. Author **A** comments and tracked changes may be harvested (marks only). Bot-named marks are not owner harvest. The owner confirmed previously processed **A** marks are the owner. Do not newly write **Adm**. Do not rewrite existing `w:author` values |

`archived` is read-only by default: extracting from the cold store also needs the same-turn name. A lifecycle
stage never triggers harvest by itself. Source and stage authority: `{RULES}\zones\zone-projects.md`
「工作区关系：阶段 · 分流 · harvest · 冷库」.

## 2 Triage before extracting (H1-H4)

Owner rule: `{RULES}\zones\zone-docs.md` §1 (H1–H4). Classify the batch first; only H1 reaches extraction.

| Class | Test | Action |
|---|---|---|
| H1 reusable how-to | procedure, criterion, decision reason, trap, verification method, checklist or report shape | harvest (three buckets) |
| H2 no harvest | data tables, raw files, PHI-adjacent files, third-party source trees, build output, browser or probe profiles, single-use one-off patches, logs | never queued; move to `harvested` after the three checks |
| H3 live dependency | an active script or doc depends on the path | fix code or pointer first, then move |
| H4 project leftovers | one project's in-progress or closeout files | `_by-project/<slug>/` |

Repeatedly used, functionally similar one-off scripts are harvest objects (H1): extract the reusable procedure, interface and traps, and propose them to MY-CODES. Do not class them as H2 just because they were written or filed as one-offs. A truly single-use patch remains H2.

Reusable how-to with no live fine id and no ready destination class is parked as 待定, not classed H2 and discarded. A 2026-11-13 follow-up
round treated no-fine-id as H2 (wrong). Do not invent a fine id (including a `vocab` id) to force a home.
Glossary entries that were previously parked as 待定 for lack of a `vocab` fine id now dest to the live `{doc_root}\glossary` folder. Writing still needs 「进库」 or 「放 _Library」.

## 3 Tracks

Harvest organization is not fine-id-only. A draft sits on a **track** that is one of:

| Track | What it is |
|---|---|
| Live fine id | one of the current fine ids (`fine_id_count_canonical` in `{SKILLS}\00_orchestrator\registry.yaml`). Never invent a fine id. |
| Destination class | a rules / library-folder / codes class. Live `{doc_root}` folders are listed below. These go to `{RULES}`, `{doc_root}`, or `{CODES}` by destination; they do not have to be forced into a fine id first. |
| 待定 | reusable how-to that has no live fine id and no ready destination class. Park it as 待定 (it stays in the live harvest-park until a destination is assigned and absorbed). This is not H2 and must not be discarded for lack of a fine id. |

Live `{doc_root}` destination folders (do not invent a fine id to match them):

| Folder | Role as a harvest destination |
|---|---|
| `ethics` | durable ethics entries (for example approved filings) |
| `glossary` | durable glossary / writing-corpus entries |
| `authors` | author roster at `{lib_root}\authors\authors.xlsx` (title-page English name, affiliation, address; includes the former graduate roster) |
| `journals` | journal pool and submission priors |
| `lab-ref-ranges` | laboratory reference ranges |
| `lit-bank` | bibliographic bank |
| `references` | full-text reference store |
| `scanner-registry` | scanner registry |
| `templates` | blank ethics / SCI skeletons, checklists, gold samples, brand |
| `test` | QC rules and checks only; not a drop for general extracts |
| `harvest` | ledger and standard only (`LEDGER.tsv`, `HARVEST-STANDARD.md`); not a drop for extracts |

A draft may go to both a fine id (the method) and a library folder (the durable entry). Writing into `{doc_root}` or live skills still requires the owner to say 「进库」 / 「放 _Library」 or 「进skills」.

When an authorized harvest round includes a manuscript title page, upsert author fields (Chinese name, English name, affiliation, address (province/city/country/postcode), plus the email and ORCID on the title page) into `{lib_root}\authors\authors.xlsx` sheet `authors`. Match on name, or the English name if there is no Chinese name. Do not overwrite a non-empty cell with a blank; if two non-empty values conflict, keep the existing cell and report it to the owner. Do not write account, password or ID number. Do not put roster rows into skills or rules. Do not backfill historical manuscripts unless the owner names those sources. This upsert is the standing absorb for destination class `authors` once the harvest round and source are named; it does not write manuscript body into the library or into skills.

One source may feed many tracks: split by track, never paste the whole text into every track. Cross-cutting
house rules that belong to a fine-id seat go to that seat's `advanced/`; pure policy goes to `{RULES}`.
Never invent a track name that looks like a new fine id. One 2026-11-10 round used non-existent fine-id
lanes in five of six sections and was fully reworked.

## 4 Three buckets

Per claimed track (a live fine id, a destination class, or 待定), extract exactly three buckets
(definitions: `HARVEST-STANDARD.md` §7.1):

| Bucket | What goes in |
|---|---|
| bank elements | reusable facts, schemas, field lists, enums, named constraints, short quotable patterns |
| process | ordered how-to: gates, checklists, rebuild order, inputs to outputs, path pointers |
| cautions | hard bans, failure modes, PHI and ethics walls, look-alike traps |

A sentence that fits no bucket for a claimed track is dropped, or parked as owner-triage notes. Do not open a
fourth bucket. Reusable how-to with no live fine id is not dropped for that reason: it stays 待定 and still
gets three buckets.

## 5 Evidence

- Every round carries `evidence/` next to the body. A number or claim in a draft must be recomputable from that
  round's evidence (aggregate, delta, moves plan, gate log).
- Evidence types: user correction / failed rework / successful case / AI hypothesis. Success cases default into the bank; corrections and
  rework become candidates; AI hypotheses are recorded and never auto-promote.
- Word comments and Track Changes by author **A** are the owner's marks and first-class harvest sources (user correction / successful case). Extract the marks only, never the full manuscript body. Do not harvest bot-named comments or Track Changes (`Aitor`, `Bai`, `Loopnow`, `Aitee`, `Victor`, `Lee`, `DSH`, `Cline`) as owner corrections. Do not newly write **Adm**. Do not rewrite existing `w:author` values.
- LLM-sourced lanes mark `evidence_type: AI hypothesis` and `ownership: Cap`, keep only what the rule is and when it breaks,
  and never invent numbers, cutoffs, citations or DOIs. Figure-derived lanes record layout parameters and criteria
  only, never the image, and cite the source DOI.
- Minimal candidate fields: evidence type / ownership (R, S, Reg, Cap, Bank) / strength (qualitative, not a score) /
  disposition / one-sentence summary. No scoring system, no leaderboard.

## 6 Intake gates (round QC)

Run these before handing the round to 00 for review:

1. Authorization recorded in the round index (who, when, source, tracks).
2. Do not move the round folder to `harvested` at intake QC. 抽完即搬 is permitted only after the authorized absorb into skills or `{doc_root}` (or an approved rules / codes destination) is done. 待定 stays in the live harvest-park until a destination is assigned and absorbed. The run must not empty `{DEL}` or move any other tree.
3. PHI / PII free: drafts and round files carry no patient identifiers, ethics material, or unpublished bodies.
4. Three buckets present for every claimed track (fine id, destination-class, or 待定).
5. Evidence recomputable from `evidence/`.
6. Destination assigned for every draft: rules / skills / library-level criterion / discard. Unknown stays `待定`
   and the round keeps it.

Fail any gate: return the round to extraction. 00 reviews only rounds that pass all six, and 00 still decides the
route and the close. Nothing is absorbed before that review.

## 7 Destinations

| Draft is | Destination | Gate |
|---|---|---|
| a cross-skill rule, a gate, or a hard contract | `{RULES}`, by PR | owner approves the PR; this skill only proposes |
| a reusable method for one fine id | `{SKILLS}`, as a thin digest or `bank-*.md` (the same draft may also dest to a library folder) | owner says 「进skills」, then a PR |
| a durable library entry, or a library-shape / database criterion | the matching live `{doc_root}` folder in §3 (not `harvest\`); `{doc_root}\STRUCTURE.md` or `_DataBase` (root note, `_PHI` readme) when it is a shape or criterion | owner says 「进库」 or 「放 _Library」; `test\` takes QC rules and checks only |
| a data body | its own SSOT | never into harvest, skills, or rules |
| nothing reusable | discard; remaining bytes go to `harvested` | three checks, then `MOVED.tsv` |

`by-fine-id` notes belong only under `{DEL}` (`{RULES}\zones\zone-docs.md` §3). Do not treat
`harvest\rounds` + `by-fine-id` as a live SSOT under `{doc_root}`.

Deposit by type (still propose-only; live `{SKILLS}` needs 「进skills」, live `{RULES}` needs a PR):

- Runnable, reusable scripts → `{CODES}\tools\<group>\` (script plus that group's README). A one-off
  script stays out of the code repo: record its SHA and move it to `{DEL}` unless it has already been reused
  and is functionally similar (then it is H1, same as `{RULES}\zones\zone-docs.md` §1).
- Cross-skill hard contracts, gates, aliases, or disk policy → `{RULES}`.
- Process how-to, criteria, and traps → `{SKILLS}`.

Decision order: if it can run, it goes to the code repo; if not, and it is a cross-skill hard constraint, it
goes to rules; otherwise it goes to skills. Do not copy tool variants: differences go through a CLI or the
`[tools]` section of `settings.ini`; keep one implementation per function.

## 8 Round shape, and leaving the floor

Round working directories live under `{DEL}`, not under `{doc_root}\harvest\`:

```text
{DEL}\harvest-park\rounds\<YYYYMMDD><letter>-<slug>\
  HARVEST-*.md      three-bucket body
  INDEX.md          source, coverage, routing, authorization
  MANIFEST.tsv      per-item sha256 and decision
  evidence\         recomputable proof and gate logs
  tools\            optional reusable scan and triage scripts
```

The collection standard stays at `{doc_root}\harvest\HARVEST-STANDARD.md`. The durable ledger is
`{doc_root}\harvest\LEDGER.tsv` (one row per round). Do not create `{doc_root}\harvest\rounds\` or
`{doc_root}\harvest\<lane>\` as a live working layer.

No mirrored source tree and no snapshot: the body points at the source with `MANIFEST.tsv` relative paths.
An H3 batch that a live report, handoff, or rule still cites by literal path is not moved; `MANIFEST.tsv`
records `keep_due_to`. A batch already promoted is not harvested again: add a ledger row and an
「已 promote」destination only.

After the authorized absorb is done (owner 「进skills」 or 「进库」 / 「放 _Library」, or an approved rules / codes destination), move the working directory from `{DEL}\harvest-park\rounds\<round>\` to
`{DEL}\harvested\rounds\<round>\` (抽完即搬). Extraction and intake QC alone are not enough to move the folder. 待定 stays in the live harvest-park until a destination is assigned and absorbed. Record the left date and the harvested path on the ledger row at that time.
Promoting a round still updates `{doc_root}\harvest\LEDGER.tsv` and the destinations, and still waits for the
owner to say 「进skills」 or 「进库」 / 「放 _Library」, or to approve a rules / codes destination. After that absorb is done, then 抽完即搬. Promote does not itself move other trees,
and must not empty `{DEL}`. Items already in `{DEL}\harvested` that were not absorbed into skills or `{doc_root}` should still be absorbed (H1 how-to only). Do not treat `_keep-do-not-purge` as a harvest drop, and do not auto-ingest H2, PHI, data tables, pictures, or database dumps. The ledger row records round / date / source / tracks / promote PR / left date /
`{DEL}` path / owner wording / retro. Put the recomputable evidence summary in the PR description when promoting.
After the content has entered rules, skills, or `{doc_root}`, the owner may delete these round directories.

PHI / PII, name lists, image binaries, HIS scrape scripts, and unpublished full texts are H2: leave a
decision row in `MANIFEST.tsv`, do not extract them.

The machine gate for this layout is `{doc_root}\test\structure_check.py` S29 (`harvest-rounds`).
S29 is aligned with this `{DEL}` working-directory policy: a `{doc_root}\harvest\rounds\` live floor is
not required, and is a FAIL if it returns. The checker is read-only and does not move bytes.

## 9 Self-evolution (owner habits and round QC)

- **Owner wording**: one ledger row per owner correction that changes harvest behaviour (date, owner wording,
  affected rule, round). Repeated wording becomes a proposal; a single event does not.
- **Round retro**: the `retro` column of the round's `{doc_root}\harvest\LEDGER.tsv` row is filled when the
  round is promoted or judged (gap, over-abstraction, wrong track, QC miss, candidate for a machine check),
  even if the folder is still on the harvest-park floor. A retro is written for the next owner reading the
  ledger, not for the current round.
- **QC feeding back**: a miss that a script can decide becomes a gate in `{doc_root}\test\structure_check.py` plus a
  `**SNN**` row in `{doc_root}\test\QC-REQUIREMENTS.md` with the incident it prevents; a miss that needs judgement stays a manual
  gate. First instance: S29 `harvest-rounds`, 2026-11-14, prevents promoted rounds and dead round pointers from
  coming back into the live floor.
- Propose at most one core behaviour change per PR; answer the four regression questions from `skills.md` §3 and
  record the change in the version row below.

## 10 Anti-regression (learned failures)

1. `sources\` is a durable park, not an empty folder: `{doc_lab_ste}`, `{doc_grants}`, `{doc_ethics}` still
   point into it. Never delete the folder; re-point the aliases before any move.
2. Round directories are not a live SSOT under `{doc_root}\harvest`; see §8.
3. Never invent a track or a fine id.
4. Never harvest a data body, full manuscript or grant text, or PHI. Author **A** comments and tracked changes are marks, not the body. Bot-named marks are not owner harvest. Do not newly write **Adm**. Do not rewrite existing `w:author` values.
5. Never present an LLM hypothesis as lab practice.
6. No mirror snapshots, no second evolution log, no fifth knowledge base.
7. A round with no `evidence/` is not a finished round.
8. 待定 is not H2: reusable how-to with no live fine id and no ready destination class is parked as 待定, not discarded. Do not invent a fine id to force a home. Glossary now dests to `{doc_root}\glossary`.
9. Absorb into skills or `{doc_root}` first, then move the round folder to `{DEL}\harvested\rounds\` (抽完即搬). Extraction and intake QC alone are not enough. 待定 stays in harvest-park until dest and absorb. Promote updates the ledger and destinations and still needs 「进skills」 or 「进库」. Do not empty `{DEL}` or invent closeout of other trees.

## 11 Pointers

- Collection standard (disk SSOT): `HARVEST-STANDARD.md` under `{doc_skill_harvest}`.
- Thin fine-id track card: `00_orchestrator/references/text-harvest-by-fine-id.md` (notes only; the files themselves land in `{DEL}`). Other tracks follow §3.
- Rules gate: `{RULES}\core\skills.md` §3 and `{RULES}\zones\zone-docs.md` §3; source and stage authority: `{RULES}\zones\zone-projects.md` 「工作区关系：阶段 · 分流 · harvest · 冷库」.
- Library-shape gates: `{doc_root}\test\structure_check.py` with `{doc_root}\test\QC-REQUIREMENTS.md`; database
  criteria: `{doc_root}\test\DB-QC-STANDARD.md`. Durable ledger: `{doc_root}\harvest\LEDGER.tsv`. S29
  (`harvest-rounds`) is aligned with the `{DEL}` working-directory policy in §8.
- Task flow scheduling and the round review: 00 (`00_orchestrator/SKILL.md` §3). This body does not schedule.

## 12 Zone cleanup how-to (desktop leftovers and archived `ref\tmp`)

These are cleanup methods, not a reason to empty `{DEL}`, and not a substitute for 「进库」 / 「放 _Library」.

### Desktop and Downloads leftovers

1. First confirm a copy already exists on the library or project side (`ref\tmp` or a live draft) and that the sha256 matches.
2. Then copy the Desktop or Downloads leftover into `{DEL}\_by-function\<batch>\` and write a batch README ledger (date in CST, source, dest, bytes, sha256, keep copy, reason).
3. Only after that confirmation, remove the leftover from Desktop or Downloads (this is not a deletion of `{DEL}`).
4. Leave `desktop.ini`, a Downloads `备忘录` folder, and unmatched or unverified files in place.
5. An ethics scan whose compact file is already in `{lib_root}\ethics\approvals\` is a leftover only: do not ingest it again as a new approval. If a distinct scan file must be kept in the library, use a distinguishing `-scan` suffix and do not overwrite the existing compact file. A grant-application leftover already filed under `{RAW}\_grants\<year>\` is likewise a leftover only.
6. Do not empty `{DEL}`.

### Archived project `ref\tmp`

1. Confirm the project is already under `archived\`, not a live stage (`drafting` / `pre-submit` / `reviewing` / `accepted`).
2. Move only that project's `ref\tmp` leftovers. Do not touch live-stage `ref\tmp`.
3. Keep relative paths, verify sha256, and record the batch in `MOVED.tsv` (and the summary table if one is being appended).
4. Leave an empty `ref\tmp` container in the archived tree; do not delete the project structure.
5. Move, do not delete. Do not treat `_keep-do-not-purge` as a harvest drop, and do not empty `{DEL}`.

## Version

- 1.0 (2026-11-14, t20261114a): first body, split out of the «Harvest task flow» section of
  `00_orchestrator/references/skill-evolution.md`; 00 keeps scheduling, gates and the round review and points here.
- 1.1 (2026-11-14, t20261114c): round shape and exit consistency become the machine gate S29 in
  `{doc_root}\test\structure_check.py`; the round retro is the `rounds\LEDGER.tsv` retro column; QC misses that a
  script can decide become gates, judgement misses stay manual.
- 1.2 (2026-11-15, t2073u): author **A** Word comments and tracked changes are the owner's marks and first-class harvest sources; extract marks only, never the full body.
- 1.3 (2026-11-19, t155u): the owner's Word author mark is **Adm**, not **A** (corrects 1.2 / t2073u); harvest Adm revisions and comments (marks only). Helper comments/TC remain author **A**.
- 1.4 (2026-11-19, t2154u): repeatedly used, functionally similar one-off scripts are harvest objects (H1); single-use patches remain H2.
- 1.5: round working directories move to `{DEL}`; `harvest\rounds` + `by-fine-id` is not a live SSOT under `{doc_root}`; three-way deposit to skills / rules / code; after promote, the owner may delete the round folder.
- 1.6 (2026-11-29, t2378u): tracks are a live fine id, a destination class, or 待定 (not fine-id-only). 待定 is not H2. Family extract scope includes contracts, QC/how-to, readmes, schema notes, and reusable scripts (still no identity DBs, dict rows, measured values, or PHI). Promote updates the ledger and destinations; moving the round folder is closeout and waits for the owner. Script deposit is `tools\<group>\`. Ledger path is `{doc_root}\harvest\LEDGER.tsv`.
- 1.7 (2026-11-30, t2445u): corrects 1.3 / t155u. First-class owner harvest going forward is author **A**, plus historical **Adm**. Helper comments and Track Changes use the executing seat's display name (`Aitor`, `Bai`, `Loopnow`, `Aitee`, `Victor`, `Lee`); local DeepSeek / Cline use `DSH` / `Cline`; do not harvest those as owner corrections, and do not write **Adm** on new edits. Files written under the old convention (before t2445u) may still store helper marks as **A**; do not rewrite existing `w:author` values, and do not blindly treat every historical **A** as the owner — review those cases.
- 1.8 (2026-12-01, t2479u): owner harvest mark is **A** only. Drop live **Adm** harvest wording; do not newly write **Adm**; do not rewrite existing `w:author` values. The owner confirmed previously processed **A** marks are the owner, so the 1.7 helper-trace caveat is withdrawn. 抽完即搬: after extraction is complete, move the round folder to `{DEL}\harvested\rounds\`; this overrides 1.6 “promote ≠ closeout / do not auto-move the folder”. Promote still updates the ledger and destinations only, and still needs 「进skills」. Do not empty `{DEL}` or move other trees.
- 1.9 (2026-12-01, t2487u): destination classes align with live `{doc_root}` folders (ethics, glossary, graduate, journals, lab-ref-ranges, lit-bank, references, scanner-registry, templates). `test` takes QC rules and checks only; `harvest` is ledger and standard only, not an extract drop. Do not invent a fine id. Glossary may dest to `glossary` (no `vocab` fine id). A draft may go to both a fine id and a library folder. Writing still needs 「进skills」 or 「进库」 / 「放 _Library」. 抽完即搬 is refined: absorb first, then move the round folder; this overrides 1.8 “move after extraction and intake QC”. 待定 stays in harvest-park until dest and absorb. Items already in `{DEL}\harvested` that were not absorbed should still be absorbed (no auto-ingest of H2 / PHI / data tables / pictures / database dumps; `_keep-do-not-purge` is not a harvest drop). Do not empty `{DEL}` or move other trees.
- 1.10 (2026-12-03, t2681u): add zone cleanup how-to for Desktop/Downloads leftovers (confirm sha256, copy-then-remove, ethics/grant leftovers are not new library intake) and for archived-project `ref\tmp` only (do not touch live-stage tmp; do not empty `{DEL}`).
- 1.11 (2026-12-05, t2724u): destination class `graduate` is retired. Live folder is `authors` (`{lib_root}\authors\authors.xlsx`, sheet `authors`). Harvest of a named manuscript title page upserts English name, affiliation, and address (plus email/ORCID when present on the title page). Match on name, or the English name if there is no Chinese name; do not overwrite non-empty cells with blanks; conflicts keep the existing value and are reported to the owner. Do not backfill unnamed historical manuscripts. Do not write account/password/ID number or roster rows into skills or rules.
