# AGENTS.md

## Purpose

This repository contains **Field Onboarding**, a reusable instruction set for
guiding researchers into unfamiliar fields and decoding dense scientific
literature.

This file is the entrypoint for agents. It covers two things: how to install the
skill, and how to behave once it is loaded. The behavioral specification itself
lives in `field-onboarding/SKILL.md`.

## Installation

If a user has asked you to install this skill, do the following. The skill root
is the directory `field-onboarding/`, which contains `SKILL.md` at its top level
plus `agents/`, `references/`, and `scripts/` directories. Keep that structure
intact; `SKILL.md` resolves its optional resources relative to its own location.

Pick the case that matches your environment.

**Claude Code.** Copy `field-onboarding/` into `~/.claude/skills/` for all
projects, or into `.claude/skills/` in the current repository for this project
only.

**Codex.** For personal use, place one skill directory under
`~/.agents/skills/`. For project-only use, use `.agents/skills/` in the project.
Keep `field-onboarding` to preserve existing mentions. For name-only discovery
the optional Codex name `research-tutor-and-paper-reading` makes the reading
task visible. In that copy, match the directory, frontmatter name and mention
in `agents/openai.yaml`. Install only one variant. A repository checkout alone
does not register a personal skill.

**Other clients.** Use the skill directory if supported. For a client without
local skill discovery, use its supported distribution mechanism or supply the
core instructions as project context. Do not assume local installs sync.

Verify with one natural study request and one translation-only request.
Inspect the client's skill trace when available. The lesson should help on the
first turn. A checklist is no longer the activation signal.

## Agent entrypoint

For research tutoring, paper comprehension, guided study or a contextual
learning follow-up, read `field-onboarding/SKILL.md` and follow the route
appropriate to the current request. For a request to resume study, review gaps or manage study memory, also read the skill and follow its local opt-in rules. Keep isolated facts, short summaries,
translation, edits, known-item searches, debugging and routine specialist work
direct. Use references on demand. Keep the user's language and target.

## Repository conventions

- Keep the canonical reusable instructions in `field-onboarding/SKILL.md`, and
  keep it a control plane: triggers, the ladder, and one-line statements of each
  rule. Under roughly 3,000 words. Detail goes in `references/` with a pointer.
- Keep examples in `field-onboarding/references/examples.md`; do not bloat the
  entrypoint with long demonstrations.
- Keep ChatGPT-specific UI metadata in `field-onboarding/agents/openai.yaml`.
- Keep general agent instructions in this `AGENTS.md`.
- Do not add vendor-specific behavior to the core workflow unless it is isolated
  and optional.
- Preserve YAML frontmatter in `SKILL.md` with only `name` and `description`.
- Keep the skill name lowercase and hyphenated.
- Keep the `description` under 1024 characters, and keep both the positive
  triggers and the "Do not use for ..." clause in it. Some clients initially show only names and paths. Test natural prompts there.
- Any change that widens what the skill fires on must add a matching negative
  case to `references/examples.md`.

## Validation

After modifying the skill, run the relevant cases from
`field-onboarding/references/evals.md` in a fresh session. A change to trigger
scope or to a core rule needs at least five negative and five positive cases.

For changes to either helper run `python -B -m unittest tools.test_knowledge_state tools.test_learning_memory -v`. Use only disposable test records. Keep databases outside the repository and distribution.

A valid distributable archive contains one skill folder with `SKILL.md` at its
root.

## Maintainers

Primary contributors:

- LI Junxiang
- Ziyan Zhou (Anna)
