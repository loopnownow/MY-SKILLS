# Decline-experiment templates (我的使用习惯)

> Advanced layer — wording only. The decision gate and four-beat framework live
> in `07_response/base/revise/references/no-new-experiment.md`; this file is the
> phrase bank for the three most common "无法补实验" constraints. Use with the
> standing voice in `../response.md`; do not invent a fourth constraint phrasing
> without the owner.

## 使用前提

Only after the four-beat framework says the item is a decline (major/minor, not
blocking). Never reuse a template verbatim across two points — adapt the opener
and the substitute evidence to the actual point.

## A. 动物伦理批件周期 (animal ethics approval cycle)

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

要点：

- 锚到 claim 边界（"额外验证而非结论成立的必要条件"），不要只讲周期。
- 把 "therapeutic potential / translational promise" 降级为 "mechanistic basis warranting future in vivo validation"。
- 若批件号不便于公开，写 "our current ethics approval" 即可，不要编批件号。

## B. 原代细胞获取困难 (primary-cell acquisition)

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

要点：

- 兜底 = 多株细胞系一致性（给 N 和定位）。
- 显式限定 "based on N cell lines"。
- 若已有类器官/iPSC/离体组织，优先作为"折中证据"替代原代。

## C. 抗体特异性 (antibody specificity)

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

要点：

- 至少补全 catalog#/lot#/稀释比/种属反应性 + 分子量 + 正负对照。
- 能做的正交验证（IP-MS / ELISA / 多抗体一致）优先列，别先降级。
- 实在无法验证才降级定量结论，且限定到具体图/位置。

## 替代证据句骨架 (substitute-evidence stems)

- 文中已有未引用证据: "Although not highlighted in the original text, we did observe [X] in [Fig/Table]."
- 现有数据补分析: "From the existing dataset we additionally [re-analysed X]; this shows [结果], now reported in [location]." (3a, 归 ADD_RESULT/ACCEPT_ANALYSIS)
- 公共库/文献: "This is consistent with [独立研究/公共数据集], which reported [结果]."（真实引用，禁编）
- 文献机制保守: "The mechanism has been independently observed in [species/system] ([ref])."

## 降级动词 (claim-strength verbs)

Strong → moderate → associative: demonstrate/show/establish → indicate/suggest/support → are consistent with/may reflect/raise the possibility.
(Same scale as `07_response/base/tighten-response/references/tone-and-stance.md` §Claim-strength verbs — do not fork.)

## 关系

- 框架/决策闸/禁令: `07_response/base/revise/references/no-new-experiment.md`
- Voice SSOT + micro-habits: `../response.md`
- 开场语频率库: `bank-reply-skeletons.md`, `reply-cards.md`
