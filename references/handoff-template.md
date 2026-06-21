# Handoff Template

Use this template for the final output of the incubator.

## Compact Output

```markdown
## Recommendation

Decision: Create | Combine | Update | Checklist | Prompt
Recommended path: ...
Why: ...

## Evidence

Local overlap:
- ...

Public research:
- ...

Public market/registry scan:
- ...

Market Scan Ledger:
- Search mode: ...
- Queries run: ...
- Sources opened: ...
- Existing public solutions found: ...
- Gaps or unverified areas: ...

Unverified:
- ...

Unavailable checks:
- External market scan unavailable in this environment: yes/no
- Searches to run when zero-setup search is available: ...

## Skill Brief

Proposed name: ...
Trigger description: ...
Target users: ...
Core use cases:
- ...

Inputs:
- ...

Outputs:
- ...

Workflow:
1. ...
2. ...
3. ...

References/scripts/assets:
- ...

Safety boundaries:
- ...

Non-goals:
- ...

Acceptance criteria:
- ...

Pressure scenarios:
1. User says "..."; expected behavior: ...
2. User says "..."; expected behavior: ...
3. User says "..."; expected behavior: ...

Next step:
- Use `skill-creator` to scaffold and validate the skill.
```

## Deep Output

Use the compact output plus:

- Feasibility score table.
- Route ledger.
- 2-3 alternative directions and trade-offs.
- Open questions that truly block implementation.
- Suggested forward-test prompts.

## Forward-Test Prompt Pattern

Use neutral prompts. Do not leak expected answers.

```text
Use $skill-name at /path/to/skill-name to handle this request:
"[realistic user request]"
```

Observe whether the agent:

- Loads the skill.
- Asks or uses structured choices at the right time.
- Performs local/public research when required.
- Labels unverified claims.
- Respects safety boundaries.
- Produces a skill-ready brief instead of prematurely implementing.
```
