<div align="center">

<img src="logo.png" alt="Field Onboarding" width="88%"/>

<p>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License"/></a>
<img src="https://img.shields.io/badge/version-v1.11.0-blue?style=flat-square" alt="Version"/>
<a href="https://github.com/ljx-chase/research-field-onboarding/stargazers"><img src="https://img.shields.io/github/stars/ljx-chase/research-field-onboarding?style=flat-square&color=yellow" alt="Stars"/></a>
<img src="https://img.shields.io/github/last-commit/ljx-chase/research-field-onboarding/main?style=flat-square" alt="Last Commit"/>
</p>

<strong>Language</strong>: <a href="README.md">English</a> | <a href="README.zh-CN.md">中文</a>

</div>

Field Onboarding helps researchers read unfamiliar papers, repair a missing step in a derivation, and enter a field from the knowledge they already have.

**New in v1.11.0 — optional local learning memory.** Ask to enable learning memory on a client with Python and persistent files. In a new conversation, say “continue my last lesson” to pick up at the unresolved step. Everyday reading can proceed without a placement survey or quiz.

## Quick start

- **Codex** reads personal skills under `~/.agents/skills/` and project skills under `.agents/skills/`. Install one copy. Keep `field-onboarding` for existing mentions. For name-only discovery you can rename the folder and frontmatter name to `research-tutor-and-paper-reading` and use `$research-tutor-and-paper-reading` in `agents/openai.yaml`. See [OpenAI's skills guide](https://learn.chatgpt.com/docs/build-skills).
- **Claude Code** can use `field-onboarding/` in `~/.claude/skills/` or a project's `.claude/skills/`.
- **Clients accepting ZIP skills** can use a ZIP containing the single `field-onboarding/` folder. Check the host's format first. A local copy does not sync to web or mobile.
- **Project instructions only** can use the body of [SKILL.md](field-onboarding/SKILL.md) and any available references. Conversation context suffices without file tools.

## How to invoke it

Ask “I'm reading a paper. The caption says each trace was normalized to its own maximum. Both peaks are at 1. Were they originally equally high?” Check the skill trace if available. Selection varies by host and model. In Codex use `$` to select the installed name explicitly when needed.

## When it does not run

Keep acronym lookups, short summaries, translation or editing alone, known-item searches, code fixes and routine expert calculations direct. For an ambiguous paste use the current task or clarify intent.

## Before and after

> **Reader** Both peaks are 1. Were they originally equally high?
>
> **Short answer** You can't tell because of normalization.
>
> **Guided reading** Look at *its own*. Original peaks of 20 and 100 become 20/20 and 100/100. Both equal 1. Dividing both by 100 instead would give 0.2 and 1. You can compare shapes here. To recover heights, find the two scale factors or original data.

“Still lost” changes representation at the same point. “Keep the math, derivation first” changes the order. See [examples and counterexamples](field-onboarding/references/examples.md).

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

## The ladder

For guided study, use a textbook, review, handbook or syllabus to anchor the route. Label its source and any inferred dependencies. Ask to see the map at any time.

1. Start from the motivating problem.
2. Learn the terms and symbols needed now.
3. Work through the mechanism and its assumptions.
4. Trace an observation or argument to a claim and identify a failure mode.
5. Explore open questions and a verified reading path when relevant.

Skip familiar steps. Emphasize notation for a paper, figures for a talk and failure conditions for a method choice. One optional question can check a consequential dependency. Saying “continue” skips the check without recording a pass. Request a full drill to practice foundation, principle and transfer.

## Map before path

Say “give me a handoff note” for a short handoff containing the goal, stopping point, demonstrated knowledge, gap and next action. Request a full map and glossary if useful. On a personal device with Python and persistent storage, ask to enable local learning memory. Future lessons automatically recall and update a short per-topic summary, evidence and open gaps. Ask to resume, inspect, pause or forget a topic. [Storage and privacy](field-onboarding/references/learning-memory.md). Without memory, paste the note to resume.

## Reference discipline

Every named work gets a retrieved identifier or an explicit “from memory, unverified” label. Separate source text, background, inference and critique. Verify support for a specific claim separately from the existence of a paper.

## Repository structure

```
research-field-onboarding/
├── README.md
├── README.zh-CN.md
├── AGENTS.md                   # entrypoint for repository-aware agents
├── CONTRIBUTING.md
├── LICENSE
├── logo.png
├── docs/
│   ├── before-after.svg        # README graphic (English)
│   ├── before-after-zh.svg     # README graphic (Chinese)
│   ├── logo.svg                # vector source of the banner
│   ├── logo-zh.png             # banner, Chinese
│   └── logo-icon.png           # square mark, for avatars and previews
├── tools/
│   ├── test_learning_memory.py
│   ├── test_knowledge_state.py
│   ├── make_demo.py            # regenerates the SVGs, and PNGs on demand
│   └── make_logo.py            # regenerates the logo files
└── field-onboarding/
    ├── SKILL.md                # the canonical instruction document
    ├── agents/
    │   └── openai.yaml
    ├── scripts/
    │   ├── learning_memory.py  # opt-in local study memory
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
        ├── learning-memory.md  # storage, evidence and controls
        ├── state-runtime.md    # capability gate and internal state workflow
        ├── anti-patterns.md    # ways this has failed
        └── search-recipes.md   # open-API query templates for verification
```

`SKILL.md` is the single source of truth. Everything else is packaging.

## Changelog

### v1.11.0

- Resume a topic from its goal, last step, evidence and next action. Distinguish exposure, self-reported familiarity, demonstrated understanding and open gaps. Skipping a check leaves unresolved gaps open.
- Start with the missing step in a paper or a single worked example in guided study. Keep maps and full practice sets available on request.
- Learning memory is off by default. It uses Python 3.10+ and local, unencrypted SQLite with no built-in cloud sync. Review, pause, resume or delete records. Teaching still works without persistent storage.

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
