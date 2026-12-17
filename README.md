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
someone who already works in it. The answer is correct. You still can't use it.
Which of its twelve terms were you supposed to know already? You can't tell, and
asking again just gets you more terms.

Field Onboarding is an agent skill that changes the order. The agent first looks
up the field's own structure. Then it asks which prerequisites you already have.
It teaches one step per turn, and it never names a paper it hasn't checked.

I use it on my own reading, mostly physics and machine learning. Most of the
changelog comes from the places where it broke.

**New in v1.10:** each step now ends with a set of questions. There are usually
four or five: the basics, the principle, and one extension to a case the step
didn't cover. Every question comes from a sentence in that step. A question that
would fit after any other step gets thrown out. Light steps and re-checks get
fewer questions, and core steps get more. Only what you missed is taught again.
If you want fewer, say "fewer questions". Details under [The ladder](#the-ladder).

If it's useful, a ⭐ helps other people find it. To hear when the rules change,
watch the repo; a star won't tell you. The changelog has moved most weeks.

## Quick start

Paste this into your agent, whichever one you use:

```text
Install the field-onboarding skill from
https://github.com/ljx-chase/research-field-onboarding, following the
installation section of the repo's AGENTS.md.
```

The agent finds its own skills directory. To install by hand, pick your
platform below.

**Claude Code.** One command:

```bash
npx skills add ljx-chase/research-field-onboarding -g
```

Or copy `field-onboarding/` into `~/.claude/skills/`. To use it in one project
only, drop `-g`, or put it in that project's `.claude/skills/`.

**Claude web, Desktop and Cowork** don't read `~/.claude/skills/`. Download
`field-onboarding.zip` from
[releases](https://github.com/ljx-chase/research-field-onboarding/releases).
Then upload it in Customize > Skills. [TODO: the newest release carrying
`field-onboarding.zip` is v1.9.0; attach a v1.10.0 zip.]

**ChatGPT Skills.** Package `field-onboarding/` as the skill root. `SKILL.md`
goes at the root, with `agents/openai.yaml` beside it. Then upload the package
in the Skills tab.

**Codex and other agents that read the repository.** Clone the repo into the
workspace and leave `AGENTS.md` at the root. `AGENTS.md` tells the agent when to
load the workflow.

**Anything else.** Give the agent `field-onboarding/SKILL.md` as its instruction
file.

That's the whole setup. The repo ships a state script, but you never run it or
edit its JSON. Agents with Python and file access use it in the background.
Agents without them fall back to the plain prompt workflow.

To check it loaded, try:

```text
I understand nonlinear optics but not topological photonics. Guide me into the field step by step.
```

The first reply should name the prerequisites and ask which ones you already
have. If it opens with a paragraph of definitions, the skill didn't load.

## How to invoke it

There's no magic word. Triggering comes from the `description` in
`field-onboarding/SKILL.md`. Anything that says *I don't know this field yet*
should work. These phrasings are the most reliable:

- `Guide me into <field> step by step.` or `I'm new to <field>, walk me through it.`
- `I know <what you have> but not <field>.` This one works best. It hands the
  agent an anchor, so the agent doesn't have to ask for one.
- Paste an abstract, a figure caption or a referee comment, and ask what it's
  saying.
- `Give me a reading path into <field>.`
- `That was too technical, start further back.`
- `I need to build a <setup>, teach me what I need.` Your target changes what
  every rung covers and how long it runs. It's worth saying up front.

Chinese works the same way: `一步一步带我入门<领域>`、`这篇摘要看不懂`、`给我一条<领域>的阅读路径`。

Prompts to copy:

- `I am new to exciton-polaritons. Walk me through the field step by step.`
- `I understand nonlinear optics but not topological photonics. Help me get oriented.`
- `I cannot parse this abstract. Explain what it is actually saying.`
- `Give me a reading path into chiral phonons.`
- `一步一步带我入门拓扑光子学。`

And one it should leave alone: `Quick one: what does MRO stand for in this
field?` That should get a direct answer, plus at most a one-line offer. A
prerequisite checklist here is a bug.

## When it does not run

It runs in these cases: you're new to a field; you can't parse a paper or
abstract; you ask for a step-by-step walkthrough or a reading path; you say an
explanation was too technical. Just naming an unfamiliar field is enough, even
if you don't ask to be taught.

It stays out of the way when:

- the question is narrow and factual
- you're a specialist asking inside your own field
- you asked for a short answer
- the task is translation, editing, formatting, debugging, or a search with a
  known target
- you're stuck mid-experiment and need the fix
- you already declined the ladder earlier in the session

The rule it applies is the **one-turn test**. If one turn can answer the
question well, the agent just answers. After the answer, it offers the ladder
once.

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

Twelve terms, and it asks about three of them. Then it teaches from where you
actually are, one step per turn.

The model doesn't know too little. The problem is that nobody asked what you
know before it picked a starting point.

That's also why this isn't a knowledge base. It carries no field summaries. A
field-specific corpus goes stale the moment it's written, and doing five fields
well would quietly make every other field worse. What it carries instead is one
habit: **locate the reader first, then teach upward from there, one step at a
time**. The model lacks that habit by default, even when it knows the physics.

<p align="center">
  <img src="demo.gif" width="900" alt="Asking about second harmonic generation: the skill lists four prerequisites and asks which ones you have used, then teaches one rung and ends with a check question."/>
</p>

## Who this is for

I wrote it for one situation. You're competent in one field and need to get
your bearings in another.

Graduate students and postdocs reading outside their specialty are in that
spot. The hard part for them is knowing which unfamiliar terms they can skip.
Researchers sizing up a method from a neighbouring field are in it too. They
need to decide whether the method fits their problem. They don't need to master
it.

If you've been burned by a fabricated citation, you get a reading path with
every item labelled. Reviewers, examiners and supervisors can use it on a
manuscript outside their area.

It's deliberately less useful in two cases: you're a specialist asking inside
your own field, or you want a one-line factual answer. Then it gets out of the
way (see [When it does not run](#when-it-does-not-run)).

## Pick how it explains

Same content, different order. The default is physical picture first. Say
"balanced" or "derivation first" at any point, and the next turn switches.

- Physical picture first (default): intuition, geometry, limiting cases and
  concrete phenomena come first. Then the equations, with every term
  interpreted.
- Balanced: intuition and formalism move forward together.
- Derivation first: definitions, assumptions and the mathematical steps come
  first. The physical interpretation follows.

None of these is an easier mode. All three explain the jargon. All three keep
the equations, assumptions, scales and limitations.

These styles only apply inside the teaching ladder. You may want one register
for every answer in ordinary research discussion, onboarding or not. For that,
see [pick-your-professor](https://github.com/ljx-chase/pick-your-professor).

## The rules

Twelve of them. Full text in [SKILL.md](field-onboarding/SKILL.md).

1. Name the prerequisites from the field's own structure. Don't ask "what's your background".
2. Anything marked *used it* is an anchor and never gets explained again.
3. Separate style from level. Plain language must keep the real science.
4. One step per turn: motivation, vocabulary, one part of the field at a time, frontier.
5. End each step with 4–5 questions the step itself answers (basics, principle, extension), not "make sense?".
6. Say where the analogy breaks, every time you use one. An analogy the reader over-trusts is worse than none.
7. State which sign, unit or normalization convention you are using.
8. Verified with a DOI, or labelled "from memory, unverified". No third option.
9. Say whether the field is settled before teaching it as if it were.
10. Answer short questions short. Offer the ladder once, then drop it.
11. Take the field's structure from a textbook, review or syllabus. Don't invent it.
12. Name what was left out, and what each skipped part is for.

## What it does differently

It names your gaps for you. Asking "what's your background?" doesn't work,
because you can't audit a gap you can't see. The agent looks up the field's
structure and takes the three upstream frameworks the field assumes. It glosses
each one in a clause and asks you to mark them *used it*, *learned it* or *new*.

Then it acts on the marks. Anchors are never taught again. Anything it won't
cover is declared a black box. A gap that later material rests on gets built
first.

Teaching style and technical level are separate settings. By default it treats
you as a capable researcher who is new to this particular field. Jargon gets
unpacked. Mechanisms, assumptions and equations stay. The opening questions fit
in one control if the host has one. If not, one line of numbers answers them.

Motivation and vocabulary are taught once. After that, each part of the field
gets its own turn, and the frontier comes last. A turn never ends on "does that
make sense?", because that always gets a yes. It ends on a question set tied to
what it just taught. If you answer wrong, you get a different explanation, not
the same one louder.

Reading paths are where models fabricate. A plausible title with a plausible
year can cost you an afternoon. So every work the agent names is one of two
things: verified in the session with a DOI or arXiv ID, or labelled
`from memory, unverified`. It never attaches an identifier it didn't retrieve.

A narrow factual question gets a narrow factual answer. The ladder is offered
once, in one line. If you don't take it, it's dropped. Agents without browsing,
file access or interactive controls still run the workflow. The sections below
describe the fallbacks.

## The ladder

| Rung | What it delivers |
| --- | --- |
| 0. Calibrate | One search for the field's structure, three prerequisites taken from it and marked, your target |
| 1. Why the field exists | The problem it was invented for, and what was inadequate before |
| 2. Vocabulary map | The 5–10 terms you need to read the literature, with symbols, home-field analogues, and false friends |
| 3–4. One turn per part of the field | For each part on your path: its core framework, motivated rather than asserted with one worked case, and how people actually do it |
| 5. Frontier and entry points | What is unresolved, and a labelled reading path |

Your **target** shapes the whole ladder, not only its length.

- Reading a paper: notation and formalism get more weight.
- Judging whether a method fits your work: each part opens with phenomena and
  worked numbers, and leans toward practice.
- Doing it hands-on: the practice half of each part becomes a procedure.

You leave with a takeaway. It holds the map with each part's state, the
glossary, the reading path, the field's open questions, and the prerequisites
you still haven't covered.

Every step ends with a **checkpoint question set**. Usually that's four or five
questions across foundation, principle and extension. A light step or a
re-check gets fewer; a core step gets more. Each question comes from one
sentence of the step just taught.

If you miss the principle questions on a part, it stays `shaky`. Before anything
that depends on it, only the points you missed are taught again.

If you paste in text instead, it switches to **Decode mode**. That mode labels
**source claim**, **background**, **inference** and **critique** separately, so
you can see which sentence is which.

## Map before path

Before Rung 1, the agent retrieves the field's existing structure: a standard
textbook's contents, a recent review's headings, or a syllabus. It labels that
structure verified or from memory, unverified. It doesn't invent a curriculum.

The **map** is what the field contains. The **path** is the few parts your
session walks, one turn each. Every part is marked `new`, `taught`, `checked`,
`shaky` or `skipped`. Dependencies the agent worked out on its own are labelled
inferred.

The map stays hidden until you say "show the map". The lessons are planned from
it either way. At the end, the agent tells you what it didn't teach and what
each of those parts is for.

The closing takeaway carries the map. Paste it into a new session and you pick
up where you left off. This part is manual: you save the takeaway and paste it
back yourself. The skill remembers nothing between sessions.

## Reference discipline

Every named work carries one of two labels:

- **Verified**: looked up in this session, with DOI, arXiv ID, or
  journal/volume/page.
- **From memory, unverified**: believed to exist, not checked, and labelled in
  those words.

Unlabelled citations aren't allowed. When it can't verify something, the agent
gives a search pointer you can run (venue, group, query) instead of a citation.
It prefers three verified items to seven unverified ones.

It also states its conventions. Some fields have competing sign, phase, unit or
normalization conventions. There the agent says which one it's using and names
the other. A reader who can't map the equation onto the paper's equation hasn't
been onboarded.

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

This came from feedback: the checkpoint questions were good, but there were too
few, and some didn't test the turn they followed.

- A checkpoint is now a set of 4 to 5 questions by default, in three layers.
  Foundation questions ask you to use a term, not recite it. Principle
  questions ask why the mechanism works. Extension questions apply the principle
  to a case the turn didn't work through.
- The size moves with the turn. Rung 1, a light node, or a re-check of a
  `shaky` node gets two or three. A core-framework node gets five or six. After
  two clean passes, sets get shorter and harder. A set never has more questions
  than the turn has key claims, so no claim is tested twice.
- Questions are written from a list of the claims just taught, one claim each.
  On top of the existing anchor test, there's now a swap test: any question that
  would fit after a different rung is rejected. Wrong options have to come from
  the misconception the turn corrected.
- Grading is per question. The node is `checked` when the principle items pass.
  A missed extension item gets a worked answer and doesn't hold the node back.
  On a `shaky` node, only the missed claims are taught and checked again.
- `checkpoints.md` and Example 5 rewritten, three anti-patterns added, P4
  tightened, P28 and P29 added. `SKILL.md` stays at 2,993 words.

### v1.9.0

Every change here answers a review of v1.8.1.

- Shorter intake. Step 0 had grown to six things in one turn: prerequisites,
  explanation style, settledness, target, target artifact, and whether to show
  the map. An intake in front of a lesson is exactly the cost this skill exists
  to avoid. It now asks only for the prerequisite marks and the target. Where
  the host has a choice control, both go in one control. Style defaults to
  physical picture first, and the map stays hidden. Rung 1 ends with one line
  saying both can be changed any time.
- Search first, then prerequisites. Prerequisites used to be named from memory,
  before the field was checked. Memory is least reliable in the emerging fields
  where it matters most. Step 0 now runs one search that settles three things:
  how settled the field is, its structure, and what that structure assumes. The
  prerequisites are read off that structure. A hidden map costs no extra search.
- One part of the field per turn. The fixed five-rung ladder didn't fit the
  map's chapter-level nodes, and one Rung 3 was being asked to cover several
  nodes. Rungs 1 and 2 now run once for the whole field. Each path node gets its
  own turn, carrying Rungs 3 and 4 for that node. Rung 5 runs once at the end.
  The path is three to six nodes.
- A `shaky` state. A node whose checkpoint was answered wrongly had no state
  that said so. It's now `shaky` until a later check passes, and its dependents
  wait. The state helper reports it and can restore it from a pasted map.
- Inferred dependencies are labelled. A contents page gives order, not
  dependencies. So a dependency the agent works out itself is labelled inferred.
  Otherwise it would sit next to a verified source and look verified.
- Fields without textbooks. Much of the humanities and many interdisciplinary
  fields have none. Handbooks, companion volumes and encyclopedia entries now
  count as sources for the structure. Two non-STEM evals (P26, P27) test it.
- Rules that hold on every turn live in `SKILL.md`. Node-state updates and the
  changed-nodes-only rule moved back from `field-map.md`. `SKILL.md` is 2,993
  words.
- Evals: P1, P3, P13, P16, P17, P18, P20, P21 and P22 rewritten for the new
  intake; P23 to P27 added. P1's run-to-run variance is recorded as a known-weak
  check.

### v1.8.1

- The map is now an option, off by default. It used to be printed unasked at
  the top of the first teaching turn. That made the turn long, and not every
  reader wants the whole field laid out before the first rung. The opening
  questions now offer it beside the explanation style. A reader who doesn't
  choose it gets no map. Everything else stays: the structure is still
  retrieved, the path is still planned from it, untaught parts are still named
  at the end, and the closing takeaway still carries the map for resuming.
- The structural closing check now lives in `SKILL.md`. In eval P20 the last
  checkpoint asked a conceptual question instead of which node depends on which.
  The rule sat only in `field-map.md` and `checkpoints.md`, and those aren't
  reloaded late in a session. `SKILL.md` now states it, and `field-map.md` is
  loaded again at the close.
- To stay under 3,000 words, the Decode mode section of `SKILL.md` no longer
  repeats the step list. It points at `decode-mode.md` instead.
- Added P21 (the map is offered, not imposed) and P22 (an unchosen map stays
  hidden).

### v1.8.0

- The agent maps the field before teaching it. Inside one session the ladder
  gave a good arc, but the rungs were planned on the spot. They were reasonable
  and different every time, and the reader had no way to see what had been left
  out. Each session also started from zero, so several sessions left
  disconnected fragments. Before Rung 1 the agent now retrieves the field's
  existing structure and labels it verified or from memory, unverified. It looks
  for a standard textbook's contents first, then a recent review's headings,
  then a syllabus. Without search it says so and hands over one concrete check.
  It never numbers a from-memory outline as a book's chapters.
- Map and path are separate. The map is what the field contains. The path is
  the few nodes this session walks, chosen by the target. Every node is `new`,
  `taught`, `checked` or `skipped`, and `skipped` carries a reason. The map is
  printed once, compactly: the path in full, the skipped nodes as one line of
  names.
- What wasn't taught gets named. A session ends by listing the untaught nodes
  and what each one is needed for. The last checkpoint asks which node depends
  on which. It no longer asks for a definition already given.
- Sessions can be resumed by hand. The closing artifact leads with the map and
  its node states. Paste it into a new session and it continues from those
  states without re-running the intake. The skill keeps nothing between
  sessions on its own.
- The state helper stores the map. `knowledge_state.py` (schema 0.3.0) adds map
  nodes, a labelled map source, a `skipped` state that carries its reason, and a
  `mark` command. `mark` also records a rung taught without a checkpoint. Before
  this, such a rung fell back into the queue as soon as the next concept was
  activated. `summary` reports every node's state, and the tests cover each
  transition.
- `SKILL.md` stays under 3,000 words. It gained the map section and two rules,
  for twelve in total. To make room, three sections that only repeated their
  reference files were removed (Behavioral examples, Verifying and searching,
  and the anti-pattern summary). So was the grounded-mode summary under "When
  the field is not settled". The index table still points at every file, and no
  rule was dropped.
- Nine new eval cases: five positive (P16–P20) and four negative (N10–N13). The
  negatives are there because a map is easy to over-apply. It's built for an
  onboarding request, never because a question looked large.

### v1.7.0

- Three explanation styles: physical-picture first (default), balanced, and
  derivation-first. The labels describe teaching order. They don't imitate any
  author's voice.
- Clarity is separated from shallowness. The default register is a capable
  researcher new to the field. Field-specific jargon is explained, and
  equations, assumptions, scales and limitations remain.
- Interactive intake hardened. When a structured choice tool is actually
  callable, agents must call it. Otherwise they give numbered choices that
  accept a one-character reply.
- Teaching preferences persist invisibly. The optional state helper stores style
  and technical register and supports mid-session changes. Regression tests
  cover the new state.

### v1.6.0

- Optional agent-managed state. Capable agents can use the dependency-free
  `scripts/knowledge_state.py` helper to track a multi-turn learning ladder. The
  learner never sees commands, JSON or storage details.
- The skill stays portable. Agents without Python or temporary-file access fall
  back to the existing prompt-only behavior. One-turn explanations don't start
  the runtime.
- Progress is auditable. The state model keeps self-report, evidence and
  coverage apart. It validates prerequisites and cycles, writes atomically, and
  supports idempotent operation IDs.
- `references/state-runtime.md`, positive and negative eval cases, and
  deterministic unit tests document and verify the new behavior.

### v1.5.0

No behavior was added. The instruction file had grown past the length at which
rules are reliably followed, and both changes deal with that.

- `SKILL.md` is now a control plane. It had reached about 4,000 words, and two
  rules had already been seen going unfollowed at a shorter length.
  Unsettled-field handling, decode mode, citation labelling, pacing, checkpoint
  mechanics and anti-patterns moved into `references/`. They load when needed.
  The entrypoint is down to roughly 2,700 words, and no rule was removed.
- Added `references/evals.md`: six negative cases, ten positive ones, and a
  multilingual pair. Each has a binary pass condition. Contributing now requires
  running the relevant cases in a fresh session and pasting the results. The set
  includes the two failures live testing found, so neither can come back
  unnoticed.

### v1.4.0

- The skill checks how settled a field is before teaching it. It says which of
  three states applies: settled, emerging or contested, or not reliably known.
  The reader should be able to tell consensus from a reconstruction.
- Grounded mode for unsettled fields. Without a textbook, "just be correct"
  isn't an available standard. Central claims are attributed to specific work,
  under the usual verification labels. Unstable vocabulary is flagged with its
  competing usages. Rung 5 is built from groups instead of a canonical review.
  The agent also states how old its picture is. Settled-field teaching stays
  free of citations, since there each citation slot is only a chance to
  fabricate.
- A stated refusal. Sometimes the field is too new for a reliable picture and
  there's no way to search. Then the skill says so and hands over a query. It
  doesn't fill the gap with plausible structure.
- Target artifacts close the loop. Say a reader arrives with "I want to read
  this paper". At the start they're told which rungs stand between them and the
  paper. At the end they're told whether they can now read it, and what is still
  likely to block them.
- Added `references/search-recipes.md`, with OpenAlex, Crossref and arXiv query
  templates. They check whether a review exists, how current a picture is, and
  whether a specific paper exists. All open APIs, no key, runnable in a browser.

### v1.3.0

Three fixes from a live SHG onboarding session.

- Checkpoints must be scoped to the rung just taught. The session produced a
  question that needed a scaling law the rung never stated. A wrong answer then
  tested the explanation, not the reader. Now two things must hold. You can point
  at the sentence containing the answer. And a user who marked exactly these
  prerequisites can answer it.
- Anchors no longer widen silently. Marking "lasers in practice" as *used it*
  doesn't license assuming femtosecond pulses. If a rung needs a narrower
  sub-skill inside an anchor, it must name and explain it, or ask.
- Length is set by the target, with a per-target table. Someone building an
  apparatus gets Rung 1 in 100-200 words and spends the session on Rungs 3
  and 4. Someone reading a paper gets the reverse weighting.

### v1.2.0

- Conventions rule. The agent states which sign, phase, unit or normalization
  convention it's using, and names the competing one. Mismatched conventions are
  a common silent failure when moving from an explanation to a paper.
- The target routes the whole ladder, not only which rung gets expanded.
  Reading a paper, judging a method's fit, hands-on work and following a talk
  each get a different shape.
- Closing artifact. Sessions end with a takeaway the user keeps: glossary,
  labelled reading path, the field's open questions, and uncovered
  prerequisites.
- Word budget raised to roughly 200–500 words per rung, and up to 700 for
  Rung 3. The old ceiling couldn't fit a motivated framework plus a worked example
  plus its limits.

### v1.1.2

- Removed the committed PNG rasters. They were derived from the SVGs, and they
  were the only binary files in the repository. On a constrained `git clone`,
  they were what failed. `tools/make_demo.py --png` regenerates them when a
  raster is needed.

### v1.1.1

- Step 0 now requires an **interactive** checklist wherever the interface has
  one. A plain table is the explicit fallback. The previous wording (`Use a
  checklist or multi-select control if the interface offers one`) was a
  conditional clause, and in live testing it was skipped. The prerequisite list
  was printed as a static table, and the user had to type their marks back. The
  checkpoint quiz got the same fix.
- Added a matching anti-pattern.

### v1.1.0

- Added a **When not to use this skill** section and the one-turn test. The
  frontmatter description got a matching `Do not use for ...` clause. The skill
  had broad positive triggers and no negative ones, so it over-fired on narrow
  questions.
- Added a **Naming literature** section. Every named work must carry the
  verified / `from memory, unverified` label, and unretrieved identifiers are
  forbidden.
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

Two kinds of contribution help most: behavioral examples from disciplines
outside the physical sciences, and negative cases where the skill fires when it
shouldn't. The workflow is in [CONTRIBUTING.md](CONTRIBUTING.md), including
which evals to run before a PR.

## Feedback

If it gets something wrong, please
[open an issue](https://github.com/ljx-chase/research-field-onboarding/issues).

Most of the changelog came from me using it on my own reading and hitting
something that didn't work. That's a narrow sample: one person, mostly physics
and machine learning. Several other entries came from people who told me where
it broke. A failure somewhere I'd never look is exactly the report I want. It's
worth more to me than a star.

Prerequisites that were wrong for your field, a checkpoint question you couldn't
answer from the rung, a citation that turned out not to exist: all of it helps.
The eval set is there so that fixing one thing doesn't quietly break another.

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

`SKILL.md` follows Anthropic's Agent Skills format. That's why the same file
runs unmodified under Claude Code, ChatGPT Skills and Codex.

## License

MIT License. Copyright (c) 2026 LI Junxiang and Ziyan Zhou (Anna).
