# Fine id → review / polish recipe (lab)

**Owner:** `00_orchestrator` (session fine-id pick). Word delivery rules SSOT:
Standing policy: `00_orchestrator/references/ownership-contract.md` + `06_review/base/peer-review/references/comment-delivery.md` §0.
Review voice / prefixes: `06_review/base/peer-review/references/comment-delivery.md` §0.

## Trigger patterns (user)

Typical one-liner (Chinese):

```text
Use my skills, fine id <pack>, review/polish <path>.docx
```

Pack aliases seen in lab traffic: resolve user synonyms to registry fine ids via `00_orchestrator/registry.yaml`. Do not invent ids.

## Default chain

1. **00** — intent: review and/or polish on a `.docx`.
2. **00** — session fine-id pick: attach **only** the named pack fine ids; record `session_picked_fine_ids`. Do not auto-load all `LIVE`.
3. **06** — review / pre-review annotations (Lee). Comment author field is the executing seat's display name (`Lee` when 06 annotates). Source tags per `06_review/base/peer-review/references/comment-delivery.md` §0 — **no default-only `[advanced]` when a fine id supplied the finding**.
4. **05** — polish / Track Changes (Aitee) after user agrees on undecidable items.
5. Deliver: Track Changes on the original docx + comments; intermediate QC → project `ref\`.
6. When polish or revision follows reviewer comments or annotation comments, body edits use Track Changes. A point that cannot be changed stays an unresolved comment with the suggested revised wording. See `06_review/base/word-edit.md` Revisions.

## Plan-first

If the user asks for plan / proposal / do after agree: stop after the plan card; wait for explicit agree (e.g. `agree` / `1-4agree` / `agree-all`).

## Isolation

When the user asks for multiple independent reviewers (e.g. Nature Reviewer 1/2/3): run each in an **isolated** context; do not leak wording across reviewers.
