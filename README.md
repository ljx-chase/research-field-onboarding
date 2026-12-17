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

Ask an assistant about a field you don't know and it answers at the level of
someone who already works in it. The answer is correct and you can't use it:
you can't tell which of its twelve terms you were supposed to know already, and
asking again gets you more terms.

Field Onboarding is an agent skill that fixes the order of operations. The agent
looks up the field's own structure, asks which of its prerequisites you already
have, teaches one step per turn, and never names a paper it hasn't checked. I
use it on my own reading, mostly physics and machine learning, and most of the
changelog comes from the places where it broke.

**New in v1.10:** each step now ends with a set of questions, usually four or
five, covering the basics, the principle and one extension to a new case. Every
question is written from a sentence in that step, so one that would fit after
any other step gets thrown out. Light steps and re-checks get fewer questions,
core steps get more, and only what you missed is taught again. Say "fewer
questions" if you want fewer. Details under [The ladder](#the-ladder).

If it's useful, a ⭐ helps other people find it. Watch the repo if you want to
know when the rules change, since a star won't tell you; the changelog has moved
most weeks.

## Quick start

Paste this into your agent, whichever one you use:

```text
Install the field-onboarding skill from
https://github.com/ljx-chase/research-field-onboarding, following the
installation section of the repo's AGENTS.md.
```

The agent works out where its own skills directory is. To install by hand:

**Claude Code.** One command:

```bash
npx skills add ljx-chase/research-field-onboarding -g
```

Or copy `field-onboarding/` into `~/.claude/skills/`. For a single project, drop
`-g` or use `.claude/skills/` in that project instead.

**Claude web, Desktop and Cowork** don't read `~/.claude/skills/`. Download
`field-onboarding.zip` from
[releases](https://github.com/ljx-chase/research-field-onboarding/releases) and
upload it under Customize, then Skills. [TODO: the newest release carrying
`field-onboarding.zip` is v1.9.0; attach a v1.10.0 zip.]

**ChatGPT Skills.** Package `field-onboarding/` as the skill root, with
`SKILL.md` at the root and `agents/openai.yaml` beside it, and upload it in the
Skills tab.

**Codex and other agents that read the repository.** Clone the repo into the
workspace and leave `AGENTS.md` at the root. It tells the agent when to load the
workflow.

**Anything else.** Give the agent `field-onboarding/SKILL.md` as its instruction
file.

That's all the setup. You never run the bundled state script or edit its JSON.
Agents with Python and file access use it internally, and the rest fall back to
the plain prompt workflow.

To check it loaded, try:

```text
I understand nonlinear optics but not topological photonics. Guide me into the field step by step.
```

The first reply should name the prerequisites and ask which ones you already
have. If it opens with a paragraph of definitions, the skill didn't load.

## How to invoke it

There's no magic word. Triggering comes from the `description` in
`field-onboarding/SKILL.md`, so anything that says *I don't know this field yet*
should work. These phrasings trigger it reliably:

- `Guide me into <field> step by step.` or `I'm new to <field>, walk me through it.`
- `I know <what you have> but not <field>.` This works best, because it hands
  the agent an anchor before it has to ask for one.
- An abstract, figure caption or referee comment pasted in, with a question
  about what it's saying.
- `Give me a reading path into <field>.`
- `That was too technical, start further back.`
- `I need to build a <setup>, teach me what I need.` The target changes the
  shape and length of every rung, so it's worth a sentence up front.

Chinese works the same way: `一步一步带我入门<领域>`、`这篇摘要看不懂`、`给我一条<领域>的阅读路径`。

Prompts to copy:

- `I am new to exciton-polaritons. Walk me through the field step by step.`
- `I understand nonlinear optics but not topological photonics. Help me get oriented.`
- `I cannot parse this abstract. Explain what it is actually saying.`
- `Give me a reading path into chiral phonons.`
- `一步一步带我入门拓扑光子学。`

And one it should leave alone. `Quick one: what does MRO stand for in this
field?` should get a direct answer plus a one-line offer, not a prerequisite
checklist.

## When it does not run

It runs when you're new to a field, can't parse a paper or abstract, ask for a
step-by-step walkthrough or a reading path, or say an explanation was too
technical. Naming an unfamiliar field is enough, even without asking to be
taught.

It stays out of the way when:

- the question is narrow and factual
- you're a specialist asking inside your own field
- you asked for a short answer
- the task is translation, editing, formatting, debugging, or a search with a
  known target
- you're stuck mid-experiment and need the fix
- you already declined the ladder earlier in the session

The check it applies is the **one-turn test**. If one turn answers the question
well, the agent answers it and offers the ladder once, after the answer.

## Before and after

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
> - **Matrix multiplication and dot products**: attention is a stack of matrix operations
> - **Softmax and probability normalization**: this is where the attention weights come from
> - **Embeddings and sequence representation**: how text becomes vectors the model can work on
>
> `used it` / `learned it` / `new`
>
> And what is it for: **a** read a paper / **b** follow talks / **c** build one /
> **d** judge whether it fits your work? A reply like `1 used, 2 new, 3 learned, a`
> is enough.

Twelve terms, and it asks about three of them. Then it teaches from wherever you
actually are, one step per turn.

The model doesn't know too little. Nobody asked what you know before it picked a
starting point. That's also why this isn't a knowledge base and carries no field
summaries: a field-specific corpus goes stale the moment it's written, and doing
five fields well would quietly make every other field worse. What it carries is
one habit, **locate the reader first, then teach upward from there, one step at
a time**, which the model lacks by default even when it knows the physics.

<p align="center">
  <img src="demo.gif" width="900" alt="Asking about second harmonic generation: the skill lists four prerequisites and asks which ones you have used, then teaches one rung and ends with a check question."/>
</p>

## Who this is for

I wrote it for one situation: you're competent somewhere and need to get your
bearings somewhere else. Graduate students and postdocs reading outside their
specialty fit that, since the hard part for them is knowing which unfamiliar
terms they can skip. So do researchers sizing up a method from a neighbouring
field, who need to decide whether it fits their problem and don't need to master
it. People who have been burned by a fabricated citation get a reading path with
every item labelled. Reviewers, examiners and supervisors can use it on a
manuscript outside their area.

It's deliberately less useful to a specialist asking inside their own field, or
to anyone who wants a one-line factual answer. In both cases it gets out of the
way (see [When it does not run](#when-it-does-not-run)).

## Pick how it explains

Same content in a different order. The default is physical picture first; say
"balanced" or "derivation first" at any point and the next turn switches.

- Physical picture first (default): intuition, geometry, limiting cases and
  concrete phenomena, then the equations with every term interpreted.
- Balanced: intuition and formalism move forward together.
- Derivation first: definitions, assumptions and the mathematical steps, then
  the physical interpretation.

None of these is an easier mode. Jargon gets explained in all three, and
equations, assumptions, scales and limitations stay in all three.

The styles apply inside the teaching ladder. For a register that applies to every
answer in ordinary research discussion, onboarding or not, see
[pick-your-professor](https://github.com/ljx-chase/pick-your-professor).

## The rules

Twelve of them. Full text in [SKILL.md](field-onboarding/SKILL.md).

1. Name the prerequisites from the field's own structure; don't ask "what's your background".
2. Anything marked *used it* is an anchor and never gets explained again.
3. Separate style from level; plain language must keep the real science.
4. One step per turn: motivation, vocabulary, one part of the field at a time, frontier.
5. End each step with 4–5 questions the step itself answers (basics, principle, extension), not "make sense?".
6. Say where the analogy breaks, every time you use one. An analogy the reader over-trusts is worse than none.
7. State which sign, unit or normalization convention you are using.
8. Verified with a DOI, or labelled "from memory, unverified". No third option.
9. Say whether the field is settled before teaching it as if it were.
10. Answer short questions short. Offer the ladder once, then drop it.
11. Take the field's structure from a textbook, review or syllabus; don't invent it.
12. Name what was left out, and what each skipped part is for.

## What it does differently

It names your gaps for you. Asking "what's your background?" doesn't work,
because you can't audit a gap you can't see. The agent looks up the field's
structure, takes the three upstream frameworks it assumes, glosses each in a
clause, and asks you to mark them *used it*, *learned it* or *new*. Then it acts
on the marks. Anchors are never taught again, anything it won't cover is
declared a black box, and a gap that other material rests on gets built before
anything goes on top of it.

Teaching style and technical level are separate settings. The default reader is
a capable researcher new to this particular field, so jargon gets unpacked and
mechanisms, assumptions and equations stay. The opening questions fit in one
control where the host has one, or in one line of numbers where it doesn't.

Motivation and vocabulary are taught once. After that each part of the field
gets its own turn, and the frontier comes last. A turn never ends on "does that
make sense?", which always gets a yes; it ends on a question set tied to what it
just taught. A wrong answer gets a different explanation, not the same one
louder.

Reading paths are where models fabricate, and a plausible title with a plausible
year can cost you an afternoon. Every work the agent names is either verified in
the session with a DOI or arXiv ID, or labelled `from memory, unverified`. It
never attaches an identifier it didn't retrieve.

A narrow factual question gets a narrow factual answer. The ladder is offered
once, in one line, and dropped if you don't take it. Agents without browsing,
file access or interactive controls still run the workflow, with the fallbacks
described below.

## The ladder

| Rung | What it delivers |
| --- | --- |
| 0. Calibrate | One search for the field's structure, three prerequisites taken from it and marked, your target |
| 1. Why the field exists | The problem it was invented for, and what was inadequate before |
| 2. Vocabulary map | The 5–10 terms you need to read the literature, with symbols, home-field analogues, and false friends |
| 3–4. One turn per part of the field | For each part on your path: its core framework, motivated rather than asserted with one worked case, and how people actually do it |
| 5. Frontier and entry points | What is unresolved, and a labelled reading path |

Your **target** shapes the whole ladder, not only its length. If you want to
read a paper, notation and formalism get more weight. If you're judging whether
a method fits your work, each part opens with phenomena and worked numbers and
leans toward practice. If you're doing it hands-on, the practice half of each
part becomes a procedure. You leave with a takeaway: the map with each part's
state, the glossary, the reading path, the field's open questions, and the
prerequisites you still haven't covered.

Every step ends with a **checkpoint question set**. Usually that's four or five
questions across foundation, principle and extension; a light step or a re-check
gets fewer, a core step more. Each question comes from one sentence of the step
just taught. If you miss the principle questions on a part, it stays `shaky`,
and only the points you missed are taught again before anything that depends on
it.

Paste in text instead and it switches to **Decode mode**, which labels **source
claim**, **background**, **inference** and **critique** separately so you can
see which sentence is which.

## Map before path

Before Rung 1 the agent retrieves the field's existing structure (a standard
textbook's contents, a recent review's headings, or a syllabus) and labels it
verified or from memory, unverified. It doesn't invent a curriculum.

The **map** is what the field contains. The **path** is the few parts your
session walks, one turn each, and every part is marked `new`, `taught`,
`checked`, `shaky` or `skipped`. Dependencies the agent worked out on its own are
labelled inferred. The map stays hidden until you say "show the map", but the
lessons are planned from it either way, and at the end the agent names what it
didn't teach and what each of those parts is for.

The closing takeaway carries the map, so pasting it into a new session picks up
where you left off. That part is manual. You save the takeaway and paste it
back; the skill remembers nothing between sessions on its own.

## Reference discipline

Every named work carries one of two labels:

- **Verified**: looked up in this session, with DOI, arXiv ID, or
  journal/volume/page.
- **From memory, unverified**: believed to exist, not checked, and labelled in
  those words.

Unlabelled citations aren't allowed. Where it can't verify, the agent gives a
search pointer you can run (venue, group, query) instead of a citation, and it
prefers three verified items to seven unverified ones.

It also states its conventions. Where a field has competing sign, phase, unit or
normalization conventions, the agent says which one it's using and names the
other, because a reader who can't map the equation onto the paper's equation
hasn't been onboarded.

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

## Changelog

### v1.10.0

From feedback that the checkpoint questions were good but too few, and that some
didn't test the turn they followed.

- A checkpoint is now a set of 4 to 5 questions by default, in three layers:
  foundation (a term put to use, not recited), principle (why the mechanism
  works), and extension (the principle applied to a case the turn didn't work
  through).
- The size moves with the turn. Two or three for Rung 1, a light node, or a
  re-check of a `shaky` node; five or six for a core-framework node; fewer and
  harder after two clean passes. Never more than the turn's key claims, so no
  claim is tested twice.
- Questions are written from a list of the claims just taught, one claim each.
  On top of the existing anchor test, a swap test rejects any question that would
  fit after a different rung, and wrong options have to come from the
  misconception the turn corrected.
- Grading is per question. The node is `checked` when the principle items pass.
  A missed extension item gets a worked answer and doesn't hold the node back. On
  a `shaky` node only the missed claims are taught and checked again.
- `checkpoints.md` and Example 5 rewritten, three anti-patterns added, P4
  tightened, P28 and P29 added. `SKILL.md` stays at 2,993 words.

### v1.9.0

Every change here answers a review of v1.8.1.

- Shorter intake. Step 0 had grown to six things in one turn: prerequisites,
  explanation style, settledness, target, target artifact, and whether to show
  the map. An intake in front of a lesson is the cost this skill exists to
  avoid. It now asks only for the prerequisite marks and the target, in one
  control where the host has one. Style defaults to physical picture first and
  the map stays hidden; Rung 1 ends with one line saying both can be changed any
  time.
- Search first, then prerequisites. They used to be named from memory before
  the field was checked, and memory is least reliable in the emerging fields
  where it matters most. Step 0 now runs one search that settles how settled the
  field is, its structure, and what that structure assumes. The prerequisites
  are read off that structure, and a hidden map costs no extra search.
- One part of the field per turn. The fixed five-rung ladder didn't fit the
  map's chapter-level nodes: one Rung 3 was being asked to cover several nodes.
  Rungs 1 and 2 now run once for the whole field, each path node gets its own
  turn carrying Rungs 3 and 4 for that node, and Rung 5 runs once at the end. The
  path is three to six nodes.
- A `shaky` state. A node whose checkpoint was answered wrongly had no state
  that said so. It's now `shaky` until a later check passes, and its dependents
  wait. The state helper reports it and can restore it from a pasted map.
- Inferred dependencies are labelled. A contents page gives order, not
  dependencies, so a dependency the agent works out itself is labelled inferred
  rather than sitting next to a verified source looking verified.
- Fields without textbooks. Much of the humanities and many interdisciplinary
  fields have none. Handbooks, companion volumes and encyclopedia entries now
  count as sources for the structure, and two non-STEM evals (P26, P27) test it.
- Rules that hold on every turn live in `SKILL.md`. Node-state updates and the
  changed-nodes-only rule moved back from `field-map.md`. `SKILL.md` is 2,993
  words.
- Evals: P1, P3, P13, P16, P17, P18, P20, P21 and P22 rewritten for the new
  intake; P23 to P27 added; P1's run-to-run variance recorded as a known-weak
  check.

### v1.8.1

- The map is now an option, off by default. Printed unasked at the top of the
  first teaching turn, it made that turn long, and not every reader wants the
  whole field laid out before the first rung. The opening questions offer it
  beside the explanation style, and a reader who doesn't choose it gets no map.
  The structure is still retrieved, the path still planned from it, untaught
  parts still named at the end, and the closing takeaway still carries the map
  for resuming.
- The structural closing check now lives in `SKILL.md`. In eval P20 the last
  checkpoint asked a conceptual question instead of which node depends on which.
  The rule sat only in `field-map.md` and `checkpoints.md`, which aren't
  reloaded late in a session. `SKILL.md` now states it, and `field-map.md` is
  loaded again at the close.
- To stay under 3,000 words, the Decode mode section of `SKILL.md` points at
  `decode-mode.md` for the step list instead of repeating it.
- Added P21 (the map is offered, not imposed) and P22 (an unchosen map stays
  hidden).

### v1.8.0

- The agent maps the field before teaching it. The ladder gave a good arc inside
  one session, but the rungs were planned on the spot: reasonable, different
  every time, and with no way for the reader to see what had been left out. Each
  session also started from zero, so several sessions left disconnected
  fragments. Before Rung 1 the agent now retrieves the field's existing
  structure (a standard textbook's contents, else a recent review's headings,
  else a syllabus) and labels it verified or from memory, unverified. Without
  search it says so and hands over one concrete check, and it never numbers a
  from-memory outline as a book's chapters.
- Map and path are separate. The map is what the field contains; the path is the
  few nodes this session walks, chosen by the target. Every node is `new`,
  `taught`, `checked` or `skipped` with a reason. The map is printed once and
  compactly: the path in full, the skipped nodes as one line of names.
- What wasn't taught gets named. A session ends by listing the untaught nodes and
  what each one is needed for, and the last checkpoint asks which node depends on
  which instead of asking for a definition already given.
- Sessions can be resumed by hand. The closing artifact leads with the map and
  its node states. Pasted into a new session, it continues from those states
  without re-running the intake. The skill keeps nothing between sessions on its
  own.
- The state helper stores the map. `knowledge_state.py` (schema 0.3.0) adds map
  nodes, a labelled map source, a `skipped` state that carries its reason, and a
  `mark` command. `mark` also records a rung taught without a checkpoint, which
  used to fall back into the queue as soon as the next concept was activated.
  `summary` reports every node's state, and the tests cover each transition.
- `SKILL.md` stays under 3,000 words. It gained the map section and two rules,
  now twelve. To make room, three sections that only repeated their reference
  files (Behavioral examples, Verifying and searching, and the anti-pattern
  summary) and the grounded-mode summary under "When the field is not settled"
  were removed. The index table still points at every file, and no rule was
  dropped.
- Nine new eval cases, five positive (P16–P20) and four negative (N10–N13). The
  negatives are there because a map is easy to over-apply: it's built for an
  onboarding request, never because a question looked large.

### v1.7.0

- Three explanation styles: physical-picture first (default), balanced, and
  derivation-first. The labels describe teaching priorities and don't imitate an
  author's voice.
- Clarity is separated from shallowness. The default register is a capable
  researcher new to the field: field-specific jargon is explained, and equations,
  assumptions, scales and limitations remain.
- Interactive intake hardened. Agents must call a structured choice tool when one
  is actually callable; otherwise they give numbered choices that accept a
  one-character reply.
- Teaching preferences persist invisibly. The optional state helper stores style
  and technical register, supports mid-session changes, and has regression tests
  for the new state.

### v1.6.0

- Optional agent-managed state. Capable agents can use the dependency-free
  `scripts/knowledge_state.py` helper to track a multi-turn learning ladder
  without showing the learner commands, JSON or storage details.
- The skill stays portable. Agents without Python or temporary-file access fall
  back to the existing prompt-only behavior, and one-turn explanations don't
  start the runtime.
- Progress is auditable. The state model keeps self-report, evidence and
  coverage apart, validates prerequisites and cycles, writes atomically, and
  supports idempotent operation IDs.
- `references/state-runtime.md`, positive and negative eval cases, and
  deterministic unit tests document and verify the new behavior.

### v1.5.0

No behavior was added. Both changes exist because the instruction file had grown
past the length at which rules are reliably followed.

- `SKILL.md` is now a control plane. It had reached about 4,000 words, and two
  rules had already been seen going unfollowed at a shorter length.
  Unsettled-field handling, decode mode, citation labelling, pacing, checkpoint
  mechanics and anti-patterns moved into `references/` and load when they're
  needed. The entrypoint is down to roughly 2,700 words with no rule removed.
- Added `references/evals.md`: six negative cases, ten positive ones, and a
  multilingual pair, each with a binary pass condition. Contributing now
  requires running the relevant cases in a fresh session and pasting the
  results. The set includes the two failures live testing found, so neither can
  come back unnoticed.

### v1.4.0

- The skill checks how settled a field is before teaching it, and says which of
  three states applies: settled, emerging or contested, or not reliably known.
  The reader should be able to tell consensus from a reconstruction.
- Grounded mode for unsettled fields. Without a textbook, "just be correct"
  isn't an available standard. Central claims are attributed to specific work
  under the usual verification labels, unstable vocabulary is flagged with its
  competing usages, Rung 5 is built from groups instead of a canonical review,
  and the agent states how old its picture is. Settled-field teaching stays free
  of citations, since there each citation slot is only a chance to fabricate.
- A stated refusal. When the field is too new for a reliable picture and there's
  no way to search, the skill says so and hands over a query instead of filling
  the gap with plausible structure.
- Target artifacts close the loop. A reader who arrives with "I want to read this
  paper" is told at the start which rungs stand between them and it, and at the
  end whether they can now read it and what is still likely to block them.
- Added `references/search-recipes.md`: OpenAlex, Crossref and arXiv query
  templates for checking whether a review exists, how current a picture is, and
  whether a specific paper exists. All open APIs, no key, runnable in a browser.

### v1.3.0

Three fixes from a live SHG onboarding session.

- Checkpoints must be scoped to the rung just taught. The session produced a
  question that needed a scaling law the rung never stated, so a wrong answer
  tested the explanation and not the reader. You now have to be able to point at
  the sentence containing the answer, and a user who marked exactly these
  prerequisites has to be able to answer it.
- Anchors no longer widen silently. Marking "lasers in practice" as *used it*
  doesn't license assuming femtosecond pulses. A rung that needs a narrower
  sub-skill inside an anchor must name and explain it, or ask.
- Length is set by the target, with a per-target table. Someone building an
  apparatus gets Rung 1 in 100-200 words and spends the session on Rungs 3 and 4;
  someone reading a paper gets the reverse weighting.

### v1.2.0

- Conventions rule. The agent states which sign, phase, unit or normalization
  convention it's using and names the competing one. Mismatched conventions are a
  common silent failure when moving from an explanation to a paper.
- The target routes the whole ladder, not only which rung gets expanded. Reading
  a paper, judging a method's fit, hands-on work and following a talk each get a
  different shape.
- Closing artifact. Sessions end with a takeaway the user keeps: glossary,
  labelled reading path, the field's open questions, and uncovered
  prerequisites.
- Word budget raised to roughly 200–500 words per rung and up to 700 for Rung 3.
  The old ceiling couldn't fit a motivated framework plus a worked example plus
  its limits.

### v1.1.2

- Removed the committed PNG rasters. They were derived from the SVGs, and as the
  only binary files in the repository they were what failed on a constrained
  `git clone`. `tools/make_demo.py --png` regenerates them when a raster is
  needed.

### v1.1.1

- Step 0 now requires an **interactive** checklist wherever the interface has
  one, with a plain table as the explicit fallback. The previous wording (`Use a
  checklist or multi-select control if the interface offers one`) was a
  conditional clause, and in live testing it was skipped: the prerequisite list
  was printed as a static table and the user had to type their marks back. The
  checkpoint quiz got the same fix.
- Added a matching anti-pattern.

### v1.1.0

- Added a **When not to use this skill** section and the one-turn test, plus a
  matching `Do not use for ...` clause in the frontmatter description. The skill
  had broad positive triggers and no negative ones, so it over-fired on narrow
  questions.
- Added a **Naming literature** section that makes the verified /
  `from memory, unverified` label mandatory for every named work and forbids
  unretrieved identifiers.
- Put the instruction text back in the imperative. Normative prose was replaced
  with direct rules, which agents follow more reliably.
- Added handling for the two most common real-session behaviors: the user
  ignoring the prerequisite checklist, and the user skipping the checkpoint with
  "continue".
- Added `references/examples.md` cases for a negative trigger and for a labelled
  reading path.

### v1.0.0

- Initial public release.

## Contributing

I'd most like behavioral examples from disciplines outside the physical
sciences, and negative cases where the skill fires when it shouldn't. The
workflow, including which evals to run before a PR, is in
[CONTRIBUTING.md](CONTRIBUTING.md).

## Feedback

If it gets something wrong, please
[open an issue](https://github.com/ljx-chase/research-field-onboarding/issues).
Most of the changelog came from me using it on my own reading and hitting
something that didn't work, which is a narrow sample: one person, mostly physics
and machine learning. Several other entries came from people who told me where
it broke. A failure somewhere I'd never look is the report I most want, and it's
worth more to me than a star. Prerequisites that were wrong for your field, a
checkpoint question you couldn't answer from the rung, a citation that turned
out not to exist: all of it helps, and the eval set is there so that fixing one
thing doesn't quietly break another.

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

`SKILL.md` follows Anthropic's Agent Skills format, which is why the same file
runs unmodified under Claude Code, ChatGPT Skills and Codex.

## License

MIT License. Copyright (c) 2026 LI Junxiang and Ziyan Zhou (Anna).
