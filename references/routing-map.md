# Routing Map

Use this reference to map an incubated idea to downstream skills without loading too much context.

## Core Principle

This incubator routes by stage. It does not perform the downstream work unless the user explicitly asks and the selected downstream skill is loaded.

## Stage Map

| Stage | Purpose | Candidate downstream path |
|---|---|---|
| Intake | Clarify rough idea, user, artifact, success condition | brainstorming-style interaction, goal/problem framing |
| Research | Gather local/public evidence | any search/research skill, local scan script |
| Analysis | Compare alternatives, feasibility, differentiation | benchmark/decision/rubric |
| Skill design | Define trigger, workflow, resources, boundaries | skill-creator, writing-skills |
| Implementation | Create or edit files/scripts | skill-creator, systematic-implementation |
| Verification | Validate frontmatter and behavior | quick_validate, forward tests, verification-before-completion |
| Release | Commit, package, publish, or open PR | explicit user request only |

## Domain Routes

### Content/System Route

Use when the idea concerns:

- Content workflows.
- Creator operations.
- Research-to-draft systems.
- Publishing handoff.
- Content asset libraries.
- Audience, positioning, or topic systems.

Borrow these principles:

- Evidence red line: do not invent market, platform, or trend claims.
- Manual publish boundary: prepare assets and checklists; do not post.
- Lifecycle thinking: idea -> researched -> drafted -> packaged -> handoff -> measured.

### Coding/Automation Route

Use when the idea concerns:

- Repositories, tests, frontend/backend, APIs, deployments.
- Browser automation or workflow automation.
- Agent tooling, plugins, skill authoring, or codebase intelligence.

Borrow these principles:

- Inspect local context before design.
- Prefer existing patterns and focused downstream skills.
- Treat tests, logs, screenshots, and command output as evidence.
- Ask before production writes, cloud changes, deployments, PRs, merges, migrations, or credentials.

### Skill-Tooling Route

Use when the idea should become a skill:

- Create a skill-ready brief first.
- Then use `skill-creator` or `writing-skills`.
- Use scripts only for deterministic or frequently repeated operations.
- Use references for detailed method, route tables, examples, or policies.
- Keep the root `SKILL.md` lean.

## Ambiguity Gate

Ask or use structured choice UI only when different routes produce materially different artifacts:

- Skill spec vs direct implementation.
- New skill vs update existing skill.
- Manual handoff vs approval-gated automation.
- Content system vs coding automation.
- Research-first vs prototype-first.

If ambiguity affects only naming, tone, or formatting, choose a conservative default and continue.
