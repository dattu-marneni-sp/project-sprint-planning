# Atlan Dev: Groups vs Personas Classification

**Definitions (Atlan):**
- **Groups** = Organizational units that organize users (from IdP/SSO or Atlan). Used for membership and as inputs to personas.
- **Personas** = Role-based access constructs. You assign **groups** (or users) to a **persona**; the persona’s policies define what those users can see and do (metadata, data, glossary).

---

## Classification Table

| Atlan Group (name) | Type | Suggested Persona | Notes |
|--------------------|------|-------------------|--------|
| **defaultgroup** | Group | **Consumer** or **All Users** | 76 members; typically “everyone” in workspace. Use for base/default persona. |
| **datag** | Group | **Data Governance / Data Engineer** | 8 members; Data Governance team. |
| **data_stewards** | Group | **Data Steward** | Role-aligned; assign to Data Steward persona. |
| **data_governance** | Group | **Data Governance** | Assign to Data Governance persona. |
| **data-science** | Group | **Analyst** or **Data Scientist** | Assign to Analyst/Data Scientist persona. |
| **dipo** | Group | **Data Engineer** or **Pipeline Owner** | DIPO = Data In / Pipeline; engineering. |
| **fast-data** | Group | **Data Engineer** | Likely streaming/fast-data team. |
| **cam-data-engineering** | Group | **Data Engineer** | CAM Data Engineering team. |
| **arm-developers** | Group | **Developer** or **Data Engineer** | Dev/engineering. |
| **mlops** | Group | **Data Engineer** or **ML Engineer** | MLOps role. |
| **itgroup** | Group | **Admin** or **IT** | 2 members; IT/admin access. |
| **app-onboarding** | Group | **Developer** or **Consumer** | App onboarding; could be Developer or broad Consumer. |
| **code-owners-connectivity-insights** | Group | **Data Owner** or **Developer** | Code/asset ownership. |
| **masala** | Group | (Decide per use) | Name-based; map after clarifying team. |
| **maslytest** | Group | **Developer** or **Tester** | Likely test/dev. |
| **moonshot** | Group | (Decide per use) | Map after clarifying team. |
| **notifications-and-approvals-services** | Group | **Developer** or **Admin** | Service/backend team. |
| **saas-ips-fr8** | Group | **Data Engineer** or **Developer** | Product/team-specific. |
| **scrum-account-and-identity-management** | Group | **Developer** / **Data Engineer** | Scrum team. |
| **scrum-data-governance** | Group | **Data Governance** | Scrum team. |
| **scrum-denali** | Group | **Developer** / **Data Engineer** | Scrum team. |
| **scrum-platform-data-presentation** | Group | **Analyst** / **Developer** | Scrum team. |
| **scrum-sage** | Group | **Developer** / **Data Engineer** | Scrum team. |
| **scrum-salt** | Group | **Developer** / **Data Engineer** | Scrum team. |
| **scrum-tarragon** | Group | **Developer** / **Data Engineer** | Scrum team. |
| **scrum-wasabi** | Group | **Developer** / **Data Engineer** | Scrum team. |
| **adi** | Group | (Decide per use) | Map after clarifying team. |

---

## Suggested Personas to Create in Atlan

Create these **personas** in Atlan and assign the groups above as needed:

| Persona | Purpose | Typical groups to assign |
|---------|---------|---------------------------|
| **Consumer** | Read-only discovery, limited metadata | defaultgroup, app-onboarding |
| **Data Steward** | Curate metadata, terms, quality | data_stewards, data_governance |
| **Data Governance** | Governance, policies, certifications | data_governance, datag, scrum-data-governance |
| **Data Engineer** | Build pipelines, technical metadata | datag, dipo, fast-data, cam-data-engineering, arm-developers, mlops, scrum-* (as needed) |
| **Analyst** | Query, preview, business metadata | data-science, scrum-platform-data-presentation |
| **Data Scientist** | Analytics, ML assets | data-science, mlops |
| **Developer** | Code, connectors, dev assets | arm-developers, app-onboarding, code-owners-*, maslytest, scrum-* |
| **Data Owner** | Own domains/products, certify | code-owners-connectivity-insights, (domain-specific groups) |
| **Admin / IT** | Admin and support | itgroup |

---

## How to Use This in Atlan

1. **Groups** – No change; these remain your Atlan/IdP groups.
2. **Personas** – In **Governance → Access → Personas**:
   - Create the personas listed above (or merge into your existing ones).
   - For each persona, add the **groups** from the “Suggested Persona” column.
   - Attach **metadata**, **data**, and **glossary** policies per role.
3. **Revisit** – Adjust which groups map to which persona based on actual access and team structure.

---

## Summary

- **27 groups** in Atlan dev; all are **Groups** (organizational).
- **9 suggested Personas** to define in Atlan; assign groups to them for role-based access and personalization.
- **defaultgroup** (76 users) is the main “everyone” group; typically assigned to a broad **Consumer** (or **All Users**) persona.
