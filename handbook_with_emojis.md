# 📘 Data Platform Support Handbook (Revised)

_Revised copy of the [Data Platform Support Handbook](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4043670624), with improvements from Confluence practices, alerts fatigue workshop, and support runbook best practices._

---

## 📋 Quick reference

| Need | Action |
|------|--------|
| 💬 **Ask for help** | Post in `#team-eng-saas-data-platform` (use threads). Do **not** DM engineers or tag individuals. Use: @data-engineering-primary-oncall, @data-engineering-secondary-oncall-one, @data-engineering-secondary-oncall-two. |
| 🎫 **Report an issue / request work** | Create a [**SAASIPS** Jira ticket](https://sailpoint.atlassian.net/wiki/spaces/data/pages/2908619831) for Data Platform (any ask > ~30 min or that could interrupt the team). |
| 🚨 **Urgent escalation** | Add context in Jira, then in Slack use 🚨 and tag **Dattu Marneni**, **Jon Lees**, **Tricia Kaplan** as needed. |
| 🔍 **Check status yourself** | Use [Data Platform service catalog](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4077127140) and [Grafana dashboards](https://sailpoint.grafana.net/dashboards/f/cezckrvzkamf4b/?orgId=1) before opening a ticket. |
| 📅 **Weekly SAASIPS review** | On-call primary: review [SAASIPS Data Platform board](https://sailpoint.atlassian.net/jira/dashboards/22754); assign DPDE tickets, move to backlog, add to Quarterly support epic, groom. |

---

## 👥 Who this is for

Engineers (edge and Data Platform), stakeholders, TPMs, POs, and developers needing Data Platform support, status updates, features, debugging, or access.

---

## ⚖️ Balancing support and strategic work

All Data Platform engineers support **quarterly OKRs**, **strategic capabilities**, and **projects** alongside incoming support. Unplanned or informal support can interrupt sprints.

> ⚠️ **Risks:** High interrupt-driven volume; asks that bypass ticketing; unclear urgency.

> 🎯 **Goal:** Balance reactive support and proactive delivery by improving how support is requested, triaged, and prioritized.

---

## 💬 How to engage

**Communication:** Use `#team-eng-saas-data-platform` and **threads**. Do not DM or tag individual engineers; EMs route internally. If work could interrupt the team, create a SAASIPS ticket first.

**Ticket (any task >30 min — Local Setup, SDLC, DEV/PROD):** Create a [SAASIPS ticket](https://sailpoint.atlassian.net/wiki/spaces/data/pages/2908619831). **Template:** Title (clear summary); Description (problem, impact, logs, environment, when it started); Priority (see table below); Impact (teams, business risk); Repro steps; Links (DAGs, dashboards, logs, runbooks).

---

## 📊 Priority and escalation

| Priority | Description | Response | Resolution |
|----------|-------------|----------|-------------|
| 🔴 **P0** | Production outage, pipeline failure, customer/data impact | < 4 hr | 1 day |
| 🟠 **P1** | Blocks delivery, critical dashboard/schema | < 1 day | 1–2 days |
| 🟡 **P2** | Normal enhancement, degraded experience | 1–2 days | Current/next sprint |
| 🟢 **P3** | Nice-to-have, questions, long-term | 2–3 days | Backlog |
| ⚪ **P4** | New feature requests | Quarter | INTAKE + quarterly planning |

> 🚨 **Escalation (same-sprint resolution):** When blocking production, tied to release/critical date, or executive/compliance — add context in Jira, then in Slack use 🚨 and tag **Dattu Marneni**, **Jon Lees**, **Tricia Kaplan**. Unplanned work cannot override quarterly commitments unless P0/P1 and escalated.

**Workflow:** Data Platform runs **2-week sprints**; support is triaged daily and slotted by impact and capacity.

---

## 🔔 Reducing alert fatigue and on-call health

- 🔍 **Self-service first** — [Service catalog](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4077127140) and [Grafana](https://sailpoint.grafana.net/dashboards/f/cezckrvzkamf4b/?orgId=1) (see Quick reference) before Slack or tickets.
- 📊 **Severity-based routing** — Use P0–P4; reserve immediate escalation for P0/P1 only.
- 📖 **Runbooks** — Document common failures and fixes so teams can self-serve before escalating.
- 🔕 **Avoid paging for low-severity** — Use tickets and Slack for P2–P4.

---

## 👷 Data Platform engineer: working support issues

1. **Triage and prioritize** — Use the priority table and sprint capacity.
2. **Gather context** — Description, logs, environment, repro steps.
3. **Collaborate in the open** — Updates in the ticket and channel.
4. **Investigate** — Use runbooks and dashboards where they exist.
5. **Document** — Update runbooks or Confluence for recurring patterns.
6. **Close the loop** — Confirm resolution and close the ticket.

---

## 📅 SAASIPS weekly review

On-call primary: review [SAASIPS Data Platform board](https://sailpoint.atlassian.net/jira/dashboards/22754) weekly. Assign DPDE tickets to yourself, move to backlog, add to Quarterly support epic, ensure grooming.

---

## 📜 Audit requests

Audit History beyond 1 year in app: **2–4 weeks** depending on size and complexity.

---

## 🔗 Related resources

- [Data Platform Support Handbook](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4043670624) (original)
- [SAASIPS Data Platform board](https://sailpoint.atlassian.net/jira/dashboards/22754)
- [Data Platform service catalog](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4077127140) and [Grafana](https://sailpoint.grafana.net/dashboards/f/cezckrvzkamf4b/?orgId=1)

---

_Revised handbook: Confluence practices, alerts fatigue workshop, support runbook best practices._
