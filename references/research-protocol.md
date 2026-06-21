# Research Protocol

Use this reference to ground skill ideas in local and public evidence. Public market scanning is required for normal incubation unless the user explicitly asks for local-only analysis or the host agent environment lacks zero-setup browsing/search tools.

## Research Order

1. Restate the idea as search keywords and likely trigger phrases.
2. Scan local skills for overlap.
3. Search public sources for similar skills, tools, workflows, marketplace examples, and current platform constraints.
4. Search public skill registries, marketplaces, GitHub repositories, official examples, and adjacent workflow products for solutions to the same user scenario.
5. Read primary sources where possible: official docs, standards, repositories, papers, product documentation, or public marketplace pages.
6. Summarize evidence separately from judgment.
7. Mark unverified areas explicitly.

## Local Skill Scan

Prefer the bundled script when available:

```bash
python3 scripts/scan_local_skills.py "rough workflow idea" --roots /path/to/skills
```

If the script is unavailable, use fast text search over `SKILL.md` files.

Look for:

- Similar trigger descriptions.
- Existing routers that already cover the task.
- Downstream skills that can be composed.
- Skills that should be updated instead of creating a new one.

## Public Research

Search for:

- Existing agent skills or skill marketplaces.
- Similar open-source repositories or templates.
- Official platform/API docs.
- Safety or supply-chain concerns.
- Workflow examples from adjacent tools such as n8n, OpenClaw, Claude Code, Codex, browser automation, or content systems.

When current facts matter, browse or use an available host-provided search skill/tool. Do not rely on memory for recent platform features, marketplace state, API limits, or security claims.

## Zero-Setup Requirement

The public market scan must be executable by ordinary users in their current agent environment.

Allowed:

- Built-in browser/search tools.
- Installed search skills that already work in the host environment.
- Directly opening public URLs supplied by the user.
- Public official docs, GitHub pages, registries, and marketplace pages.

Not allowed as prerequisites:

- Asking the user for a search API key.
- Requiring paid search providers.
- Asking the user to create marketplace accounts.
- Asking the user to install a crawler, browser extension, MCP server, or database.
- Writing a custom scraper as the default research path.
- Using login-state pages, private accounts, or cookies for market scanning.

If no zero-setup browsing/search tool is available, do not invent results and do not ask the user to build infrastructure. Mark the section:

`external market scan: unavailable in this environment`

Then list the exact searches that should be run when a zero-setup search tool is available.

## Market And Registry Scan

For each scenario, run a public market scan that tries to answer:

- Does an existing skill already solve this user scenario?
- Is the closest public solution a skill, plugin, prompt pack, n8n workflow, browser automation script, CLI tool, SaaS feature, or documentation pattern?
- What parts of the scenario are solved, missing, risky, or over-automated?
- Is there enough differentiation to justify a new skill?
- Which existing public examples should influence triggers, boundaries, resources, or tests?

Search query patterns:

- `"[scenario keywords]" "SKILL.md"`
- `"[scenario keywords]" "Agent Skills"`
- `"[scenario keywords]" "Claude Code" skill`
- `"[scenario keywords]" Codex skill`
- `"[scenario keywords]" n8n workflow`
- `"[scenario keywords]" browser automation agent workflow`
- `site:github.com "[scenario keywords]" "SKILL.md"`
- `site:github.com "[scenario keywords]" "agent" "workflow"`

Prefer primary and inspectable sources:

- Official skill specifications and docs.
- Public GitHub repositories containing `SKILL.md`.
- Public marketplace or registry pages.
- Official product documentation for adjacent tools.
- Research or security papers when safety affects the recommendation.

Use secondary articles only to discover primary sources or to summarize ecosystem movement when primary sources are unavailable.

## Evidence Labels

Use these labels:

- `Verified`: backed by retrieved source, local file, or user-provided artifact.
- `Local evidence`: backed by local skill/code search only.
- `Hypothesis`: reasonable judgment without direct evidence.
- `Unverified`: external retrieval was unavailable or insufficient.

## Research Output

Return a compact table:

| Area | Evidence | Implication |
|---|---|---|
| Local overlap | Existing skill/router names | Reuse, update, combine, or create |
| Public market scan | Existing skills, repos, marketplaces, tools, or unverified | Reuse, differentiate, or avoid |
| Feasibility | Tool/API/docs evidence | Scope and risks |
| Safety | Risk evidence | Boundary or approval gate |

Also include a Market Scan Ledger:

```markdown
Market Scan Ledger:
- Search mode: host-provided web/search | user-provided URLs | unavailable in this environment
- Queries run: ...
- Sources opened: ...
- Existing public solutions found: ...
- Gaps or unverified areas: ...
```

If the scan is unavailable, fill the ledger with:

- `Search mode: unavailable in this environment`
- `Queries to run later: ...`
- `Sources opened: none`
- `Recommendation status: provisional`

## Red Lines

Do not fabricate source links, adoption numbers, marketplace findings, public examples, or tool capabilities.
Do not install third-party skill packages as part of research without explicit approval.
Do not browse login-only marketplaces or use account sessions unless the user explicitly asks and the platform policy allows it.
Do not require the user to configure API keys, accounts, crawlers, MCP servers, or local infrastructure before the incubator can produce a provisional brief.
Do not recommend creating a new skill before completing a public market scan, unless the final answer clearly states that external market scan was unavailable and the recommendation is provisional.
