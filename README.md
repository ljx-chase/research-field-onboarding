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

Ask an assistant about a field you don't know and it answers at the level of
someone who already works in it. The answer is correct. You still can't use it.
Which of its twelve terms were you supposed to know already? You can't tell, and
asking again just gets you more terms.

Field Onboarding is an agent skill for **learning a single concept or finding your way into a new research field**.

If you know weighted averages and want to understand attention in transformers,
start with one weighted average. If you work in nonlinear optics and want to get
into topological photonics, the agent looks up how the field is organized and
builds from what you know. You can also bring just the line of a paper or the
figure that stopped you.

I use it on my own reading, mostly physics and machine learning. Most of the
changelog comes from the places where it broke.

**New in v1.11.0 — [optional learning memory](#learning-memory).** Pick up at the last unresolved step in a new conversation. The full teaching workflow also works with memory off.

[Learn a concept](#before-and-after) · [Enter a field](#the-ladder) · [Read a paper](#reading-a-passage) · [Pick how it explains](#pick-how-it-explains)

If it's useful, a ⭐ helps other people find it. To hear when the rules change,
watch the repo. Stars don't send notifications.

## Quick start

If your agent can install skills from GitHub, send it this request.

```text
Install the field-onboarding skill from
https://github.com/ljx-chase/research-field-onboarding
Follow the installation section of AGENTS.md and verify the installation.
```

Or use the [Skills CLI](https://github.com/vercel-labs/skills) and select your client. Drop `-g` for a project installation.

```bash
npx skills add ljx-chase/research-field-onboarding -g
```

To install by hand, copy the entire `field-onboarding/` directory. Keep `SKILL.md`, `agents/`, `references/` and `scripts/` together. Install one copy per client.

- **[Claude Code](https://code.claude.com/docs/en/skills)** uses `~/.claude/skills/` for personal skills or `.claude/skills/` for a single project.
- **[Codex](https://learn.chatgpt.com/docs/build-skills)** uses `~/.agents/skills/` for personal skills or `.agents/skills/` for a project. Use `$field-onboarding` to invoke it explicitly. For clients that initially show only names and paths, [AGENTS.md](AGENTS.md) describes the optional install name `research-tutor-and-paper-reading`.
- **Clients that import ZIP files** can use a matching version from [Releases](https://github.com/ljx-chase/research-field-onboarding/releases) if available. You can also zip the current `field-onboarding/` folder. It should be the only folder at the top level.
- **ChatGPT on web or mobile** supports skills distributed through plugins. A desktop installation does not sync there automatically. Clients with project instructions alone can use the body of [SKILL.md](field-onboarding/SKILL.md) and any available references.

Try it with a request like this.

```text
I understand nonlinear optics but not topological photonics. Guide me into the field step by step.
```

You should learn something in the first reply. The agent might start from a familiar waveguide and explain why propagation along a boundary matters. To start with a placement check, add “List the prerequisites first and let me mark the ones I know.”

You never need to run the scripts or edit JSON. Without Python or file access, the agent can still teach in the current conversation.

## How to invoke it

There's no magic word. **Name something you know and what you want to understand next.** You can start without a paper or a full course in mind. The host decides whether to invoke a skill automatically. If it exposes a trace, check whether the agent read `SKILL.md`.

- `I know weighted averages. Teach me attention with two numbers, then show me the formula.`
- `I know dot products. Where do the coordinates of a point on a PCA plot come from?`
- `Guide me into <field> step by step.` or `I'm new to <field>, walk me through it.`
- `I know <what you have> but not <field>.` This one works best. It hands the
  agent an anchor, so the agent doesn't have to ask for one.
- Paste an abstract, a figure caption or a referee comment, and ask what it's
  saying.
- `Give me a reading path into <field>.`
- `That was too technical, start further back.`
- `I need to build a <setup>, teach me what I need.` Your target changes what
  every rung covers and how long it runs. It's worth saying up front.

You can also ask in Chinese. `一步一步带我入门<领域>`、`这篇摘要看不懂`、`给我一条<领域>的阅读路径`。

Try one of these prompts.

- `I am new to exciton-polaritons. Walk me through the field step by step.`
- `I understand nonlinear optics but not topological photonics. Help me get oriented.`
- `I cannot parse this abstract. Explain what it is actually saying.`
- `Give me a reading path into chiral phonons.`
- `一步一步带我入门拓扑光子学。`

## When it does not run

“What does PCA stand for?” needs the expansion. “I know PCA stands for principal component analysis, but where do the coordinates on the plot come from?” asks for a concept. Both questions are short.

The agent keeps the following tasks direct.

- A factual lookup or a short overview.
- A specialist calculation in your own field.
- Translation, editing, formatting, debugging, or a search with a known target.
- A fix you need in the middle of an experiment.
- A request to skip the full course or to stop asking questions.

If one turn can answer the question well, the agent answers it in one turn. A bare topic gets a brief orientation. For a course, ask to go step by step.

## Before and after

Two illustrative replies to the same question.

### Without it

> **You** — Explain attention in transformers. I know weighted averages.
>
> **Assistant** — Transformers replace recurrence with self-attention, projecting each token into query, key and value vectors, scoring them by dot product, normalizing with softmax, then concatenating multiple heads through a residual connection into a feed-forward block with layer norm and positional encoding.
>
> **You** — Which of those am I supposed to already know?
>
> **Assistant** — Self-attention maps each token to three learned projections, then takes a similarity-weighted sum over the sequence.

### With it

> **You** — Explain attention in transformers. I know weighted averages.
>
> **Assistant** — Imagine one position reading information from two positions. Their values are 2 and 10. For this input, their weights are 0.75 and 0.25. The output is
>
> `0.75 × 2 + 0.25 × 10 = 4`.
>
> That's a weighted average. The interesting part of attention is **where those two weights come from**.
>
> **You** — Are they fixed at 0.75 and 0.25 once training is over?
>
> **Assistant** — The trained parameters can stay fixed while the weights change with the input. A vector at the current position, the query, is compared with a vector at each position, the key. A function called softmax turns the resulting scores into weights that sum to one. The quantities being averaged are the values.
>
> Keep 2 and 10 fixed but swap the weights to 0.25 and 0.75. The output goes from 4 to 8. We used one number for each value here. In practice, each value is usually a vector.

Now you can separate the calculation that determines the weights from the one that combines the values. You can stop here. If you're trying to read the matrix notation in a paper, the next step is to arrange the queries, keys and values into matrices.

### If you want a placement check first

The original prerequisite checklist is still available. Ask “I want to study attention systematically. Check my starting point first.” The agent can narrow that down to three items.

| Prerequisite | Where it comes in |
| --- | --- |
| Matrix multiplication and dot products | Scoring a query against the keys |
| Softmax and normalization | Turning scores into weights |
| Embeddings and sequence representation | Representing the input tokens as vectors |

A reply like “1 used it, 2 new, 3 learned it. I want to read a paper” is enough to focus the lesson on the missing step.

I didn't build a knowledge base of field summaries. Those go stale, and covering five fields well would do little for someone working in a sixth. The habit this skill tries to teach the agent is simple. **Locate the reader first, then teach upward from there, one step at a time.**

<p align="center">
  <img src="demo.gif" width="900" alt="Learning second harmonic generation with a prerequisite check, a first lesson and one practice question."/>
</p>

The demo shows a learner starting second harmonic generation with a placement check. You can also start directly with the question in front of you.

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

Try “I’m still lost. Keep the equation and work through it with numbers.” The lesson stays on that step and changes the explanation. See [explanation styles](field-onboarding/references/explanation-styles.md).

You may want one register
for every answer in ordinary research discussion, onboarding or not. For that,
see [pick-your-professor](https://github.com/ljx-chase/pick-your-professor).

## The rules

Twelve of them. Full text in [SKILL.md](field-onboarding/SKILL.md).

1. Find prerequisites in the structure of the field or the material in front of you.
2. Build from what the learner has used. Do not assume adjacent skills.
3. Separate style from level. Plain language must keep the real science.
4. Teach one step per turn by default. Skip familiar steps.
5. Check understanding with what was just taught. Offer a full drill on request.
6. Say where an analogy breaks.
7. State the sign, unit or normalization conventions that affect interpretation.
8. Give a checkable source for a verified work or label it “from memory, unverified”.
9. Distinguish consensus, disputed claims and inference.
10. Keep short answers short. Address the step the reader asked about.
11. Take the field's structure from a textbook, review, handbook or syllabus. Label inferred dependencies.
12. When showing the full map, name what was left out and what each part is for.

## What it does differently

It finds the prerequisites for you. Asking “what's your background?” doesn't work well when you can't see the gap yourself. The agent uses what you've already told it or demonstrated. It asks a follow-up when the answer would change the very next step.

“Used it” gives the agent an anchor. “Learned it” gets a refresher when needed. For something new, the agent fills the gap before building on it. If you need only one property for now, it tells you exactly what to take on trust.

Suppose you work in experimental optics and want to understand chiral phonons. Circular polarization can help you picture how two components of a vibration combine into circular motion. The optical polarization and the displacement of an atom in a crystal are different physical quantities, though. Knowing how the atom moves still leaves a question about what shows up in a spectrum. Whether you want to follow a talk or design an experiment determines where the lesson goes next.

## The ladder

Locate your starting point, then take the steps your goal calls for. For a single concept, stop when you can use it.

| Rung | What it delivers |
| --- | --- |
| 0. Calibrate | Use your goal, prior knowledge and the field's structure to choose a starting point. A prerequisite checklist is available on request |
| 1. Why the field exists | The problem it was invented for, and what was inadequate before |
| 2. Vocabulary map | Terms and notation you need now, familiar equivalents and misleading similarities |
| 3. Core framework | The model and its assumptions, built from a premise you accept and a worked case |
| 4. How it works in practice | How a measurement, calculation or argument becomes a claim, and what can go wrong |
| 5. Frontier and entry points | What is unresolved and a labelled reading path |

Rungs 3 and 4 usually address the same problem together. Your **target** shapes the whole ladder.

- To read a paper, spend more time on notation and formalism, then return to the line that stopped you.
- To follow a talk, learn the recurring quantities and how to read a key figure.
- To judge whether a method fits your work, examine its assumptions, worked numbers and failure modes.
- To work hands-on, follow the raw data, controls and possible artifacts through the procedure.

### How to tell whether it stuck

Your own explanation in a follow-up can show what you understood. The agent may ask one question at a key dependency. You can say “continue” to skip it. For a full set, ask for foundation, principle and extension questions. A full concept typically gets four or five questions, with fewer for a lighter step.

Here is what the three layers look like for the attention example.

- **Foundation** — Are 2 and 10 the weights or the values?
- **Principle** — Why can the weights change with the input when the trained parameters stay fixed?
- **Extension** — If both values are 10, will swapping the weights still change the output? Why?

That last question catches a tempting assumption that different weights always give a different result. If both values are 10, the weighted average stays at 10. You can fix just that misunderstanding and keep the progress you made. See [checkpoints](field-onboarding/references/checkpoints.md).

## Reading a passage

Paste an abstract, figure caption, equation or referee comment and point out where you got stuck. **Decode mode** distinguishes the **source claim**, **background**, **inference** and **critique** where relevant. A question about one line can stay on that line.

> **You** — The caption says “Each trace was normalized to its own maximum.” Both peaks are 1. Were they originally equally high?
>
> **Assistant** — Look at *its own*. Original peaks of 20 and 100 become 20/20 and 100/100. Both equal 1. Dividing both by 100 instead would give 0.2 and 1. To recover the original heights, find the scale factors or the raw data.

The caption tells you what the authors did to the curves. It leaves the original heights unknown. See [Decode mode](field-onboarding/references/decode-mode.md) and [more examples](field-onboarding/references/examples.md).

## Map before path

For guided study, the agent first looks for an existing structure such as a textbook's contents, a recent review's headings, a handbook or a syllabus. You can supply your own outline. It labels the structure verified or from memory, unverified. If a source gives only chapter order, the dependencies the agent works out are labelled inferred.

The **map** is what the field contains. The **path** is the part you need for your goal. To read a PCA plot at next week's group meeting, you might focus on centering, projection and explained variance, leaving the algorithm for computing eigenvectors for later.

The map stays hidden until you say “show the map”. It shows where you are and what was skipped and why.

| State | Meaning |
| --- | --- |
| `new` | You haven't reached it yet |
| `taught` | Covered, with understanding still untested |
| `checked` | You have explained or applied the principle |
| `shaky` | A specific misunderstanding needs attention before a later step relies on it |
| `skipped` | Deliberately set aside because of the goal or your prior knowledge |

For full notes, ask for the map, glossary, reading path, open questions and remaining prerequisites. For continuity alone, you can use learning memory.

## Learning memory

**Off by default.** On a personal device with Python 3.10+ and persistent file access, ask to “enable long-term learning memory”. The skill can then store the goal, last step, demonstrated understanding, open gaps and next action for each topic.

> **Last time** — The observation is 17 and the fitted value is 11. I get a residual of 6, but I keep confusing it with the true error.
>
> **New conversation** — Continue my regression lesson.
>
> **Assistant** — You already calculated 17 − 11 = 6. Now change the reference. Suppose the true conditional mean were 14. The error would be 17 − 14 = 3. We usually don't know that 14, so we can calculate the residual without knowing the actual error.

Hearing an explanation, reporting familiarity and demonstrating understanding are tracked separately. Skipping a check leaves an existing gap open.

| What you say | What happens |
| --- | --- |
| “Where did I leave off?” | Review the most recent record without changing it |
| “Review my gaps in PCA” | Find unresolved points for that topic |
| “Don't use memory this time” | Skip both reading and writing this time |
| “Pause learning memory” or “Resume learning memory” | Suspend or restore access while keeping existing records |
| “Forget the regression topic” | Remove that topic's learning record |

Records live in an unencrypted SQLite file at `~/Documents/Codex/.field-onboarding/learning.sqlite3`. Projects under the same OS account with access to that file can share it. The helper has no built-in cloud sync. On another device, without persistent storage or with memory off, ask for a portable note to paste into the next chat. Progress updates require a successful skill invocation and file access. See [storage and controls](field-onboarding/references/learning-memory.md).

## Reference discipline

Every named work carries one of two labels.

- **Verified** means the agent checked it during the session and supplied a publisher URL, DOI, arXiv ID or journal reference.
- **From memory, unverified** means the agent believes the work exists but has not checked it.

When it can't verify something, the agent can give a search pointer you can run (venue, group, query). It prefers three verified items to seven unverified ones. It also checks whether the relevant passage supports the claim separately from whether the paper exists.

It also states its conventions. Some fields have competing sign, phase, unit or normalization conventions. The agent says which one it's using and names the other so you can match its equation to the one in front of you.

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
        ├── explanation-styles.md  # three styles and level corrections
        ├── pacing.md           # pacing by learning goal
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
