# Interaction Protocol

Use this reference when the user needs to choose between directions, scope, priorities, or ambiguous workflow interpretations.

## Goal

Make brainstorming interactive without turning every decision into a new prompt-writing task for the user.

## Structured Choice Preference

When the environment provides a structured choice UI, use it for meaningful user choices:

- Ask one question at a time.
- Offer 2-3 mutually exclusive choices unless true multi-select is needed.
- Put the recommended option first and label it as recommended.
- Keep each option short and explain the trade-off in one sentence.
- Use multi-select only when several directions can be pursued together.
- Set an auto-resolution only when continuing with a default is safe.

Examples of suitable moments:

- Choose the primary target user.
- Choose whether to reuse, modify, combine, or create a skill.
- Choose between 2-3 workflow product directions.
- Choose safety posture: manual handoff, approval-gated automation, or fully local dry run.

## Fallback When Structured UI Is Unavailable

Do not fake checkboxes or claim the user can press Space/Submit in plain Markdown.

Use one of these fallbacks:

- If the choice is blocking, ask one concise plain-text question and wait.
- If the choice is non-blocking, state the default, explain why, and continue.
- If the choice only affects style or naming, choose conservatively and record the assumption.

## Question Shape

Good structured question:

`Which direction should we incubate first?`

Options:

- `Skill-first (Recommended)`: Produce a reusable skill spec and defer implementation.
- `Workflow-first`: Design the agent workflow before deciding whether it deserves a skill.
- `Research-first`: Spend more effort on public examples and existing solutions before scoping.

Bad question:

`What do you want?`

## Interaction Boundaries

Do not use structured choice UI for routine preferences that do not change the route or artifact.
Do not ask multiple clarification questions in one turn.
Do not block on information that local files, existing skills, or search evidence can answer.
