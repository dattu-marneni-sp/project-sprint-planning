# Q1 2026 Data Engineering – Team Contribution Summary

*Generated from the [Q1 2026 Data Engineering](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4774429091/Q1+2026+Data+Engineering) Confluence page and Jira (DATAG, SAASFD, DPDE, SAASD8NG) issues resolved in Q1 2026 (Jan–Mar 2026).*

**Note:** Contribution ranking is based on **Jira resolved** and (when filled) **Git/PR stats** only. The Confluence Q1 page lists names per epic as a **tech lead placeholder** — it is **not** used for ranking.

---

## Ranking methodology (adjusted criteria)

Combined contribution score uses only measurable delivery (no Confluence epic ownership):

| Factor | Weight | Source | How to get / fill |
|--------|--------|--------|-------------------|
| **Jira resolved** | 50% | Jira DATAG, SAASFD, DPDE, SAASD8NG | Resolved in Q1 2026; use Jira report or filter by resolution date. |
| **PRs merged** | 30% | GitHub/GitLab/Bitbucket | Repos tied to Data Engineering; filter by merge date Jan–Mar 2026. |
| **Commits** | 20% | Git / repo analytics | Same repos; author by email/name; filter by commit date Q1 2026. |

**Not used for ranking:** Confluence Q1 page “contributors” per epic — tech lead placeholder only.

**Optional (not in score):** PRs reviewed — useful for context; column in Git/PR table below.

**Normalization:** Each factor is normalized to 0–100 before applying weights. When Git/PR data is missing, ranking uses **Jira resolved only**.

---

## 1. Contribution ranking (Jira + Git/PR; no epic ownership)

Ranking below is by **Jira resolved** (sample of 100 issues in Q1). “On Q1 page” is reference only (tech lead placeholder), not used for score.

| Rank | Name | Jira resolved (sample) | On Q1 page (ref only) | Notes |
|------|------|-------------------------|------------------------|--------|
| 1 | **Carlos** | 8 | listed | DATAG, SAASD8NG; EDM, support |
| 2 | **Brian** | 2 | listed | SAASFD, DPDE; support |
| 3+ | _Others in sample_ | _see below_ | — | Camilo Rojas 29, Ajay Raut 26, Ashish Pandita 13, Amish Dhandhukia 9, Alvaro Portela 6, Bryan Jacobs 5 (from same Jira sample; add to table if in scope) |
| — | Sachit, Mark, Hitesh, Siva, ChiaoPing, Geremiah, Efe, Kavitha, Mayank, Prashant, Reza, Rusty, Kundana, Ethan, Rohan, Varun, Dattu, Derrick, Kelly | — | listed | On Q1 page as tech lead placeholder; rank by Jira + Git/PR when filled |

*Jira sample (100 issues, Q1 2026): Camilo Rojas 29, Ajay Raut 26, Ashish Pandita 13, Amish Dhandhukia 9, Carlos Roa 8, Alvaro Portela 6, Bryan Jacobs 5, Brian West 2, others 1 each. Pull full Jira report for complete ranking.*

---

## 1b. Git / PR stats (fill in to enable full ranking)

**How to fill:** Use your Data Engineering repos (e.g. GitHub org/repos), filter by **Jan 1 – Mar 31, 2026**. Suggested sources:

- **Commits:** `git shortlog -sn --since="2026-01-01" --until="2026-04-01"` per repo, or GitHub Insights → Contributors.
- **PRs merged:** GitHub Pull Requests → filter merged in date range; or API/export by author.
- **PRs reviewed:** GitHub "Reviewed" filter or API (optional).

Map by **author name or email** to the names below (add rows if needed). After filling, re-run the ranking using the methodology above (Jira 50% + PRs merged 30% + Commits 20%).

| Name | Commits (Q1) | PRs merged (Q1) | PRs reviewed (Q1) |
|------|----------------|-------------------|---------------------|
| Sachit | _fill_ | _fill_ | _fill_ |
| Mark | _fill_ | _fill_ | _fill_ |
| Hitesh | _fill_ | _fill_ | _fill_ |
| Siva | _fill_ | _fill_ | _fill_ |
| Carlos | _fill_ | _fill_ | _fill_ |
| ChiaoPing / Chiao | _fill_ | _fill_ | _fill_ |
| Geremiah | _fill_ | _fill_ | _fill_ |
| Efe | _fill_ | _fill_ | _fill_ |
| Kavitha | _fill_ | _fill_ | _fill_ |
| Brian | _fill_ | _fill_ | _fill_ |
| Mayank | _fill_ | _fill_ | _fill_ |
| Prashant | _fill_ | _fill_ | _fill_ |
| Reza | _fill_ | _fill_ | _fill_ |
| Rusty | _fill_ | _fill_ | _fill_ |
| Kundana | _fill_ | _fill_ | _fill_ |
| Ethan | _fill_ | _fill_ | _fill_ |
| Rohan | _fill_ | _fill_ | _fill_ |
| Varun | _fill_ | _fill_ | _fill_ |
| Dattu | _fill_ | _fill_ | _fill_ |
| Derrick | _fill_ | _fill_ | _fill_ |
| Kelly | _fill_ | _fill_ | _fill_ |
| Tricia Kaplan | _fill_ | _fill_ | _fill_ |
| _Add others (e.g. Ajay, Camilo, Ashish) if in scope_ | _fill_ | _fill_ | _fill_ |

**Combined score (when filled):** After filling the table, compute for each person:  
`Score = 0.50×(jira_norm) + 0.30×(PRs_merged_norm) + 0.20×(commits_norm)`, then sort by Score descending for the final **combined contribution rank**. (Epic ownership from Confluence is not used — tech lead placeholder only.)

---

## 2. Per–team member summary (reference only; from Q1 page — tech lead placeholder, not used for ranking)

### Sachit
- **Epics:** SAASD8NG-4973 (with Rusty), DPDE-357 (M – 6 weeks, cruising), SAASD8NG-5637 (with Ethan, Rohan), SAASD8NG-5553, plus 35+ DIPO epics (closure/repurpose/Q2 DPDE moves, Airflow, tech debt, support).
- **Themes:** Requester/DIPO ownership, DPDE migration, epic cleanup, Q2 planning.

### Mark
- **Epics:** DATAG-3307, DATAG-589, DATAG-2691, DATAG-586, DATAG-2680, DATAG-2760, DATAG-3535, DATAG-3860, SAASD8NG-1910, SAASD8NG-3986, SAASD8NG-4274, SAASD8NG-4501, SAASD8NG-4502, SAASD8NG-5554.
- **Themes:** Org-wide commits, DataG, tech debt, board moves, IDC/evolv.

### Hitesh
- **Epics:** SAASFD-2341 (with Mayank, Reza), SAASFD-2387, SAASFD-2388, SAASFD-2328, SAASFD-1911, SAASFD-1081 (with Mayank), SAASFD-130, SAASFD-1231, SAASFD-14, SAASFD-1523, SAASFD-1965, SAASD8NG-4274, SAASD8NG-4501, SAASD8NG-4502.
- **Themes:** SAASFD XL work, support, validation (e.g. Imran), FD epic cleanup.

### Siva
- **Epics:** SAASFD-2345, SAASFD-2498, SAASFD-2499, DATAG-589, DATAG-3387, DATAG-584, DATAG-2839, DATAG-3353, DATAG-3717, SAASD8NG-4274, SAASD8NG-4501, SAASD8NG-4502, SAASD8NG-5554.
- **Themes:** Org-wide commits #5 and #10/11, EDM/DataG, Q2 DPDE moves.

### Carlos
- **Epics:** DATAG-589, DATAG-2900, DATAG-3389, DATAG-3566 (support), SAASD8NG-4274, SAASD8NG-4501, SAASD8NG-4502.
- **Themes:** DataG, EDM, support; 8 issues resolved in Jira sample.

### ChiaoPing / Chiao
- **Epics:** DATAG-3387, DATAG-2900, DATAG-3389, DATAG-3649, DATAG-584, DATAG-2839.
- **Themes:** EDM v2, backward compatibility, Q1 closure, Q2 DPDE.

### Geremiah
- **Epics:** SAASFD-2396 (Q2), SAASFD-2399 (2 done, 1 blocked), SAASFD-2397 (with Efe), SAASFD-2401 (with Brian), SAASFD-2403 (Q2).
- **Themes:** Support across org-wide commits #3, #6, #7, #8.

### Efe
- **Epics:** SAASFD-2345, SAASFD-2498, SAASFD-2499, SAASFD-2397.
- **Themes:** Org-wide commits #5, support; spill into Q2.

### Kavitha
- **Epics:** SAASFD-2345, SAASFD-2498, SAASFD-2499.
- **Themes:** Org-wide commit #5; 4/3 commit dates.

### Brian
- **Epics:** SAASFD-2498, SAASFD-2401, DPDE-365 (support for Daniel and team).
- **Themes:** Support; 2 issues in Jira sample.

### Mayank
- **Epics:** SAASFD-2341 (with Hitesh, Reza), SAASFD-2394 (support), SAASFD-1081 (with Hitesh).
- **Themes:** XL org-wide commit, support.

### Prashant
- **Epics:** DATAG-3307 (with Mark), DATAG-3683, DATAG-3005 (can be closed).
- **Themes:** Org-wide commit #1.

### Reza
- **Epics:** SAASFD-2341, SAASD8NG-4741, SAASD8NG-1675.
- **Themes:** Org-wide commit, DIPO closure/repurpose.

### Rusty
- **Epics:** SAASD8NG-4973 (with Sachit), DPDE-358 (SM – 4 weeks, push in Sprint 2).
- **Themes:** Requester, DPDE.

### Kundana
- **Epics:** DATAG-3387, DATAG-2900.
- **Themes:** Org-wide commit #11; Q1 push.

### Ethan
- **Epics:** DPDE-462 (support), SAASD8NG-5637 (with Sachit, Rohan).
- **Themes:** Support; Sprint 2 push.

### Rohan
- **Epics:** SAASD8NG-5637 (with Sachit, Ethan).
- **Themes:** No LOE; 1 ticket pending, Sprint 2 push.

### Varun
- **Epics:** DATAG-4059 (2 of 3 on hold, 1 done).
- **Themes:** DataG.

### Dattu
- **Epics:** DATAG-1212 (can be closed).
- **Themes:** DataG; also maintained Q1 Data Engineering Confluence page and DataG/DIPO/FD epic sections.

### Derrick
- **Epics:** DATAG-2718 (move/close).
- **Themes:** DataG.

### Kelly
- **Epics:** SAASD8NG-1471 (with Sachit; can be closed).
- **Themes:** DIPO.

### Tricia Kaplan
- **Epics:** Multiple DATAG/SAASD8NG/SAASFD epics (ownership, closure, move to IDC/DPDE, tech debt, support).
- **Themes:** Cross-team epic hygiene, Q2 IDC/DPDE moves.

---

## 3. Data sources and limitations

- **Confluence:** [Q1 2026 Data Engineering](https://sailpoint.atlassian.net/wiki/spaces/data/pages/4774429091/Q1+2026+Data+Engineering) (Data space). Names per epic are **tech lead placeholders only** — not used for contribution ranking.
- **Jira:** Projects DATAG, SAASFD, DPDE, SAASD8NG; issues resolved 2026-01-01–2026-03-31; use full report for ranking. Sample of 100 issues used in table above.
- **Git / PR:** Not auto-pulled. Use the **Git/PR stats table** in section 1b; then apply **ranking methodology** (Jira 50%, PRs merged 30%, Commits 20%) for combined contribution rank.

---

*Summary created for Dattu Marneni’s personal space. Last updated from Confluence and Jira data available at generation time.*
