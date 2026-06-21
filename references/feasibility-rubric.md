# Feasibility Rubric

Use this rubric before recommending a new skill.

## Scorecard

Score each dimension from 0 to 2.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Reuse frequency | One-off | Occasional | Repeated across projects |
| Distinctness | Covered by existing skill | Needs minor router/update | Clear new capability |
| Process complexity | Simple prompt | Checklist | Multi-stage workflow |
| Evidence need | Opinion-only | Some retrieval | Requires systematic local/public research |
| Verifiability | Hard to test | Some examples | Clear pressure scenarios |
| Resource fit | No reusable resources | References useful | Scripts/templates/references clearly useful |
| Safety clarity | Risky/unclear | Can be bounded | Strong approval/manual boundaries |
| Progressive disclosure | Bloated or vague | Some split possible | Lean SKILL.md plus focused resources |

Maximum score: 16.

## Decision Thresholds

- `12-16`: Create a new skill or open-source skill package.
- `8-11`: Consider updating an existing skill, router, or creating a lightweight helper.
- `4-7`: Use an existing skill combination, checklist, or project rule.
- `0-3`: Keep it as a prompt or one-off conversation.

## Required Gates

Even with a high score, do not create a new skill unless:

- The core behavior can be described in one sentence.
- The triggering conditions are concrete.
- The skill has explicit non-goals.
- At least three pressure scenarios can test whether agents follow it.
- External claims are sourced or labeled unverified.

## Common Failure Modes

| Failure | Symptom | Fix |
|---|---|---|
| Over-broad skill | It claims to do strategy, coding, publishing, and execution all at once | Split into incubator plus downstream skills |
| Duplicate skill | Existing local skill already covers 80% | Update router or compose skills |
| No verification | Output is only a polished plan | Add pressure scenarios and acceptance criteria |
| Unsafe automation | It implies account, production, or credential writes | Add manual handoff or approval gate |
| Context bloat | SKILL.md contains every example and route table | Move details into references |

## Recommendation Language

Use one of:

- `Create`: new skill is justified.
- `Combine`: use existing skills in sequence.
- `Update`: improve an existing skill or router.
- `Checklist`: keep as reusable instructions outside the skill system.
- `Prompt`: handle as a one-off request.
