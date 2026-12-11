---
name: no-new-experiment
description: >
  Framework for the "现有数据不可补 → 需新实验 → 说服不补" decline path.
  Decision gate, four-beat structure, substitution-evidence priority, hard bans.
  Wording/templates live in advanced, not here.
owner: "07_response/base/revise/MODULE.md"
---

# No-new-experiment (persuade against the new experiment · framework)

Applies only to `SUPPLEMENT` → **3b new-experiment** items that the author
cannot or should not do this round. Re-analysis from existing data (3a) is a
different path (`ADD_RESULT` / `ACCEPT_ANALYSIS`) and does not use this file.

## Step 0 — Decision gate (before any decline wording)

| Severity of the item | Path |
|---|---|
| blocking (central claim depends on it) | Decline framing is **not** credible. Downgrade the claim / author decision / resubmission assessment. Do not use four-beat persuasion on a load-bearing experiment. |
| major / minor (nice-to-have) | Enter the four-beat decline path below. |

## Step 1 — Split 3a vs 3b (decision checklist)

Confirm the work is truly 3b before declining. Ask: does the data we already
hold answer it?

1. Data dictionary: is the variable / a derivable measurement already recorded?
2. Is it a re-run (subgroup / sensitivity / calibration / time-split / re-test) rather than new collection?
3. Is there an unshown raw figure / table / result to add?
4. Does it need a new sample type (animal / primary cells / independent cohort / prospective follow-up)? → 3b.
5. Is the secondary analysis inside the existing ethics approval? (out-of-scope re-analysis also needs approval, but usually faster than new collection)

3a → `ADD_RESULT` / `ACCEPT_ANALYSIS`. 3b → continue.

## Step 2 — Four-beat structure (what to do; wording stays in advanced)

| Beat | Do | Never |
|---|---|---|
| 1 Acknowledge value | Acknowledge the requested test would add a more direct test of the claim | Skip the acknowledgment and argue immediately |
| 2 Technical / ethics boundary | State the specific scientific / regulatory boundary (animal ethics cycle, primary-cell availability, antibody specificity, …) | Lead with time / money / effort / convenience |
| 3 Substitute evidence | Offer what we already have or can do, in priority order (below) | Claim "in progress" or fabricate |
| 4 Downgrade + limitation | Downgrade the claim verb and add a limitation; quote the new limitation verbatim in the letter | Leave the claim at its original strength |

## Step 3 — Substitution-evidence priority (highest first)

1. In-vivo / ex-vivo / tissue evidence already in the paper but uncited for this point
2. Re-analysis possible from existing samples (→ this is actually 3a; use it before declining)
3. Public datasets / published cohorts / literature (real citations only)
4. Organoid / iPSC-derived / ex-vivo tissue as an in-vivo↔in-vitro bridge (only if ethics already covers it)
5. Literature showing the mechanism is independently conserved

## Step 4 — Hard bans

- ❌ time / funding / effort / convenience as the **primary** reason (may appear only as a secondary clause)
- ❌ invented "in progress" / "completed" experiments, or "we will add…" for future work (future work only via `future_work_only`)
- ❌ "reviewer misunderstood" / "already stated in the manuscript"
- ❌ declining without a softened claim + a verbatim limitation in the letter
- ✅ every decline ends in a binary: feasible partial evidence + full citation, **or** a limitation paragraph quoted in the letter

## Pointers

- Wording for the three common constraints: `07_response/advanced/references/decline-templates.md`.
- Out-of-scope / factual-error / conflicting-reviewer cases: `07_response/base/tighten-response/references/difficult-cases.md`.
- Soft-refusal voice beats: `07_response/advanced/response.md` §5.
