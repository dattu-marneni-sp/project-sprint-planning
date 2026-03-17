# AI Chief-of-Staff for Data Engineering

Named AI agents that support engineering ceremonies with **source-linked outputs**. Agents propose; humans decide.

## Contents

| File | Purpose |
|------|---------|
| **PLAN.md** | Full plan: ticket schema, 5 agents, cadence (daily → quarterly), data sources (Jira, GitHub, Rootly, Confluence), guardrails, implementation order |
| **PROMPTS_AND_TEMPLATES.md** | Copy-paste prompts and output templates for Standup Synthesizer, Backlog Curator, Sprint Planner, Retro Analyst, Quarterly Planner |

## Stack

- **Jira** — DPDE, DATAG, FASTDATA, DIPO (sailpoint.atlassian.net)
- **GitHub** — PRs, merges, velocity
- **Rootly** — Incidents for retros
- **Confluence** — Goals, specs, roadmaps
- **Grafana** — Optional (toil, SLOs)

## Agents (narrow jobs)

1. **Backlog Curator** — Grooming packet: stale, duplicates, missing AC, dependency conflicts
2. **Sprint Planner** — Sprint goal + Plan A/B/C + dependency map + risks
3. **Standup Synthesizer** — Daily summary + blockers + escalations (extends `../standup-report/`)
4. **Retro Analyst** — Metrics + themes + max 3 action items
5. **Quarterly Planner** — Initiative options, staffing scenarios, risks; then roadmap + epic skeletons

## Guardrails

- Agents only **propose**; humans approve
- **1-page briefs**; max 3 options / 3 retro actions
- **Citations required** — no link ⇒ suggestion, not fact

Start with **PLAN.md**, then use **PROMPTS_AND_TEMPLATES.md** when running each ceremony.
