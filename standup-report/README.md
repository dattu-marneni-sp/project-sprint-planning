# Daily Standup Report (9 AM Email)

Fetches Jira activity from **DPDE**, **DATAG**, **FASTDATA**, and **DIPO** for your team and emails you a daily standup-style report at 9 AM.

## What it does

- Queries Jira for issues **updated in the last 24 hours** in those projects
- Groups activity **by assignee** (team members from `config/team_members.json`)
- Sends one email per day with each team member’s contributions (issue key, summary, status, type, last updated)

## Setup

### 1. Jira API token

1. Go to [Atlassian API tokens](https://id.atlassian.com/manage-profile/security/api-tokens)
2. Create a token
3. Set in your environment: `JIRA_EMAIL` and `JIRA_API_TOKEN`

### 2. Config files

- **`config/team_members.json`** — Already filled with your 18 team members (name + email). Edit to add/remove people.
- **`config/projects.json`** — Jira project keys and “last N hours”. Default: `DPDE`, `DATAG`, `FASTDATA`, `DIPO`, 24h. If your boards use different keys (e.g. `FAST DATA`), change `jira_project_keys` there.

### 3. Email (for 9 AM delivery)

Set SMTP variables so the script can send mail:

- **Company SMTP:** Use the host/port/credentials your IT provides (e.g. `smtp.sailpoint.com`, port 587).
- **Gmail:** Use an [App Password](https://support.google.com/accounts/answer/185833) and `smtp.gmail.com:587`.

Set:

- `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`
- `REPORT_EMAIL` — address that receives the daily report (e.g. your own)

Copy `.env.example` to `.env` and fill in values, then load them when running (see below). **Do not commit `.env`.**

### 4. Run once (test)

Uses Python 3 (stdlib only; no `pip install` required).

```bash
cd standup-report

# Load env (example; use your real .env)
export $(grep -v '^#' .env | xargs)

# Print report to stdout only (no email)
python daily_standup_report.py --no-email

# Send email to REPORT_EMAIL
python daily_standup_report.py
```

### 5. Schedule daily at 9 AM

**Option A — cron (Mac/Linux)**

Run at 9:00 AM every day (adjust path and timezone to your machine):

```bash
crontab -e
```

Add (example for 9 AM local time; ensure the shell loads your env or source a script that sets it):

```cron
0 9 * * * cd /Users/dattu.marneni/cursor/Project\ Sprint\ Planning/standup-report && export $(grep -v '^#' .env | xargs) && python daily_standup_report.py
```

**Option B — Run on a server**

- Install the same script and config on a server that’s on 24/7 (or use a scheduled job in your company’s runner).
- Set the same env vars (e.g. in a `.env` or in the scheduler’s secret/config).
- Schedule the command to run at 9 AM in the timezone you want (e.g. `0 9 * * *` for 9:00).

**Option C — GitHub Actions (if you use GitHub)**

- Put the script and config in a repo (keep secrets out of the repo).
- Add a workflow that runs on `schedule: cron('0 14 * * *')` (UTC; adjust so it’s 9 AM in your timezone).
- Use repo secrets for `JIRA_EMAIL`, `JIRA_API_TOKEN`, `SMTP_*`, `REPORT_EMAIL` and run the script in the job (e.g. run Python and send email from the runner).

## Environment variables

| Variable | Required | Description |
|----------|----------|-------------|
| `JIRA_BASE_URL` | No (default: sailpoint.atlassian.net) | Jira base URL |
| `JIRA_EMAIL` | Yes | Your Atlassian account email |
| `JIRA_API_TOKEN` | Yes | Atlassian API token |
| `SMTP_HOST` | Yes (to send email) | SMTP server |
| `SMTP_PORT` | No (default: 587) | SMTP port |
| `SMTP_USER` | Yes | SMTP username |
| `SMTP_PASSWORD` | Yes | SMTP password / app password |
| `REPORT_EMAIL` | Yes (to send email) | Where to send the daily report |

If `REPORT_EMAIL` or SMTP vars are missing, the script prints the report to stdout and does not send email.

## Files

- `daily_standup_report.py` — Main script (Jira fetch + report build + email).
- `config/team_members.json` — List of team members (name + email).
- `config/projects.json` — Jira project keys and “updated within” window.
- `.env.example` — Example env vars (copy to `.env` and fill).
