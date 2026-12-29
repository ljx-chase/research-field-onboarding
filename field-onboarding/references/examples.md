# Examples

## Repair a reading error

> 两条光谱的峰都在 1，所以两个样品一样亮？图注是 “Each trace was normalized to its own maximum.”

图上两个峰确实都是 1。关键在于每条曲线都除以**自己的**最大值。假设原始峰高是 20 和 100，图上就是 20/20 和 100/100。换成同一个分母 100，两条峰才会分别显示为 0.2 和 1。要比较原始强度，需要看相同测量条件下的原始数据或找回各自的归一化系数。

> 我还是不明白，那图上还有什么能比较？

同一条曲线中，如果某点是 0.6，它的强度就是自身峰值的 60%。在横轴和基线处理可比的情况下，可以读峰的位置、宽度和形状。另一条曲线上同样的 0.6 可能对应完全不同的原始强度。

## Nearby tasks that stay direct

- “只翻译图注 Each trace was normalized to its own maximum.” → 只给译文。
- “论文里 PCA 全称是什么？” → Give the expansion if context resolves it.
- “这一步怎么来的？帮我定位是哪次 Git 提交引入的。” → Investigate the code history.
- “继续润色上面的摘要。” → Continue editing. “继续” alone cannot establish a lesson.
- “我这样理解对吗？帮我检查这笔报销金额。” → Check the amount directly.
- “Give me a two-sentence overview of spintronics.” → Two sentences, no onboarding.

## Learning memory

“上次学到哪了，接着讲” with a stored regression gap → recall the latest
lesson, use its example and repair the gap. A request to list gaps alone is
read-only. “请继续改上一封邮件” or “检查数据库的内存占用” are unrelated tasks.
Never read or write study memory on those turns.

## A learner with a goal

> 我做实验光学，想入门手性声子，先看懂组会那张原子位移图。先别测我。

Use the requested figure and an appropriately verified structure. Begin with
how to follow one atom's displacement over a period. Connect the two components
to polarization only as far as their relative phase, then separate atomic
motion from the optical probe. Avoid assuming a particular selection rule or
claiming to see an unavailable figure. No survey or test.

## Pause and resume

> 今天学到这里。

Example portable note if requested or persistence is unavailable. With enabled memory, save before closing and omit the note unless requested.

> 目标是读懂回归论文的残差图。停在图 2，观测值 5、拟合值 4。你已算出残差 1，还容易把它当作真实误差。下次固定这个观测值，换一条拟合线，看看哪个量变化。

On “接着这里学” use those numbers. Change the fitted value to 4.8 and keep the
underlying conditional mean fixed. Show the changed residual and explain why
the error stays fixed but unknown. No fresh intake. Do not infer that the
learner has passed this distinction until they demonstrate it.

## Source fidelity

> “Scores improved after training in a single cohort.” Does this show training worked?

The sentence reports a change following training. It does not isolate the
effect of training. Even if training had no effect, taking the same test twice
could improve scores. Check how the study handles practice effects and what
comparison group, if any, is described elsewhere.

## Full practice by request only

Suppose the node just taught these key claims about Berry curvature in a
two-valley material: (1) Berry curvature acts like a magnetic field in momentum
space and gives carriers an anomalous velocity transverse to an applied
electric field; (2) it is concentrated near the K and K' valleys; (3) time-reversal
symmetry forces it to have opposite sign at K and K'; (4) so the valley-summed
Hall response cancels unless the valleys are unequally populated. Do not end
with "Does that make sense?", and respect the requested number of questions.

**Better checkpoint (four questions, one per claim)**

> Quick check, answer like `1B 2A 3… 4…`:
>
> 1. **基础** The sideways drift the turn described comes from which term?
>    A. The Lorentz force from a real magnetic field
>    B. The anomalous velocity from Berry curvature
>    C. Scattering off impurities
> 2. **原理** Why must the curvature at K and K' have opposite sign in this
>    material? (one line)
> 3. **原理** Both valleys are equally filled. Valley-summed Hall response:
>    A. cancels  B. adds  C. vanishes because the curvature is zero at each valley
> 4. **拓展** Circularly polarized light fills K more than K'. What happens to
>    the Hall signal, and what would reversing the light's handedness do?

Each answer sits in one sentence of the turn; question 4 is a case the turn
did not work through but needs nothing beyond claims 1–4. Option C in
question 3 is the misconception the turn corrected (cancellation after summing
is not zero curvature locally), so it discriminates.

**Why not this question:** "What is Berry curvature used for in condensed
matter?" It would fit after any rung on the topic, its answer is in no single
sentence of the turn, and a reader who skipped the turn can guess it.

**Branching behavior**

- All right, or only question 4 wrong: mark `checked`. If 4 was missed, give
  its worked answer in two lines, then advance.
- Question 2 or 3 wrong: mark `shaky`. Re-teach only that claim, for example
  question 3 with a momentum-space picture contrasting *local nonzero
  curvature* with *cancellation after summing*, then use a fresh case for any requested re-check.
- Light node, or the user found the last two sets easy: ask two or three
  questions, mostly extension.
- If the user says this is trivial, skip ahead rather than adding more
  elementary questions.

## Example 6 — Respect an explicit request for a compact overview

**User**

> I know the basics already. Give me the whole roadmap in one response so I can decide what to study.

**Good behavior**

Honor the request instead of enforcing one rung per turn. Give a compact five-rung roadmap, identify likely prerequisites, and let the user choose where to zoom in. Keep the overview diagnostic rather than turning every rung into a full lecture.

## Example 7 — Distinguish source claim from inference

**User**

> The paper says the mode has circular atomic motion at K. Does that prove it is a chiral phonon and that circularly polarized Raman must detect it?

**Good response pattern**

> **Source claim:** The paper reports circular atomic motion for the mode at K.
>
> **Background:** Circular or elliptical atomic motion can be associated with phonon angular momentum, but terminology and definitions of phonon chirality depend on the symmetry and mode context.
>
> **Inference:** The reported eigenvector may support a chiral-phonon interpretation, but that conclusion requires checking the mode symmetry, degeneracy, valley relation, and the definition used by the authors.
>
> **Not established by that statement alone:** It does not automatically imply that conventional circularly polarized Raman can detect the mode. Raman visibility depends on momentum conservation, Raman tensors or higher-order processes, resonance conditions, and the experimental geometry.

The exact technical content must be adjusted to the supplied source and verified when freshness or source-specific claims matter.

## Example 8 — Labelling a reading path

At Rung 5 the skill names specific works, which is where fabrication happens.
Every named item is either verified in this session or explicitly marked
unverified.

**Good behavior, with search available**
> **Reading path**
>
> 1. *Orientation:* [review title], [journal, year] — DOI 10.xxxx/yyyyy. Verified.
>    Read sections 2 and 4 only; the rest is a survey you do not need yet.
> 2. *Foundation:* [landmark paper], arXiv:XXXX.XXXXX. Verified. This is where
>    the central construction is introduced.
> 3. *Frontier:* [recent paper], [year]. Verified, published within the last
>    18 months. Note that its central claim is contested by [group]; read the
>    comment as well.

**Good behavior, without search available**
> I cannot verify references in this session, so treat every item below as
> **from memory, unverified** and check before citing.
>
> - A review by [author group] in [journal], roughly [year]. From memory,
>   unverified.
> - For the current frontier I would rather give you a search than a citation I
>   cannot check: look at the arXiv listing for [category] with the query
>   [query], and at the recent output of [group].

**Why this is good**

- No bare citations. Every item carries its bucket.
- No identifier is attached that was not actually retrieved.
- Where verification is impossible, an executable pointer replaces the citation
  rather than padding the list.
- Fewer verified items beat a longer unverified list.

**Bad**
> Here are five key papers: [five plausible titles with plausible authors, years,
> and DOIs, none of them checked].

A fabricated DOI is worse than no DOI, because it looks checked.
