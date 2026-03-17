#!/usr/bin/env python3
"""
Daily standup report: fetch Jira activity from DPDE, DATAG, FASTDATA, DIPO
for configured team members and send an email summary.

Usage:
  python daily_standup_report.py [--no-email]   # --no-email prints to stdout only

Environment:
  JIRA_BASE_URL   e.g. https://sailpoint.atlassian.net
  JIRA_EMAIL      your Atlassian account email
  JIRA_API_TOKEN  Atlassian API token (atlassian.com/security/api-tokens)
  SMTP_HOST       e.g. smtp.gmail.com or company SMTP
  SMTP_PORT       e.g. 587
  SMTP_USER       SMTP username (often same as email)
  SMTP_PASSWORD   SMTP password or app password
  REPORT_EMAIL    recipient email (e.g. your address for 9 AM report)
"""

import argparse
import json
import os
import smtplib
import sys
from datetime import datetime, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from base64 import b64encode

# -----------------------------------------------------------------------------
# Config
# -----------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_DIR = SCRIPT_DIR / "config"


def load_json(path: Path) -> dict | list:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_team_members() -> list[dict]:
    path = CONFIG_DIR / "team_members.json"
    if not path.exists():
        raise FileNotFoundError(f"Team list not found: {path}")
    return load_json(path)


def get_project_config() -> dict:
    path = CONFIG_DIR / "projects.json"
    if not path.exists():
        return {"jira_project_keys": ["DPDE", "DATAG", "FASTDATA", "DIPO"], "updated_within_hours": 24}
    return load_json(path)


# -----------------------------------------------------------------------------
# Jira API
# -----------------------------------------------------------------------------
def jira_search(
    base_url: str,
    email: str,
    api_token: str,
    jql: str,
    fields: list[str] | None = None,
    max_results: int = 100,
) -> list[dict]:
    base_url = base_url.rstrip("/")
    if not base_url.startswith("https://"):
        base_url = "https://" + base_url
    url = f"{base_url}/rest/api/3/search"
    params = {"jql": jql, "maxResults": max_results}
    if fields:
        params["fields"] = ",".join(fields)
    req = Request(f"{url}?{urlencode(params)}", method="GET")
    req.add_header("Accept", "application/json")
    req.add_header("Content-Type", "application/json")
    credentials = b64encode(f"{email}:{api_token}".encode()).decode()
    req.add_header("Authorization", f"Basic {credentials}")
    with urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode())
    return data.get("issues", [])


# -----------------------------------------------------------------------------
# Report building
# -----------------------------------------------------------------------------
def fetch_standup_issues(
    base_url: str,
    email: str,
    api_token: str,
    project_keys: list[str],
    updated_within_hours: int,
) -> list[dict]:
    projects = ",".join(project_keys)
    jql = f"project in ({projects}) AND updated >= -{updated_within_hours}h ORDER BY updated DESC"
    fields = ["summary", "status", "assignee", "reporter", "updated", "issuetype", "key"]
    return jira_search(base_url, email, api_token, jql, fields=fields, max_results=200)


def group_issues_by_assignee(issues: list[dict], team_emails: set[str]) -> dict[str, list[dict]]:
    by_assignee: dict[str, list[dict]] = {}
    for issue in issues:
        assignee = issue.get("fields", {}).get("assignee")
        if assignee:
            email = (assignee.get("emailAddress") or "").lower()
            name = assignee.get("displayName") or email
        else:
            email = ""
            name = "Unassigned"
        if team_emails and email not in team_emails:
            continue
        key = email or "unassigned"
        if key not in by_assignee:
            by_assignee[key] = []
        by_assignee[key].append({"name": name, "issue": issue})
    return by_assignee


def issue_line(entry: dict) -> str:
    fields = entry["issue"].get("fields", {})
    key = entry["issue"].get("key", "?")
    summary = (fields.get("summary") or "").strip() or "(no summary)"
    status = (fields.get("status", {}).get("name") or "").strip()
    itype = (fields.get("issuetype", {}).get("name") or "").strip()
    updated = fields.get("updated") or ""
    if updated:
        # Show first part of ISO timestamp (e.g. 2025-03-14T12:00)
        updated = updated.replace("T", " ")[:16]
    return f"  • [{key}] {summary} — {status} ({itype}) updated {updated}"


def build_report_text(by_assignee: dict[str, list[dict]], team_members: list[dict]) -> str:
    team_emails = {m["email"].lower() for m in team_members}
    lines = [
        "Daily Standup Report — Jira Activity (last 24h)",
        "=" * 50,
        f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
    ]
    # Order: team members first (by config order), then others
    seen = set()
    for m in team_members:
        email = m["email"].lower()
        name = m["name"]
        if email in by_assignee:
            seen.add(email)
            lines.append(f"\n{name} ({email})")
            lines.append("-" * 40)
            for entry in by_assignee[email]:
                lines.append(issue_line(entry))
            lines.append("")
    for email, entries in by_assignee.items():
        if email in seen or email == "unassigned":
            continue
        name = entries[0]["name"] if entries else email
        lines.append(f"\n{name} ({email})")
        lines.append("-" * 40)
        for entry in entries:
            lines.append(issue_line(entry))
        lines.append("")
    if "unassigned" in by_assignee:
        lines.append("\nUnassigned")
        lines.append("-" * 40)
        for entry in by_assignee["unassigned"]:
            lines.append(issue_line(entry))
    return "\n".join(lines)


def build_report_html(by_assignee: dict[str, list[dict]], team_members: list[dict]) -> str:
    team_emails = {m["email"].lower() for m in team_members}
    body_parts = [
        "<h2>Daily Standup Report — Jira Activity (last 24h)</h2>",
        f"<p>Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}</p>",
        "<hr/>",
    ]
    for m in team_members:
        email = m["email"].lower()
        name = m["name"]
        if email not in by_assignee:
            continue
        body_parts.append(f"<h3>{name}</h3>")
        body_parts.append("<ul>")
        for entry in by_assignee[email]:
            fields = entry["issue"].get("fields", {})
            key = entry["issue"].get("key", "?")
            summary = (fields.get("summary") or "").strip() or "(no summary)"
            status = (fields.get("status", {}).get("name") or "")
            itype = (fields.get("issuetype", {}).get("name") or "")
            body_parts.append(f"<li><strong>[{key}]</strong> {summary} — {status} ({itype})</li>")
        body_parts.append("</ul>")
    return "<html><body>" + "\n".join(body_parts) + "</body></html>"


# -----------------------------------------------------------------------------
# Email
# -----------------------------------------------------------------------------
def send_email(
    to_email: str,
    subject: str,
    body_text: str,
    body_html: str | None = None,
) -> None:
    host = os.environ.get("SMTP_HOST")
    port = int(os.environ.get("SMTP_PORT", "587"))
    user = os.environ.get("SMTP_USER")
    password = os.environ.get("SMTP_PASSWORD")
    if not all([host, user, password]):
        raise ValueError("Set SMTP_HOST, SMTP_USER, SMTP_PASSWORD (and optionally SMTP_PORT) to send email")
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_email
    msg.attach(MIMEText(body_text, "plain"))
    if body_html:
        msg.attach(MIMEText(body_html, "html"))
    with smtplib.SMTP(host, port) as s:
        s.starttls()
        s.login(user, password)
        s.sendmail(user, [to_email], msg.as_string())


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def main() -> int:
    parser = argparse.ArgumentParser(description="Daily standup report from Jira")
    parser.add_argument("--no-email", action="store_true", help="Print report to stdout only, do not send email")
    args = parser.parse_args()

    base_url = os.environ.get("JIRA_BASE_URL", "https://sailpoint.atlassian.net")
    jira_email = os.environ.get("JIRA_EMAIL")
    jira_token = os.environ.get("JIRA_API_TOKEN")
    if not jira_email or not jira_token:
        print("Set JIRA_EMAIL and JIRA_API_TOKEN (and optionally JIRA_BASE_URL).", file=sys.stderr)
        return 1

    team_members = get_team_members()
    team_emails = {m["email"].lower() for m in team_members}
    project_config = get_project_config()
    project_keys = project_config.get("jira_project_keys", ["DPDE", "DATAG", "FASTDATA", "DIPO"])
    updated_hours = project_config.get("updated_within_hours", 24)

    issues = fetch_standup_issues(base_url, jira_email, jira_token, project_keys, updated_hours)
    by_assignee = group_issues_by_assignee(issues, team_emails)
    body_text = build_report_text(by_assignee, team_members)
    body_html = build_report_html(by_assignee, team_members)

    subject = f"Daily Standup Report — {datetime.now(timezone.utc).strftime('%Y-%m-%d')}"

    if args.no_email:
        print(body_text)
        return 0

    report_email = os.environ.get("REPORT_EMAIL")
    if not report_email:
        print("REPORT_EMAIL not set; printing report to stdout.", file=sys.stderr)
        print(body_text)
        return 0

    try:
        send_email(report_email, subject, body_text, body_html)
        print(f"Report sent to {report_email}.", file=sys.stderr)
    except Exception as e:
        print(f"Failed to send email: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
