# Data Platform Support Handbook (Revised)

*Revised copy of the [Data Platform Support Handbook](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4043670624/Data+Platform+Support+Handbook), with improvements from Confluence practices, alerts fatigue workshop, and support runbook best practices.*

---

## Quick reference

| Need | Action |
|------|--------|
| **Ask for help** | Post in `#team-eng-saas-data-platform` (use threads); do **not** DM engineers or tag individuals. |
| **Report an issue / request work** | Create a **SAASIPS** Jira ticket for Data Platform (any ask > ~30 min or that could interrupt the team). |
| **Urgent escalation** | Add context in Jira, then in Slack use 🚨 and tag **Dan Sparks**, **Kevin Killens**, **Tricia Kaplan** as needed. Do not tag EMs in Jira for routing. |
| **Check status yourself** | Use **Data Platform self-service** Confluence docs and **Grafana** dashboards before opening a ticket. |
| **Weekly SAASIPS review** | On-call primary: review [SAASIPS Data Platform board](https://sailpoint.atlassian.net/jira/dashboards/22754); assign DataG tickets, move to backlog, add to Quarterly support epic, groom. |

---

## Who this is for

- Engineers across edge teams interacting with the Data Platform  
- Stakeholders needing platform support or enhancements  
- Engineers internal to Data Platform teams  
- TPMs, POs, and developers from edge teams needing platform support or status updates  
- Stakeholders requesting data platform features, debugging help, or access  

---

## Balancing support and strategic work

All Data Platform engineers are actively supporting **quarterly OKRs**, **strategic capabilities**, and **projects** alongside incoming support.

Support work — especially if unplanned or escalated outside the process — can interrupt sprints and delay committed initiatives.

### Common risks

- High volume of interrupt-driven work from edge teams  
- Informal asks that bypass prioritization and ticketing  
- Unclear urgency or business impact  

**Goal:** Balance reactive support and proactive capability building by improving how support is requested, triaged, and prioritized.

---

## Self-service first (reduce load and alert fatigue)

**Before** posting in Slack or creating a ticket:

1. **Confluence** — Check Data Platform self-service docs for setup, SDLC, and common issues.  
2. **Grafana** — Use relevant dashboards to verify behavior, errors, or pipeline state.  
3. **Runbooks / playbooks** — If your team has runbooks for known failures or operations, follow them first.

Using self-service reduces noise, speeds resolution, and keeps high-signal alerts and tickets actionable. This aligns with **alerts fatigue** best practices: fewer, better-defined requests mean better response and sustainable on-call.

---

## How to engage with Data Platform support

### Communication guidelines

- Use **`#team-eng-saas-data-platform`** for all support questions and requests.  
  - Use **threads** to keep discussions organized.  
- This keeps things **transparent**, **visible to the team**, and **easier to triage**.  
- Data Platform engineers **do not respond to DMs** unless necessary for privacy.  
- **Do not tag individual engineers** in Slack threads — it causes context switching and delays. EMs route work internally.  
- If an issue or question will interrupt the current team’s focus, **create a SAASIPS ticket** for Data Platform so it can be prioritized properly.

### Submitting a good support ticket

Create a **SAASIPS Jira ticket** for Data Platform for any task expected to take **&gt;30 minutes**. Any issue — Local Setup, Local SDLC, DEV failures, or PROD failures — should **start with a Jira ticket**. This enables tracking, assignment, and prioritization.

### Ticket template

- **Title:** Clear, one-line summary  
- **Description:** Problem, impact, relevant logs, recent changes, environment, when it started  
- **Priority:** Low / Medium / High (see priority framework below)  
- **Impact:** Teams affected, business risk  
- **Repro steps:** Optional but helpful  
- **Links:** DAGs, dashboards, logs, runbooks  

---

## How you can help

- **Avoid DMs** — use `#team-eng-saas-data-platform`.  
- **Write complete tickets** with the template above.  
- **Be available for follow-ups** so we can resolve without back-and-forth.  
- **Use self-service first:** Data Platform Confluence docs and Grafana dashboards where possible.  
- **Do not tag engineers** in Slack threads or Jira tickets; EMs reroute internally.  

---

## How support tickets are prioritized

We use a **priority framework** so support doesn’t overwhelm roadmap work and the most important issues get resolved quickly.

### Priority levels

| Priority | Description | Response target | Resolution target |
|----------|-------------|------------------|--------------------|
| **P0 – Urgent** | Production outage, pipeline failure, customer/data impact | < 4 business hours | 1 business day |
| **P1 – High** | Blocks delivery, high-priority dashboard broken, schema change needed for feature | < 1 business day | 1–2 business days |
| **P2 – Medium** | Normal enhancement, team not blocked but degraded experience | 1–2 business days | Current or next sprint |
| **P3 – Low** | Nice-to-have, general questions on Data Platform, long-term enhancement, no near-term impact | 2–3 business days | Backlog or future sprint |
| **P4 – Very low** | Nice-to-have, new feature requests from Data Platform | Quarter | Start with INTAKE form; considered in quarterly planning |

---

## Sprint-based support workflow

Data Platform teams run **2-week sprints**. Incoming support is triaged daily and slotted into the current or a future sprint based on impact and capacity.

---

## Ticket escalation guidelines

Tickets can be escalated for **same-sprint resolution** if they meet one or more of:

- Blocking production pipelines or dashboards  
- Tied to a product release or critical delivery date  
- Executive or compliance-related  

**To escalate:**

1. Add context to the Jira ticket.  
2. In Slack, use 🚨 and tag **Dan Sparks**, **Kevin Killens**, **Tricia Kaplan** as needed for DP attention. Tagging EMs in Jira does not drive routing; use Slack for urgent escalation.  

**Note:** Unplanned requests cannot override quarterly project commitments unless they meet P0/P1 urgency and are escalated through this process.

---

## Reducing alert fatigue and on-call health

Alerts and support channels can become noisy and reduce effectiveness. These practices help keep signals clear and on-call sustainable:

- **Self-service first** — Confluence, Grafana, and runbooks before Slack or tickets.  
- **Severity-based routing** — Use the priority framework (P0–P4) so only true urgencies get immediate escalation.  
- **One channel for support** — `#team-eng-saas-data-platform`; avoid duplicate DMs or other channels.  
- **Tickets for anything &gt;30 min** — Ensures work is tracked and triaged instead of ad-hoc pings.  
- **Runbooks for common issues** — Document frequent failures and fixes so teams can self-serve or follow steps before escalating.  
- **Avoid paging for low-severity** — Reserve pages/urgent escalation for P0/P1; use tickets and Slack for P2–P4.  

When in doubt, create a ticket with a clear priority and impact; the team will triage and respond within the targets above.

---

## How to work with support issues as a Data Platform engineer

When supporting edge teams:

1. **Establish clear communication** — Use the channel and threads; avoid ad-hoc DMs.  
2. **Triage and prioritize** — Use the priority framework and sprint capacity.  
3. **Gather complete context** — Request description, logs, environment, repro steps.  
4. **Collaborate transparently** — Keep updates in the ticket and channel.  
5. **Investigate and resolve** — Use runbooks and dashboards where they exist.  
6. **Document solutions** — Update runbooks or Confluence when you find recurring patterns.  
7. **Follow up and close the loop** — Confirm resolution and close the ticket.  

---

## SAASIPS tickets (weekly review)

**Applies to on-call primary engineers every week.** Review the [SAASIPS Data Platform board](https://sailpoint.atlassian.net/jira/dashboards/22754) weekly.

- Assign any **DataG** tickets to yourself.  
- Move them as DataG tickets to our backlog.  
- Add them to the **Quarterly support epic**.  
- Ensure they are discussed in the next grooming session.  

---

## SLAs for audit requests

For **Audit History** requests that go **beyond the 1 year** available in the app:

- **SLA:** 2–4 weeks depending on size and complexity of the request.  

---

## Related resources

- **Original handbook:** [Data Platform Support Handbook](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4043670624/Data+Platform+Support+Handbook)  
- **SAASIPS Data Platform board:** [Jira dashboard](https://sailpoint.atlassian.net/jira/dashboards/22754)  
- Data Platform Confluence space (self-service docs) and Grafana (dashboards) — use these before opening tickets or pinging the channel.  

---

*This revised handbook incorporates Confluence practices, alerts fatigue workshop principles, and support runbook best practices. Update this page as processes and contacts change.*
