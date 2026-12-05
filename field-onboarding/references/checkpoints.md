# Checkpoints

Loaded before the first checkpoint of a session.

## What a checkpoint is

At the end of each rung and each node turn, ask a short **question set**, not a
single question and never "make sense?", which always gets a yes. The set has
one job: tell you which claims of the turn the user now holds and which they do
not. A question that cannot do that job is cut, however good it looks.

## Step 1: list the claims, then write questions from them

Before writing any question, list (privately) the **key claims** the turn just
taught: the three to six sentences a reader must hold for the next node to make
sense. Questions are written from that list, one claim per question, never
from the field in general.

Every question must pass three tests. If one fails, rewrite or cut it.

1. **Anchor test.** You can point at the sentence in this turn that contains
   the answer. Answering needs only that sentence, earlier taught nodes, and
   the prerequisites the user marked.
2. **Swap test.** The question would make no sense, or have a different answer,
   if placed after a different rung or node. A question that would fit any
   introduction to the field ("what is the main goal of X?") is generic: it
   tests whether the user has heard of the field, not whether they read this
   turn.
3. **Discrimination test.** Someone who skimmed the turn, or who holds the
   misconception the turn corrected, gets it wrong. Wrong options in a
   multiple-choice item come from the turn itself: the misconception it named,
   the over-trusted analogy it limited, the neighbouring concept it
   distinguished. Options a reader rules out on common sense are not
   distractors.

If answering requires a quantitative relationship, a scaling law, or a
sub-skill you have not stated, it is not a diagnostic, it is a trap. Teach the
scaling first, or ask a different question. A wrong answer should reveal a hole
in your explanation, not a hole in their background.

## Step 2: cover three layers

Spread the set across three layers, labelled in the user's language (for
Chinese: 基础 / 原理 / 拓展).

- **Foundation (基础).** The turn's vocabulary and set-up, used rather than
  recited: pick the right term for a described situation, or say which of two
  quantities the turn's definition refers to. Not "define X".
- **Principle (原理).** The mechanism or reason the turn gave: why the effect
  happens, what it depends on, what would change if a stated condition were
  removed. At least one per set, and at least two in a core-framework rung or
  node.
- **Extension (拓展).** Apply the turn's principle to a case the turn did not
  work through: predict an outcome, spot which of two statements is the
  field's actual claim, or say where the turn's analogy would fail. Still
  answerable from the turn alone; the new case changes the situation, not the
  knowledge needed.

Mix formats within the set: multiple choice for foundation items, a one-line
prediction or "which and why" for principle and extension items. At most one
open "explain in your own words" item per set.

## Step 3: size the set to the turn

Default **4 to 5 questions**: about two principle, one or two foundation, one
extension. Then adjust, never padding and never cutting below what the claims
need:

| Situation | Questions |
|---|---|
| Rung 1 (motivation) or a light node with two or three key claims | 2–3 |
| Ordinary rung or path node | 4–5 |
| Core-framework node, or a node many others depend on | 5–6 |
| Re-check after a `shaky` re-teach | 2–3, only on the missed claims, new wording |
| User passed the last two sets cleanly, or says it is too easy | drop to 2–3, raise the extension share |
| User missed principle items twice running | keep 4–5, more foundation items, smaller steps |

The cap is the number of key claims: no two questions test the same claim. If
the turn only taught three checkable claims, ask three; do not invent a fourth.

## Step 4: ask it in one control

Render the whole set in one go. When a structured quiz or user-input tool is
callable, call it once with every question; do not chain one call per
question. Otherwise number the questions and letter the options, and accept a
compact answer such as `1A 2C 3B 4: it doubles`. Keep each question to one or
two lines; the set should take about a minute to answer.

## Step 5: grade per question, then branch

Give per-question feedback in one or two lines each: right or wrong, and for a
wrong answer the sentence of the turn it came from. Then set the node state:

- **Solid**: every principle item right and at most one other miss -> `checked`
  (`pass`), and advance. Fix the single miss in a line.
- **Shaky**: any principle item wrong, or two or more misses -> `shaky`
  (`partial` or `fail`). Re-explain only the missed claims from a different
  angle, not louder: change the analogy, drop a level of abstraction, or work
  a concrete number. Re-check with a short set on those claims. Dependents
  wait until it passes.
- **Extension only missed**: the principle holds but transfer is weak. Mark
  `checked`, and give the extension's worked answer before advancing.
- **Bored / already knew it** -> skip ahead. Ask which node or rung they want.

When the state helper is in use, record the missed claims with
`--misconception`, one per missed question.

Several wrong answers on the same claim point to your explanation of that
claim, not to the user. Say so, and re-teach it differently.

## Skipping and the last checkpoint

If the user skips the check and just says "continue", do not re-ask. Mark the
node `taught` and advance, but fold one or two of the skipped questions into
the opening of the next turn and lower your assumed level by one notch.

Make the session's last checkpoint test structure rather than recall: which
node depends on which, or why one node had to come before another. See
`field-map.md`. It follows the same sizing and layers, with the structural
question as its principle items.

The user can always say "skip to rung N", "fewer questions", or "just give me
the whole ladder". Honor that immediately, and keep the smaller set size for
the rest of the session.
