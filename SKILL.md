---
name: workflow-skill-incubator
description: Use when a user has a rough agent workflow, automation, or skill idea, even just one sentence, and wants to brainstorm directions, check whether existing skills or market solutions already cover it, assess feasibility and safety boundaries, or produce a skill-ready brief before creating or editing a skill.
license: MIT
---

# Workflow Skill Incubator

## Overview

Turn a rough agent workflow idea into a grounded, skill-ready brief. This skill owns discovery, research, feasibility judgment, routing, and handoff; it does not directly replace downstream skill authoring, implementation, publishing, or production automation.

Use this as the upstream incubator before `skill-creator`, `writing-skills`, or a domain-specific implementation skill.

## Operating Contract

Work stage by stage:

1. Intake the raw idea.
2. Offer structured choices when the environment supports them.
3. Scan local skills for overlap.
4. Research public sources and market/registry examples for the user's scenario.
5. Classify the idea across content, coding, automation, research, packaging, and systems routes.
6. Score feasibility and decide whether to reuse, combine, modify, or create a skill.
7. Present 2-3 landing directions with trade-offs and a recommendation.
8. Produce a handoff brief for downstream skill authoring.

Keep a concise ledger for non-trivial work:

`stage -> action -> evidence/gate -> status`

## Incubation Checklist

Track these gates explicitly:

- [ ] Raw idea restated as a user scenario.
- [ ] Structured choice used or fallback explained.
- [ ] Local skill overlap scanned.
- [ ] Zero-setup public market/registry scan completed or marked unavailable.
- [ ] Market Scan Ledger lists search mode, sources checked, and gaps.
- [ ] Existing-skill reuse/update/combine option considered before new-skill creation.
- [ ] Feasibility rubric applied.
- [ ] Safety boundaries and non-goals written.
- [ ] Handoff brief includes pressure scenarios.

## Interaction Rule

Prefer explicit structured input over free-text pauses when the host environment provides it.

Read `references/interaction-protocol.md` before asking the user to choose between multiple directions, priorities, or scope boundaries. Do not fake interactive checkboxes in Markdown. If no structured choice UI is available, ask one concise question or state a default and continue when the choice is non-blocking.

## Research Rule

Read `references/research-protocol.md` when:

- The user asks whether a skill already exists.
- The idea depends on current tools, platforms, marketplaces, APIs, or community patterns.
- You will make market, competitor, adoption, safety, or feasibility claims.

Use both local search and zero-setup public web/search capabilities provided by the host agent environment. Do not require the user to install a search service, configure an API key, create accounts, run a crawler, or set up infrastructure just to perform the market scan. Do not stop after local skill overlap unless the user explicitly asks for local-only analysis. For each user scenario, look for existing public skills, repositories, marketplace listings, official examples, adjacent workflow tools, and implementation patterns. If the current agent environment has no browsing/search capability, continue only with an explicit `external market scan: unavailable in this environment` label and state what could not be checked.

## Feasibility Rule

Read `references/feasibility-rubric.md` before recommending creation of a new skill. A new skill should pass at least three of these tests:

- Repeated workflow: likely to be reused across projects or sessions.
- Non-obvious process: contains procedural judgment not already obvious to a capable agent.
- Progressive disclosure: can be split into a lean `SKILL.md` plus optional references, scripts, or assets.
- Verifiable behavior: can be tested with realistic pressure scenarios.
- Clear boundary: has explicit non-goals and safety limits.
- Distinct value: not redundant with an existing local or public skill.

If the idea fails the rubric, recommend a prompt, checklist, project rule, router update, or existing skill combination instead of creating a new skill.

## Routing Rule

Read `references/routing-map.md` before choosing downstream skills. Use the smallest useful path:

- Fuzzy product, content, creator, or publishing workflow: content/system route.
- Programming, automation, tool, browser, repository, or API workflow: coding/automation route.
- Skill creation or revision: skill-tooling route.
- Mixed ideas: decompose into stages, then route one stage at a time.

Do not load every downstream skill. Name candidates, explain why, then load only the next needed skill.

## Handoff Rule

Read `references/handoff-template.md` when producing the final output. A complete handoff must include:

- Proposed skill name and trigger description.
- Target users and use cases.
- Inputs, outputs, stages, and acceptance criteria.
- Local overlap and public research summary.
- Public market/registry scan summary.
- Feasibility decision.
- Safety boundaries and non-goals.
- Suggested references, scripts, or assets.
- Pressure-test scenarios.
- Recommended next downstream skill.

## Safety Boundaries

Do not:

- Claim external research was performed unless sources were actually retrieved.
- Require user-provided API keys, paid search services, account setup, custom crawlers, or local infrastructure for the public market scan.
- Install, execute, or trust third-party skills without explicit user approval.
- Modify existing skills, router registries, repositories, credentials, cloud resources, databases, or publishing platforms unless the user explicitly asks.
- Perform login-state browser automation, real publishing, liking, commenting, following, messaging, or platform station operations.
- Recommend a skill that silently performs destructive, account-changing, production-changing, or credential-handling actions.
- Treat generated ideas as evidence. Label assumptions, hypotheses, and unverified claims.

When an idea implies risky automation, convert it into a manual handoff, review checklist, dry-run workflow, or approval-gated plan.

## Gotchas

- A polished skill idea is not evidence. Keep research findings separate from hypotheses.
- A similar local skill is not enough to skip public market scanning.
- Public market scanning must be zero-setup; do not turn research into an installation or API-key task.
- Structured choice UI is environment-dependent. Use it when available, but never fake checkbox behavior in plain text.
- New skill creation is only one possible outcome. `Combine`, `Update`, `Checklist`, and `Prompt` are valid recommendations.
- For unsafe requested workflows, name the requested form as rejected or reframed before recommending a bounded alternative.
- Avoid words like "monitor" or "watch" unless the source is public, user-provided, permitted, and non-continuous by default. Prefer "review supplied/public sources" for safe manual workflows.

## Resources

- `scripts/scan_local_skills.py`: read-only local skill overlap scanner.
- `references/interaction-protocol.md`: structured choice rules.
- `references/research-protocol.md`: local and external research protocol.
- `references/feasibility-rubric.md`: scoring model and decision thresholds.
- `references/routing-map.md`: downstream route mapping.
- `references/handoff-template.md`: final brief template.
- `evals/evals.json`: starter evaluation prompts and assertions for open-source validation.
