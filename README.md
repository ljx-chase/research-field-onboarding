<div align="center">

<img src="logo.png" alt="Field Onboarding" width="88%"/>

<p>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License"/></a>
<img src="https://img.shields.io/badge/version-v1.10.0-blue?style=flat-square" alt="Version"/>
<a href="https://github.com/ljx-chase/research-field-onboarding/stargazers"><img src="https://img.shields.io/github/stars/ljx-chase/research-field-onboarding?style=flat-square&color=yellow" alt="Stars"/></a>
<img src="https://img.shields.io/github/last-commit/ljx-chase/research-field-onboarding/main?style=flat-square" alt="Last Commit"/>
</p>

<strong>Language</strong>: <a href="README.md">English</a> | <a href="README.zh-CN.md">中文</a>

</div>

> **Ask an assistant about a field you don't know and it answers at the level of
> someone who does.** This one checks the field's own structure, asks which of
> its prerequisites you already have, teaches one step per turn, and never names
> a paper it hasn't checked.

🆕 **New in v1.10** — checks that actually test the step you just read. Each
step now ends with a short question set, usually four or five, covering the
basics, the principle and one extension to a new case. Every question is written
from a sentence of that step, so a question that would fit after any other step
is rejected. The set shrinks for a light step or a re-check and grows for a core
one, and only what you missed is re-taught. Say "fewer questions" whenever you
like.
[Jump to the ladder](#the-ladder).

If it helps you, a ⭐ makes it easier for other people to find. Watch the repo
if you want to hear when the rules change; the changelog has moved most weeks,
mostly because I keep using it on my own reading and finding places where it
breaks.

## Quick start

Paste this into your agent, whichever one you use:

```text
Install the field-onboarding skill from
https://github.com/ljx-chase/research-field-onboarding, following the
installation section of the repo's AGENTS.md.
```

It works out where its own skills directory is. If you would rather do it by
hand, `AGENTS.md` has the per-agent paths, and on Claude Code there is a
one-liner:

```bash
npx skills add ljx-chase/research-field-onboarding -g
```

Claude web and ChatGPT want a zip; there is one in
[releases](https://github.com/ljx-chase/research-field-onboarding/releases).

That is the whole setup. Users never run the bundled state script or edit its
JSON; capable agents use it internally, and other agents fall back to the same
prompt workflow.

Then try:

```text
I understand nonlinear optics but not topological photonics. Guide me into the field step by step.
```

A good first response names the prerequisites and asks which ones you already
have. It does not open with a paragraph of definitions.

## Why this exists

**Ask an assistant about a field you do not know, and it will answer at the level
of someone who already does.** The answer is correct. You cannot use it, and you
cannot tell which of its twelve terms you were supposed to already know. Ask
again and you get more terms.

### Without it

> **You:** Explain attention in transformers.
>
> **Assistant:** Transformers replace recurrence with self-attention, projecting each token into query, key and value vectors, scoring them by dot product, normalizing with softmax, then concatenating multiple heads through a residual connection into a feed-forward block with layer norm and positional encoding.
>
> **You:** Which of those am I supposed to already know?
>
> **Assistant:** Self-attention maps each token to three learned projections, then takes a similarity-weighted sum over the sequence.

### With it

> **You:** Explain attention in transformers.
>
> **Assistant:** Before we start: the shortest bridge from what you already know. Mark each one.
>
> - **Matrix multiplication and dot products** — attention is a stack of matrix operations
> - **Softmax and probability normalization** — this is where the attention weights come from
> - **Embeddings and sequence representation** — how text becomes vectors the model can work on
>
> `used it` / `learned it` / `new`
>
> And what is it for: **a** read a paper / **b** follow talks / **c** build one /
> **d** judge whether it fits your work? A reply like `1 used, 2 new, 3 learned, a`
> is enough.

*Twelve terms. It asks about three of them instead of throwing all twelve at you at once, then teaches from wherever you actually are, one step per turn.*

The problem is not that the model knows too little. It is that nobody asked you
what you know before choosing where to start.

This skill is **not** a knowledge base, and it does not carry a library of field
summaries. A field-specific corpus goes stale the moment it is written, and
shipping five fields well would silently degrade every other field. What it
carries instead is a discipline:

> **locate the reader first, then teach upward from there, one step at a time.**

The model already knows the physics. What it lacks, by default, is the habit of
asking where you are standing before it starts pointing.

<p align="center">
  <img src="demo.gif" width="900" alt="Asking about second harmonic generation: the skill lists four prerequisites and asks which ones you have used, then teaches one rung and ends with a check question."/>
</p>

## Pick how it explains

Same content, different order. Physical picture first unless you say otherwise;
say "balanced" or "derivation first" at any time and the next turn switches.

- **Physical picture first** *(default)* — intuition, geometry, limiting cases
  and concrete phenomena first, then the equations with every term interpreted.
- **Balanced** — intuition and formalism advance together.
- **Derivation first** — definitions, assumptions and the mathematical steps
  first, physical interpretation after.

These are teaching priorities, not difficulty levels. Nothing is dumbed down in
any of them: jargon gets explained, but equations, assumptions, scales and
limitations stay.

These three styles govern the teaching ladder. For a register that governs every
answer in ordinary research discussion, whether or not you are being onboarded
into anything, see [pick-your-professor](https://github.com/ljx-chase/pick-your-professor).

## The rules

Twelve rules. Full text in
[SKILL.md](field-onboarding/SKILL.md).

1. Name the prerequisites from the field's own structure; don't ask "what's your background".
2. Anything marked *used it* is an anchor and never gets explained again.
3. Separate style from level; plain language must keep the real science.
4. One step per turn: motivation, vocabulary, one part of the field at a time, frontier.
5. End each step with 4–5 questions the step itself answers (basics, principle, extension), not "make sense?".
6. Say where the analogy breaks, every time you use one.
7. State which sign, unit or normalization convention you are using.
8. Verified with a DOI, or labelled "from memory, unverified". No third option.
9. Say whether the field is settled before teaching it as if it were.
10. Answer short questions short. Offer the ladder once, then drop it.
11. Take the field's structure from a textbook, review or syllabus; don't invent it.
12. Name what was left out, and what each skipped part is for.

## What it does differently

**1. It names your gaps for you.** Not "what's your background?" — you cannot
audit a gap you cannot see. The agent looks up the field's structure, takes the
three upstream frameworks it assumes, lists them with a one-clause gloss, and
asks you to mark each as *used it*, *learned it*, or *new*. Then it uses the
marks: anchors are never re-taught, black boxes are declared as black boxes, and
a load-bearing gap gets built before anything stands on it.

**2. It separates teaching style from technical level.** Physical picture first
by default; say "balanced" or "derivation first" to switch. The default treats
you as a capable researcher entering a new field: jargon is unpacked, while
mechanisms, assumptions, and equations stay. The opening questions fit in one
control where the host has one, or one line of numbers where it does not.

**3. It teaches one step at a time.** Motivation and vocabulary once, then each
part of the field in its own turn, then the frontier. Each step ends with a short
question set — usually four or five, across foundation, principle and extension,
each tied to a sentence just taught — not "does that make sense?", which always
gets a yes. Wrong answers get a different explanation, not a louder one.

**4. It will not invent a reference.** Reading paths are where models fabricate,
and a plausible title with a plausible year costs you an afternoon. Every named
work is either verified in-session with a DOI or arXiv ID, or explicitly labelled
`from memory, unverified`. There is no third option, and an identifier that was
not retrieved is never attached.

**5. It knows when to stay out of the way.** Ask a narrow factual question and
you get a narrow factual answer. The ladder is offered once, in one line, and
dropped if you do not take it.

## Who this is for

This is built around a specific situation: **you are competent somewhere, and you
need to get oriented somewhere else.**

- **Graduate students and postdocs** reading outside their specialty, where the
  hard part is not intelligence but knowing which of the unfamiliar terms you are
  allowed to skip.
- **Researchers evaluating a method** from a neighbouring field, who need to
  decide whether it fits their problem rather than to master it.
- **Anyone who has been burned by a fabricated citation**, and wants a reading
  path where every item is labelled.
- **Reviewers, examiners, and supervisors** who have to parse a manuscript
  outside their area.

It is deliberately less useful if you are a specialist asking inside your own
field, or if you want a one-line factual answer. In both cases it is designed to
get out of the way. See [Scope](#scope-when-it-fires-and-when-it-does-not).

## How to invoke it

Triggering is governed by the `description` in `field-onboarding/SKILL.md`, not
by a magic word. Anything that signals *I do not know this field yet* should
work. The reliable patterns:

- **Name the field and ask to be taken through it.** `Guide me into <field> step
  by step.` `I'm new to <field> — walk me through it.`
- **State your bridge.** `I know <what you have> but not <field>.` This is the
  strongest form: it hands the agent an anchor before it has to ask.
- **Hand it text.** Paste an abstract, a figure caption, a referee comment, and
  ask what it is saying.
- **Ask for a path.** `Give me a reading path into <field>.`
- **Say the last answer failed.** `That was too technical — start further back.`
- **Say what it is for.** `I need to build a <setup>, teach me what I need.`
  The stated target changes the shape and length of every rung, so saying it up
  front is worth a sentence.

Chinese works the same: `一步一步带我入门<领域>`、`这篇摘要看不懂`、`给我一条<领域>的阅读路径`。

## Quick navigation

| Section | What it helps with |
|---|---|
| [Why this exists](#why-this-exists) | The failure it was built to prevent, and what it deliberately does not do. |
| [Who this is for](#who-this-is-for) | Whether your situation matches what it was designed around. |
| [Quick start](#quick-start) | Install it on Claude Code, the Claude apps, ChatGPT Skills, or Codex. |
| [How to invoke it](#how-to-invoke-it) | The phrasings that reliably trigger it, in English and Chinese. |
| [What it does differently](#what-it-does-differently) | The rules, and why each one exists. |
| [Scope](#scope-when-it-fires-and-when-it-does-not) | When it should stay out of the way, and the one-turn test. |
| [The ladder](#the-ladder) | The five rungs, and how your stated target reshapes them. |
| [Map before path](#map-before-path) | Where the structure comes from, what gets marked, and how to resume. |
| [Reference discipline](#reference-discipline) | Why it will not hand you a citation it has not checked. |
| [Example prompts](#example-prompts) | Copy-paste starting points, including one it should decline. |
| [Changelog](#changelog) | What changed, and which live session forced each change. |
| [Citation](#citation) | Cite it in a paper, report, or project doc. |

## Scope: when it fires, and when it does not

**It should run** when you are new to a field, cannot parse a paper or abstract,
ask for a step-by-step walkthrough or a reading path, or say an explanation was
too technical. It fires even if you only name an unfamiliar field without asking
to be taught.

**It should not run** when the question is narrow and factual, when you are a
specialist asking inside your own field, when you asked for it short, when the
task is translation, editing, formatting, debugging or a search with a known
target, when you are blocked mid-experiment and need the fix, or when you already
declined the ladder earlier in the session.

The governing heuristic is the **one-turn test**: if a single turn answers the
question well, the agent answers it and then offers the ladder once. Answer
first, offer second.

## The ladder

| Rung | What it delivers |
| --- | --- |
| 0. Calibrate | One search for the field's structure, three prerequisites taken from it and marked, your target |
| 1. Why the field exists | The problem it was invented for, and what was inadequate before |
| 2. Vocabulary map | The 5–10 terms that unlock the literature, with symbols, home-field analogues, and false friends |
| 3–4. One turn per part of the field | For each part on your path: its core framework, motivated rather than asserted with one worked case, and how people actually do it |
| 5. Frontier and entry points | What is unresolved, and a labelled reading path |

Your **target** routes the whole ladder, not just its length. Reading a paper
weights notation and formalism; judging whether a method fits your work leads
with phenomena and worked numbers and weights each part toward practice; doing
it hands-on turns the practice half of each part into a procedure. At the end the agent produces a takeaway you keep: the
map with each part's state, the glossary, the reading path, the field's open
questions, and the prerequisites you still have not covered.

Every step ends with a **checkpoint question set**: usually four or five
questions across foundation, principle and extension, fewer for a light step or
a re-check and more for a core one. Each question comes from one sentence of the
step just taught. A part whose principle questions you miss stays `shaky`, and
only the missed points are re-taught before anything that depends on it.

For supplied text it switches to **Decode mode** instead, separating **source
claim**, **background**, **inference**, and **critique** so you can see which is
which.

## Map before path

Before Rung 1 the agent retrieves the field's existing structure (a standard
textbook's contents, a recent review's headings, or a syllabus) and labels it
verified or from memory, unverified, instead of inventing a curriculum. The
**map** is what the field contains; the **path** is the few parts your session
walks, one turn each, and every part is marked `new`, `taught`, `checked`,
`shaky` or `skipped`; dependencies the agent worked out itself are labelled
inferred. The map stays hidden until you say "show the map"; the lessons are
planned from it either way, and at the end
the agent names what was not taught and what each of those parts is for. The
closing takeaway carries the map, so you can paste it into a new session to
continue. That is manual: you save the takeaway and paste it back; the skill
remembers nothing between sessions on its own.

## Reference discipline

- **Verified** — looked up in this session, with DOI, arXiv ID, or
  journal/volume/page.
- **From memory, unverified** — believed to exist, not checked, and labelled in
  those words.

Bare unlabelled citations are not permitted. Where verification is impossible,
the skill gives an executable search pointer — venue, group, query — instead of a
citation, and prefers three verified items to seven unverified ones.

It also states its conventions. Where a field uses competing sign, phase, unit or
normalization conventions, the agent says which one it is using and names the
alternative, because a reader who cannot map the equation onto the paper's
equation has not been onboarded.

## Example prompts

- `I am new to exciton-polaritons. Walk me through the field step by step.`
- `I understand nonlinear optics but not topological photonics. Help me get oriented.`
- `I cannot parse this abstract. Explain what it is actually saying.`
- `Give me a reading path into chiral phonons.`
- `一步一步带我入门拓扑光子学。`

And one it should **not** take over:

- `Quick one: what does MRO stand for in this field?` — expect a direct answer
  plus a one-line offer, not a prerequisite checklist.

## Repository structure

```
research-field-onboarding/
├── README.md
├── README.zh-CN.md
├── AGENTS.md                   # entrypoint for repository-aware agents
├── CONTRIBUTING.md
├── LICENSE
├── .gitignore
├── logo.png
├── docs/
│   ├── before-after.svg        # README graphic (English)
│   ├── before-after-zh.svg     # README graphic (Chinese)
│   ├── logo.svg                # vector source of the banner
│   ├── logo-zh.png             # banner, Chinese
│   └── logo-icon.png           # square mark, for avatars and previews
├── tools/
│   ├── make_demo.py            # regenerates the SVGs, and PNGs on demand
│   └── make_logo.py            # regenerates the logo files
└── field-onboarding/
    ├── SKILL.md                # the canonical instruction document
    ├── agents/
    │   └── openai.yaml
    ├── scripts/
    │   └── knowledge_state.py  # optional invisible session-state helper
    └── references/
        ├── examples.md         # positive and negative behavioral examples
        ├── evals.md            # regression set, run before merging a change
        ├── pacing.md           # per-target word budgets and routing
        ├── field-map.md        # map vs path, node states, resuming
        ├── unsettled-fields.md # grounded mode, and when to refuse
        ├── citations.md        # the verified / unverified rule
        ├── checkpoints.md      # question sets: layers, sizing, grading
        ├── decode-mode.md      # handling supplied text
        ├── state-runtime.md    # capability gate and internal state workflow
        ├── anti-patterns.md    # ways this has failed
        └── search-recipes.md   # open-API query templates for verification
```

`SKILL.md` is the single source of truth. Everything else is packaging.

## Design principles

- Answer first, offer the ladder second. Never put an intake questionnaire in
  front of a one-line question.
- One conceptual rung per turn by default.
- Define jargon on first use, and state which convention you are using.
- Anchor new concepts to the user's existing expertise, then say where the
  analogy breaks. An analogy the user over-trusts is worse than no analogy.
- Separate source claims, background knowledge, inference, and critique.
- Never invent a reference. Verified or labelled unverified, with no third
  option.
- End each step with a question set tied to what it taught, sized to the step,
  never a generic comprehension question.
- Close with something the user keeps.
- Degrade gracefully when an agent lacks browsing, file access, or
  interactivity.

## Changelog

### v1.10.0

Answers feedback that checkpoint questions were good but too few, and that some
did not test the turn they followed.

- **A question set, not a question.** A checkpoint is now a set of 4 to 5
  questions by default, spread across three layers: foundation (vocabulary
  used, not recited), principle (why the mechanism works), and extension (the
  principle applied to a case the turn did not work through).
- **The size moves with the turn.** Two or three for Rung 1, a light node, or a
  re-check of a `shaky` node; five or six for a core-framework node; fewer and
  harder after two clean passes. Never more than the turn's key claims, so no
  claim is tested twice.
- **Every question is tied to the turn.** Questions are written from a list of
  the claims just taught, one claim each. Besides the existing anchor test, a
  swap test rejects any question that would fit after a different rung, and
  wrong options must come from the misconception the turn corrected.
- **Grading per question.** The node is `checked` when the principle items
  pass; a missed extension item gets a worked answer but does not hold the node
  back. On a `shaky` node only the missed claims are re-taught and re-checked.
- `checkpoints.md` rewritten, Example 5 rewritten as a full set,
  three anti-patterns added, P4 tightened, P28 and P29 added. `SKILL.md` stays
  at 2,993 words.

### v1.9.0

Every change in this release answers a review of v1.8.1.

- **A shorter intake.** Step 0 had grown to six things in one turn: prerequisites, explanation style, settledness, target, target artifact, and whether to show the map. An intake in front of a lesson is the cost this skill exists to avoid. It now asks only for the prerequisite marks and the target, in one control where the host has one. Style defaults to physical picture first and the map stays hidden; Rung 1 ends with one line saying both can be changed at any time.
- **Search first, then prerequisites.** Prerequisites used to be named from memory before the field was checked, and memory is least reliable in exactly the emerging fields where it matters. Step 0 now runs one search that settles three things: how settled the field is, its structure, and what that structure assumes. The prerequisites are read off that structure, and a hidden map costs no extra search.
- **One part of the field per turn.** The fixed five-rung ladder and the map's chapter-level nodes did not fit together: one Rung 3 was being asked to cover several nodes. Rungs 1 and 2 now run once for the whole field, each path node then gets its own turn carrying Rungs 3 and 4 for that node, and Rung 5 runs once at the end. The path is three to six nodes.
- **A `shaky` state.** A node whose checkpoint was answered wrongly had no state that said so. It is now `shaky` until a later check passes, and its dependents wait. The state helper reports it and can restore it from a pasted map.
- **Inferred dependencies are labelled.** A contents page gives order, not dependencies, so a dependency the agent works out itself is labelled inferred instead of sitting next to a verified source as if verified.
- **Fields without textbooks.** Much of the humanities and many interdisciplinary fields have no standard textbook. Handbooks, companion volumes and encyclopedia entries now count as sources for the structure, and two non-STEM evals (P26, P27) test it.
- **Rules that hold on every turn live in `SKILL.md`.** Node-state updates and the changed-nodes-only rule moved back from `field-map.md`. `SKILL.md` is 2,993 words.
- Evals: P1, P3, P13, P16, P17, P18, P20, P21 and P22 rewritten for the new intake; P23 to P27 added; P1's run-to-run variance recorded as a known-weak check.

### v1.8.1

- **The map is now an option, off by default.** Printed unasked at the top of the first teaching turn, it made that turn long, and not every reader wants the whole field laid out before the first rung. The opening questions now offer it beside the explanation style, and a reader who does not choose it gets no map. The structure is still retrieved and the path still planned from it, untaught parts are still named at the end, and the closing takeaway still carries the map for resuming.
- **The structural closing check now lives in `SKILL.md`.** In eval P20 the last checkpoint asked a conceptual question instead of which node depends on which. The rule sat only in `field-map.md` and `checkpoints.md`, which are not reloaded late in a session. `SKILL.md` now states it, and `field-map.md` is loaded again at the close.
- To stay under 3,000 words, the Decode mode section of `SKILL.md` now points at `decode-mode.md` for the step list instead of repeating it.
- Added P21 (the map is offered, not imposed) and P22 (an unchosen map stays hidden).

### v1.8.0

- **It maps the field before teaching it.** The ladder gave a good arc inside one session, but the rungs were planned on the spot: reasonable, different every time, and with no way for the reader to see what had been left out. Each session also started from zero, so several sessions left disconnected fragments. Before Rung 1 the agent now retrieves the field's existing structure (a standard textbook's contents, else a recent review's headings, else a syllabus) and labels it verified or from memory, unverified. Without search it says so and hands over one concrete check, and it never numbers a from-memory outline as a book's chapters.
- **Map and path are separate.** The map is what the field contains; the path is the few nodes this session walks, chosen by the target. Every node is `new`, `taught`, `checked` or `skipped` with a reason. The map is printed once, compactly: the path in full, the skipped nodes as a single line of names.
- **What was not taught gets named.** A session ends by listing the untaught nodes and what each one is needed for, and the last checkpoint asks which node depends on which instead of asking for a definition already given.
- **Sessions can be resumed by hand.** The closing artifact now leads with the map and its node states. Pasted into a new session, it continues from those states without re-running the intake. This is manual; the skill keeps nothing between sessions on its own.
- **The state helper stores the map.** `knowledge_state.py` (schema 0.3.0) adds map nodes, a labelled map source, a `skipped` state that carries its reason, and a `mark` command. `mark` also records a rung that was taught without a checkpoint, which previously fell back into the queue as soon as the next concept was activated. `summary` reports every node's state, and the tests cover each transition.
- **`SKILL.md` stays under 3,000 words.** It gained the map section and two rules, now twelve. To make room, three sections that only repeated their reference files (Behavioral examples, Verifying and searching, and the anti-pattern summary) and the grounded-mode summary under "When the field is not settled" were removed. The index table still points at every file, and no rule was dropped.
- **Nine new eval cases**, five positive (P16–P20) and four negative (N10–N13). The negatives are there because a map is easy to over-apply: it is built for an onboarding request, never because a question looked large.

### v1.7.0

- **Added three explanation styles:** physical-picture first (default), balanced, and derivation-first. The labels describe teaching priorities rather than imitating an author's voice.
- **Separated clarity from shallowness.** The default register is a capable researcher who is new to the field: field-specific jargon is explained while equations, assumptions, scales, and limitations remain.
- **Hardened interactive intake.** Agents must call a structured choice tool when one is actually callable; otherwise they provide numbered choices that accept a one-character reply.
- **Persisted teaching preferences invisibly.** The optional state helper now stores style and technical register, supports mid-session changes, and includes regression tests for the new state.

### v1.6.0

- **Added optional agent-managed state.** Capable agents can use the dependency-free `scripts/knowledge_state.py` helper to track a multi-turn learning ladder without exposing commands, JSON, or storage details to the learner.
- **Kept the skill portable.** Agents without Python or temporary-file access fall back to the existing prompt-only behavior, and one-turn explanations do not start the runtime.
- **Made progress auditable.** The state model separates self-report, evidence, and coverage; validates prerequisites and cycles; writes atomically; and supports idempotent operation IDs.
- **Added runtime guidance and tests.** `references/state-runtime.md`, positive and negative eval cases, and deterministic unit tests document and verify the new behavior.

### v1.5.0

No behavior was added in this release. Both changes exist because the
instruction file had grown past the length at which rules are reliably followed.

- **`SKILL.md` is now a control plane.** It had reached about 4,000 words, and two rules had already been observed going unfollowed at a shorter length. Unsettled-field handling, decode mode, citation labelling, pacing, checkpoint mechanics, and anti-patterns moved into `references/` and are loaded when the moment for them arrives. The entrypoint is down to roughly 2,700 words with no rule removed.
- **Added `references/evals.md`**: six negative cases, ten positive ones, and a multilingual pair, each with a binary pass condition. Contributing now requires running the relevant cases in a fresh session and pasting the results. The set includes the two failures that live testing found, so neither can silently return.

### v1.4.0

- **The skill now checks how settled a field is before teaching it**, and says which of three states applies: settled, emerging or contested, or not reliably known. The register the reader gets should tell them whether they are receiving consensus or a reconstruction.
- **Grounded mode for unsettled fields.** Where no textbook exists, the standard "just be correct" is not available: central claims are attributed to specific work under the usual verification labels, unstable vocabulary is flagged with its competing usages, Rung 5 is built from groups rather than a canonical review, and the agent states how old its picture is. Citations stay out of settled-field teaching, where each citation slot is only a chance to fabricate.
- **A stated refusal.** When the field is too new for a reliable picture and there is no way to search, the skill says so and hands over a query instead of teaching, rather than filling the gap with plausible structure.
- **Target artifacts close the loop.** A reader who arrives saying "I want to read this paper" is told at the start which rungs stand between them and it, and at the end whether they can now read it and what is still likely to block them.
- Added `references/search-recipes.md`: OpenAlex, Crossref, and arXiv query templates for checking whether a review exists, testing how current a picture is, and verifying that a specific paper exists. All open APIs, no key, runnable in a browser.

### v1.3.0

Three fixes from a live SHG onboarding session.

- **Checkpoints must be scoped to the rung just taught.** The session produced a
  question that needed a scaling law the rung never stated, so a wrong answer
  tested the explanation rather than the reader. The skill now requires that you
  be able to point at the sentence containing the answer, and that a user who
  marked exactly these prerequisites could answer it.
- **Anchors no longer widen silently.** Marking "lasers in practice" as *used
  it* does not license assuming femtosecond pulses. A rung that needs a narrower
  sub-skill inside an anchor must name it and explain it, or ask.
- **Length is now set by the target**, with a per-target table. Someone building
  an apparatus gets Rung 1 in 100-200 words and the session spent on Rungs 3 and
  4; someone reading a paper gets the reverse weighting.

### v1.2.0

- **Conventions rule.** The agent must state which sign, phase, unit or
  normalization convention it is using, and name the competing one. Mismatched
  conventions are a common silent failure when moving between an explanation and
  a paper.
- **The target now routes the whole ladder**, not just which rung gets expanded.
  Reading a paper, judging a method's fit, hands-on work and following a talk
  each get a different shape.
- **Closing artifact.** Sessions end with a takeaway the user keeps: glossary,
  labelled reading path, the field's open questions, and uncovered prerequisites.
- **Word budget raised** to roughly 200–500 words per rung and up to 700 for
  Rung 3, which could not fit a motivated framework plus a worked example plus
  its limits in the old ceiling.

### v1.1.2

- Removed the committed PNG rasters. They were derived artifacts duplicating the
  SVGs, and as the only binary files in the repository they were the ones that
  failed on a constrained `git clone`. `tools/make_demo.py --png` regenerates
  them when a raster is needed.

### v1.1.1

- Step 0 now requires an **interactive** checklist wherever the interface has
  one, with a plain table as the explicit fallback. The previous wording (`Use a
  checklist or multi-select control if the interface offers one`) was a
  conditional clause, and in live testing it was skipped: the prerequisite list
  was printed as a static table and the user had to type their marks back. Same
  hardening applied to the checkpoint quiz.
- Added a matching anti-pattern.

### v1.1.0

- Added a **When not to use this skill** section and the one-turn test, plus a
  matching `Do not use for ...` clause in the frontmatter description. The skill
  previously had broad positive triggers and no negative ones, so it over-fired
  on narrow questions.
- Added a **Naming literature** section making the verified /
  `from memory, unverified` label mandatory for every named work, and forbidding
  unretrieved identifiers.
- Restored the imperative register of the instruction text throughout. Normative
  prose was replaced with direct rules, which agents follow more reliably.
- Added handling for the two most common real-session behaviors: the user
  ignoring the prerequisite checklist, and the user skipping the checkpoint with
  "continue".
- Added `references/examples.md` cases for a negative trigger and for a labelled
  reading path.

### v1.0.0

- Initial public release.

## Contributing

Contributions are welcome, particularly behavioral examples from disciplines
other than the physical sciences, and negative cases where the skill fires when
it should not. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Feedback

If you try this and it gets something wrong, please
[open an issue](https://github.com/ljx-chase/research-field-onboarding/issues).
Most entries in the changelog came from me using it on my own reading and
hitting something that didn't work. That is a narrow sample: one person, mostly
physics and machine learning. If it breaks somewhere I would never look, that is
exactly what I want to hear about, and it is worth more to me than a star. Prerequisites that
were wrong for your field, a checkpoint question you couldn't answer from the
rung, a citation that turned out not to exist: all of it is useful, and the
eval set exists so a fix doesn't quietly break something else.

If it was useful, a star helps other people find it. Watching the repo will tell
you when the rules change, which a star won't.

## Citation

If this skill helps your reading or your teaching, you can cite the repository:

```bibtex
@misc{field_onboarding_2026,
  title        = {Field Onboarding: a cross-agent skill for step-by-step onboarding
                  into unfamiliar research fields},
  author       = {Li, Junxiang and Zhou, Ziyan},
  year         = {2026},
  howpublished = {\url{https://github.com/ljx-chase/research-field-onboarding}},
  note         = {GitHub repository}
}
```

## Acknowledgments

The `SKILL.md` format follows Anthropic's Agent Skills convention, which is what
makes the same file run under Claude Code, ChatGPT Skills, and Codex without
modification.

Several changes in the changelog came from people using it and telling me where
it broke. That is worth more than a feature request, and it is the contribution
I most want.

## License

MIT License. Copyright (c) 2026 LI Junxiang and Ziyan Zhou (Anna).
