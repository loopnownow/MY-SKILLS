# Lab-STE (lab controlled language)

A spec written for people, plus a configurable word list. It is not the text of ASD-STE100, and it does not enter the skill Gate. Current version 0.2.1.

| File | Description |
|---|---|
| [Lab-STE-SPEC.md](Lab-STE-SPEC.md) | rule body v0.2.1 |
| [spec.html](spec.html) | single-file web version of the spec: process diagram, rule tables, threshold tables (generated from the spec and the config) |
| [config.yaml](config.yaml) | thresholds, profiles, comment style (all with comments) |
| [approved-en.tsv](approved-en.tsv) | approved English dictionary, 948 lemmas / 1089 entries (general words, no specialty English) |
| [approved-en.lemmas.txt](approved-en.lemmas.txt) | lemma list |
| [term-lock-default.tsv](term-lock-default.tsv) | default lock template for domain-general words |
| [lexicons/](lexicons/) | de-AI / nominalization / hedges / four-character idioms |
| [tools/check_spec_examples.py](tools/check_spec_examples.py) | check that every English positive example in the spec is in the dictionary or a lock table |
| [tools/build_spec_html.py](tools/build_spec_html.py) | regenerate spec.html from the spec and the config |
| [CHANGELOG.md](CHANGELOG.md) | version record |

Specialty terms (IVIM, AUC, disease names, and others) go into each project's term lock table, not into the approved dictionary.
Domain-general nouns (patient, feature, slice, reader, and others) go into `term-lock-default.tsv`.

After changing the dictionary or the config:

```
python tools/check_spec_examples.py
python tools/build_spec_html.py
```
