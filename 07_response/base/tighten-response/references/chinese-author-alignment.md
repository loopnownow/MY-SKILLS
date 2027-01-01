# Chinese author alignment

Use this file when the user writes in Chinese, provides Chinese author notes, or asks for
`中文核对`, `中英对照`, `审稿意见回复`, `逐点回复`, `修回信`, `大修回复`, or `小修回复`.

## Default behavior

- Accept Chinese reviewer summaries, author notes, manuscript-change notes, and mixed Chinese-English inputs.
- Draft the final point-by-point reply in English unless the user explicitly asks for Chinese only. The point skeleton stays with `revise`.
- Keep a short `中文核对` section for unresolved author actions when it helps the author act.
- Translate the intended action, not the literal wording.
- Turn a vague Chinese note into the concrete evidence the reply still needs.
- Do not write a manuscript change as done when the Chinese note has not confirmed it.

## Common Chinese note conversions

| Chinese note | Problem | Better handling |
|---|---|---|
| `我们已经改了` | Too vague | Ask what changed, where it appears, and whether the revised text is available. Do not write the change as done yet. |
| `按审稿人意见修改` | No action mapping | Convert to `AUTHOR_INPUT_NEEDED` until the action and the location are known |
| `我们补了实验` | Missing evidence | Request the experiment name, conditions, replicate or sample details, result summary, and figure or table location |
| `我们补了分析` | Missing analysis detail | Request the analysis method, data source, key result, statistical output, and manuscript location |
| `这个问题不重要` | Defensive and unsupported | Reframe as a scope, evidence, or claim-boundary reason if that reason is scientifically justified |
| `由于时间原因没做` | High-risk excuse | Replace with a study-design or scope boundary only if that boundary is true. Otherwise flag the risk |
| `审稿人误解了` | Accusatory | Reframe as a manuscript clarity issue. Add a clarification only if the author confirms it |
| `详见正文` | Not traceable | Require a section, page, line, figure, table, or supplement |
| `我们认为足够了` | Unsupported sufficiency claim | Explain what evidence addresses the concern, or mark the remaining limitation |

## Chinese confirmation section

Use concise Chinese action notes:

```text
中文核对
- R1.1: 请补充验证分析的主要结果、样本量或数据集规模，以及 Fig. 5 对应的正文位置。
- R1.2: 请确认统计检验名称、重复单位、样本量和多重检验校正方法。
- R2.1: 目前不能声称已完成动物验证；建议改为范围说明 + Discussion limitation。
```

## Bilingual drafting pattern

When the user supplies Chinese notes:

1. Keep reviewer comments in the language supplied, unless asked to translate.
2. Build the tracker with English action labels.
3. Draft the reply in English, in the lab letter voice.
4. Add `中文核对` only for decisions, missing facts, and high-risk issues.

## Tone correction examples

Chinese author note:

```text
审稿人没有理解我们的方法。
```

Response stance:

```text
Thank you for the inquiry. The original Methods description did not make this distinction clear enough.
If the author confirms a Methods clarification, quote that sentence and name the location.
If it is not confirmed, mark it AUTHOR_INPUT_NEEDED.
```

Chinese author note:

```text
这个实验超出了我们的能力。
```

Response stance:

```text
Thank you for the suggestion. This experiment would provide an additional test of [claim]. It would require
[new cohort/system/longitudinal design], which is outside the scope of the present study.
If the author confirms a softened claim or a limitation sentence, quote it and name the location.
Otherwise mark that manuscript change AUTHOR_INPUT_NEEDED.
```
