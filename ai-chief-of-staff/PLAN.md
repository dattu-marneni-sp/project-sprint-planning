# AI Chief-of-Staff for Data Engineering — Plan

**Purpose:** Named AI agents that support engineering ceremonies with **source-linked outputs** (every claim links to a ticket, PR, or thread). Agents propose; humans decide.

**Stack:** Jira (DPDE, DATAG, FASTDATA, DIPO) · GitHub · Rootly (incidents) · Confluence · Grafana

---

## 1. Standard inputs (predictable ticket schema)

Every ticket must follow a **consistent schema** so agents can parse and reason. Required/canonical fields:

| Field | Purpose | Example |
|-------|---------|--------|
| **Problem** | What’s broken or what opportunity we’re addressing | "Ingestion latency > SLA for source X" |
| **Outcome** | Desired result; how we know we’re done | "P95 < 5 min; dashboard green" |
| **AC** (Acceptance Criteria) | Testable conditions for “done” | "1. Backfill completes 2. Alert fires if > 5 min" |
| **Dependencies** | Blockers (other tickets, teams, systems) | "DATAG-123, Platform API v2" |
| **Risk** | What could go wrong or is uncertain | "Schema change may break downstream" |
| **Sizing confidence** | Low / Medium / High | "High — similar to DATAG-456" |

**Where it lives:** Jira custom fields or Confluence template. Agents assume this schema when reading tickets; Backlog Curator flags missing/incomplete fields.

---

## 2. Named agents (narrow jobs, reliable > “one agent does all”)

| Agent | Job | Primary data | Output rule |
|-------|-----|--------------|-------------|
| **Backlog Curator** | Stale items, duplicates, missing AC, dependency conflicts | Jira backlog, Confluence | Grooming packet; every item linked to ticket(s) |
| **Sprint Planner** | Sprint goal + 2–3 scope options by capacity/priority | Jira backlog + capacity, GitHub velocity | Plan A/B/C + dependency map + “what could blow sprint” |
| **Standup Synthesizer** | Async updates, blockers, follow-ups | Jira transitions, GitHub PRs/merges, standup notes | 1-page summary + blockers (owner + next action) + escalations |
| **Retro Analyst** | Metrics, themes, action items | Jira cycle time, Rootly incidents, GitHub | 1-page retro + max 3 actions (owner + metric) |
| **Quarterly Planner** | Initiative options, milestones, staffing, risks | Jira epics, Confluence roadmaps, capacity | Option sets + risks + kill criteria; humans choose → agent turns into roadmap/epics |

**Principle:** One agent per ceremony type. Outputs are **proposals** with **citations**; no agent commits or approves.

---

## 3. How it maps to your cadence

### 3.1 Daily (async standup)

**Trigger:** Every morning (e.g. 9 AM), after people have posted updates.

**Data pulled:**
- **Jira:** Ticket transitions (status, assignee) in last 24h — projects DPDE, DATAG, FASTDATA, DIPO.
- **GitHub:** Yesterday’s PRs (opened/merged), main-branch commits.
- **Standup notes:** Thread/channel or form (e.g. Slack, Confluence, or structured form).

**Agent:** **Standup Synthesizer**

**Outputs (1-page brief):**
1. **Team summary** — Progress toward current sprint goal; link to sprint board / goal ticket.
2. **Blockers / risks** — Each with **owner**, **ticket/PR link**, **suggested next action**.
3. **Escalations** — What the EM needs to unblock (with links).

**Rule:** Every claim cites at least one ticket, PR, or thread. No citation ⇒ treat as suggestion, not fact.

---

### 3.2 Weekly grooming (e.g. 24h before meeting)

**Trigger:** 24 hours before grooming.

**Data pulled:**
- **Jira:** Backlog for DPDE, DATAG, FASTDATA, DIPO (candidates for next sprint).
- **Confluence:** Any linked specs or ADRs.

**Agent:** **Backlog Curator**

**Output: Grooming packet**
1. **Top candidates for next sprint** — Ranked; each with link to ticket.
2. **Missing “Definition of Ready”** — Missing or weak: AC, UX, perf, security, dependencies; list ticket keys.
3. **Suggested splits** — Tickets that are too large or ambiguous; link + short reason.
4. **Dependency conflicts** — Items blocked by others or blocking others; link both sides.

**In grooming:** Humans answer open questions; agent does **not** update Jira. Optionally, a human (or a follow-up “scribe” run) updates tickets from decisions.

---

### 3.3 Sprint planning (2-week sprint)

**Trigger:** Start of sprint (or 1 day before planning meeting).

**Data pulled:**
- **Jira:** Backlog, capacity (story points or capacity field), current sprint goal, dependencies.
- **GitHub:** Recent velocity (PR merge rate, optional).

**Agent:** **Sprint Planner**

**Output: 2–3 scope proposals**
- **Plan A (committed):** Fits capacity, meets sprint goal; ticket list with links.
- **Plan B (stretch):** Only if team is ahead; clear “if time” list.
- **Plan C (risk-reduction):** If key dependency slips; fallback scope.

Plus:
- **Dependency map** — Which tickets depend on what (links).
- **“What could blow up the sprint”** — Key risks/dependencies with ticket links.

**Rule:** Every scope item and risk cites a ticket or epic. Humans pick plan (or hybrid); agent does not commit.

---

### 3.4 Monthly retros

**Trigger:** End of month or last week of sprint.

**Data pulled:**
- **Jira:** Cycle time, throughput, WIP (e.g. from board filters or Jira reports).
- **Rootly:** Incidents in period; severity, resolution time.
- **GitHub:** Escaped defects (e.g. post-merge reverts/hotfixes), review latency if available.

**Agent:** **Retro Analyst**

**Outputs (1-page brief):**
1. **Trends** — Cycle time / throughput / WIP; escaped defects / incidents / toil hotspots (with links to incidents/tickets where relevant).
2. **Recurring blockers** — e.g. review latency, flaky tests, unclear AC; each with example ticket/link.
3. **Draft action items** — **Max 3;** each with **owner** and **measurable success metric**. Linked to retro doc or ticket.

**Rule:** No citation ⇒ suggestion only. Humans approve and assign owners.

---

### 3.5 Quarterly planning

**Trigger:** Before quarter start or quarterly planning session.

**Data pulled:**
- **Jira:** Epics, initiatives, current roadmap.
- **Confluence:** Strategy docs, capacity/headcount notes.
- **Jira + GitHub:** Team capacity and velocity trends.

**Agent:** **Quarterly Planner**

**Output: Option sets (not a single fixed plan)**
1. **Themes → initiatives → milestones** — 2–3 option sets with tradeoffs.
2. **Staffing scenarios** — Current team vs +/– headcount; impact on themes.
3. **Risks, dependencies, kill criteria** — Per option; linked to epics or Confluence.
4. **After human choice:** Agent turns decisions into **roadmap + epic/ticket skeletons** (with links).

**Rule:** Agents propose options; humans choose. All assertions linked to epic, Confluence page, or ticket.

---

## 4. Data sources and tooling

| Source | Use for | How agents get data |
|--------|---------|----------------------|
| **Jira** (sailpoint.atlassian.net) | Tickets, backlog, sprints, cycle time, dependencies | Jira REST API / MCP (search, issues, worklogs) |
| **GitHub** | PRs, merges, commits, review latency | GitHub API / MCP (PRs, commits by branch/author) |
| **Rootly** | Incidents, severity, resolution time | Rootly API / MCP (incidents in date range) |
| **Confluence** | Goals, specs, retros, quarterly docs | Confluence CQL / MCP (pages, spaces) |
| **Grafana** | Toil, SLOs (optional) | Grafana MCP / API (dashboards, alerts) |

**Ticket schema:** Enforce via Jira project configuration and/or Confluence template; Backlog Curator checks for Problem, Outcome, AC, Dependencies, Risk, Sizing confidence.

---

## 5. Guardrails (so it doesn’t become noise)

| Rule | How to enforce |
|------|----------------|
| **Agents only propose; humans approve** | No agent has write permission to commit to Jira/GitHub/Confluence without human approval (e.g. “propose” mode or copy-paste into tool). |
| **Limit output size** | 1-page briefs per ceremony; max 3 scope options (Sprint Planner); max 3 retro actions (Retro Analyst). |
| **Citations required** | Every factual claim includes link to ticket, PR, incident, or Confluence page. No link ⇒ label as “suggestion” not “fact.” |
| **Narrow agents** | One agent per ceremony; no single “does everything” agent. |

---

## 6. Practical starting prompt (AI Chief-of-Staff)

Use this as the **canonical prompt** when invoking the combined Sprint Planner + grooming view:

```text
Using Jira (projects DPDE, DATAG, FASTDATA, DIPO) and GitHub activity:
1. Draft the next sprint goal and 3 scope options (Plan A committed, Plan B stretch, Plan C risk-reduction).
2. Assume a 2-week sprint; list capacity constraints and identify dependencies and risks.
3. Produce a grooming packet for anything not Definition-of-Ready (missing AC, dependencies, risk, or sizing confidence).
4. Link every claim to a ticket, PR, or Confluence page. If you cannot link it, label it as a suggestion, not a fact.
```

---

## 7. Implementation order (suggested)

1. **Ticket schema** — Align Jira custom fields (or labels) with Problem, Outcome, AC, Dependencies, Risk, Sizing confidence; document in Confluence.
2. **Standup Synthesizer** — Extend existing daily standup script: Jira + GitHub → 1-page summary + blockers + escalations (already have Jira; add GitHub PRs).
3. **Backlog Curator** — Script or MCP-driven run 24h before grooming: JQL backlog → grooming packet (ranked candidates, missing DoR, splits, dependency conflicts).
4. **Sprint Planner** — Run at sprint start: backlog + capacity + goal → Plan A/B/C + dependency map + risks.
5. **Retro Analyst** — Monthly: Jira cycle/throughput + Rootly incidents + GitHub → 1-page retro + 3 action items.
6. **Quarterly Planner** — Quarterly: epics + Confluence + capacity → option sets → after human choice, roadmap + epic/ticket skeletons.

---

## 8. Where prompts and templates live

- **Reusable prompts** per ceremony: see `PROMPTS_AND_TEMPLATES.md` in this folder.
- **Config** for boards/projects: reuse `standup-report/config/projects.json` and team list where relevant; add GitHub repo list and Rootly config as needed.

---

*Document version: 1.0. Stack: Jira (DPDE, DATAG, FASTDATA, DIPO), GitHub, Rootly, Confluence, Grafana. Agents propose; humans decide; every claim linked to a source.*
