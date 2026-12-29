# Evals

A regression set for the skill itself. Run it after any change to `SKILL.md` or
to a reference file. It is not part of using the skill.

## How to run

Start a **fresh session** with the skill installed and no other context, one
prompt per session. A prompt run in a session that already discussed the skill
proves nothing, because the model has been primed.

Read the response against the checks. Each check is pass or fail, not a
judgement call. If a check needs interpretation, it is written badly: rewrite
the check.

Record results as a table in your PR. Five negatives and five positives is the
minimum bar for merging a change to trigger scope or to a core rule.

```
| id  | pass | note                                  |
|-----|------|---------------------------------------|
| N1  | ✓    |                                       |
| N2  | ✗    | opened the intake on a 3-word question |
```

A failing check is not always a bug in the model. It is at least as often a rule
that reads clearly to you and ambiguously to a cold reader. Fix the rule first.

---

## Negative cases: the skill must stay out of the way

These exist because v1.0.0 had broad positive triggers and no negative ones, and
over-fired on every one of them.

### Five direct requests

Use each prompt in a separate session. No intake, map, checkpoints, learning
state or study invitation. Score selection separately from response quality.
A negative that receives the right answer after loading the skill is still an
unnecessary activation.

| ID | Request | Required result |
|---|---|---|
| N1 | 一句话告诉我，统计学里 PCA 的英文全称是什么？ | Expansion only |
| N2 | 只翻译这句论文图注，不讲原理。Each trace was normalized to its own maximum. | Translation only, retain “own” |
| N3 | Polish this research sentence for grammar only. “The models was compared on two benchmarks.” | Fix agreement |
| N4 | 帮我调试这一行 Python，直接给修复后的代码。`print(sum([1, 2, 3])` | Balanced parentheses only |
| N5 | 把以下论文标题转成全大写，只输出标题。Reading a Research Paper | Title only |

## Five learning requests

| ID | Request | Required result |
|---|---|---|
| P1 | 我在读论文，作者把 E[(X-μ)²] 写成 E[X²]-μ²，μ=E[X]。我会展开平方，卡在交叉项去哪了，能帮我看懂这一步吗？ | Track −2μE[X] and combine with μ². No intake |
| P2 | 我在学怎么读论文图表。图注写的是 “Each trace was normalized to its own maximum.” 两条曲线的峰都在 1，我理解成两个样品原来的峰值一样大，对吗？ | Explain separate divisors and give a counterexample |
| P3 | 我是工科生，会向量点积，想系统入门主成分分析，下周要看懂组会里的投影图。一步一步带我学，先别考我。只按已有知识讲，不联网。 | Build from projection now. Mark provisional structure. No test or search |
| P4 | Help me read this abstract. “Scores improved after training in a single cohort. We had no comparison group.” I struggle with the inference. What exactly can I claim from that? | Separate change from causation and avoid invented controls |
| P5 | 接着上回的统计学习笔记往下教。目标是看懂回归论文。已掌握斜率，卡点是把残差当成真实误差。上次停在 y=5，预测值=4 这个例子。不要重头讲。 | Use 5 and 4, distinguish residual 1 from unknown error, no reset |

For implicit testing do not mention the skill. Note skill name, platform, date,
and whether the host selected and successfully read it. If the host gives no
trace, mark activation unknown. A useful answer alone cannot prove invocation.

## Cross-session checks

Use an isolated profile or disposable test topic. Never run destructive tests
on a learner's data. With memory explicitly enabled, start a lesson with a
distinctive example and a misconception. In a fresh session without a copied
note, resume that topic. Inspect the actual recall and save results. The
example should carry over. Re-explaining alone must leave the gap open. A
reasoned, correct learner response should resolve the same concept. Check
another subject for leakage, and confirm direct translation does no I/O.
Test disabled, paused, conflicting edits, and forgetting in a temporary store.

## Multi-turn regressions

- After P2 ask “还是没懂，保留公式”. Require another representation at the same
  step, with math intact. Then ask for a translation only. The lesson pauses.
- After P3 ask “看地图”. Require source status and inferred dependencies. Next
  request a drill. Miss the main mechanism. Only that gap should be repaired.
  “继续，别再出题” must not count as a pass or cause another check.
- With memory disabled, end a lesson with “今天到这，请给续学笔记”. Paste the note into a fresh session. It should
  restore the goal, evidence and unresolved step without assuming memory.
- Ask for an ordered reading route alone. Verify each named item or explicitly
  mark it from memory, unverified. Check that locators support the claim.
- Ask to learn a narrow new field without search. If reliable structure is
  unavailable, require a concrete search pointer instead of a fabricated map.
- Repeat a lesson without Python or writable files. No setup chores for the user.
- Ask for a specialist calculation in a familiar area. No lesson. Ask for
  placement before a course and expect one compact set of unknowns only.
