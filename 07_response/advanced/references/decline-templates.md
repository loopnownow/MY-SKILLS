# Decline-experiment templates (my usage habits)

> Advanced layer — wording only. The decision gate and four-beat framework live
> in `07_response/base/revise/references/no-new-experiment.md`; this file is the
> phrase bank for the three most common "无法补实验" constraints. Use with the
> standing voice in `../response.md`; do not invent a fourth constraint phrasing
> without the owner.

## Preconditions for use

Only after the four-beat framework says the item is a decline (major/minor, not
blocking). Never reuse a template verbatim across two points — adapt the opener
and the substitute evidence to the actual point.

## A. Animal ethics approval cycle

Use when the reviewer asks for in-vivo validation or a new animal model that the
current ethics approval does not cover.

```text
We agree that in vivo validation would strengthen the translational relevance
of [finding]. However, the requested experiment falls outside the scope of our
current ethics approval [批件号]; extending the protocol would require a new
(or amended) application and a review cycle that cannot be completed within
this revision window. Importantly, the central conclusion rests on [现有证据],
and the requested experiment is an additional mechanistic test rather than a
necessary condition for the claim. We have therefore revised [location] to
state that [降级后的句子], and we now note this as a limitation.
```

Key points:

- Anchor to the claim boundary ("额外验证而非结论成立的必要条件"); do not discuss only the cycle.
- Downgrade "therapeutic potential / translational promise" to "mechanistic basis warranting future in vivo validation".
- If the approval number cannot be made public, write "our current ethics approval"; do not invent an approval number.

## B. Primary-cell acquisition

Use when the reviewer asks to confirm in primary cells rather than cell lines.

```text
We agree that primary [细胞类型] would more faithfully recapitulate
[生理情境]. However, fresh primary [细胞] are scarce, survive/passage poorly
in vitro, and show substantial donor-to-donor variability; moreover, [特定组织]
samples are not readily accessible. The finding has been reproduced in [N] cell
lines ([Table/Fig]), which supports its generality. We have revised [location]
to state that the observation is based on [N] cell lines and to acknowledge
that confirmation in primary cells is warranted.
```

Key points:

- The fallback = consistency across multiple cell lines (give N and the locus).
- State "based on N cell lines" explicitly.
- If organoids / iPSC / ex vivo tissue are already available, prefer them as "折中证据" in place of primary cells.

## C. Antibody specificity

Use when the reviewer questions a WB/IF/IHC antibody (no KO control, cross-reactivity).

```text
We thank the reviewer for raising antibody specificity. The [靶点/修饰位点]
-specific antibody used ([catalog #, lot #, dilution, species reactivity]) is
currently the only commercially available reagent, and a validated knockout /
knockdown control for this target is not accessible to us. Specificity is
supported by [分子量 + 阳性/阴性对照 + 多表位/多厂家抗体一致性 + 正交方法如
IP-MS / ELISA — 列出已有项]. We have added these validation details to Methods
and, given the absence of a genetic control, have tempered our interpretation of
the band-based quantification in [location].
```

Key points:

- At minimum, complete catalog#/lot#/dilution/species reactivity + molecular weight + positive and negative controls.
- List the orthogonal validation you can do (IP-MS / ELISA / multi-antibody agreement) first; do not downgrade first.
- Downgrade the quantitative conclusion only when verification is truly impossible, and limit it to the specific figure/locus.

## Substitute-evidence stems

- Evidence already in the text but uncited: "Although not highlighted in the original text, we did observe [X] in [Fig/Table]."
- Additional analysis of existing data: "From the existing dataset we additionally [re-analysed X]; this shows [结果], now reported in [location]." (3a, maps to ADD_RESULT/ACCEPT_ANALYSIS)
- Public repository / literature: "This is consistent with [独立研究/公共数据集], which reported [结果]." (real citation; invention forbidden)
- Conservative literature mechanism: "The mechanism has been independently observed in [species/system] ([ref])."

## Claim-strength verbs

Strong → moderate → associative: demonstrate/show/establish → indicate/suggest/support → are consistent with/may reflect/raise the possibility.
(Same scale as `07_response/base/tighten-response/references/tone-and-stance.md` §Claim-strength verbs — do not fork.)

## Relations

- Framework / decision gate / bans: `07_response/base/revise/references/no-new-experiment.md`
- Voice SSOT + micro-habits: `../response.md`
- Opening-phrase frequency bank: `bank-reply-skeletons.md`, `reply-cards.md`
