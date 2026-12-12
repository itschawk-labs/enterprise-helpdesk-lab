# Milestone 1 Acceptance Report - Enterprise IT Service Desk Laboratory

**Company:** Northstar Technologies - LAB (fictional)
**Instance:** ServiceNow Personal Developer Instance, Brazil release
**Date:** 2026-12-09
**Scope:** Organizational structure, import configuration and enterprise population (employees, computers, infrastructure CIs, incidents, knowledge articles, service requests)
**Assessment:** **ACCEPTED - Milestone 1 complete**, with three documented platform behaviours (E67-X1 remediated, E68-X1 deferred to Milestone 2, E69-X1 preserved as native behaviour)

## 1. Deliverable status

| ID | Deliverable | Status | Evidence |
|---|---|---|---|
| D01 | Instance, admin access, local workspace and Git repository | Complete | PROJECT_STATUS.md |
| D02 | Pilot company import (Northstar Technologies - LAB) | Accepted | E08, E09, E10 |
| D03 | Five LAB departments linked to the company | Accepted | E11 |
| D04 | Six LAB assignment groups (type itil, no email) | Accepted | E12 |
| D05 | Import configuration: 5 staging tables, 6 transform maps with guard scripts, CMDB identification (IRE), 15 LAB product models, LAB Service Desk menu, validated synthetic datasets, staging loads | Accepted | E46-E50, E60, E61, E62 |
| D06 | 100 LAB employees | Accepted | E64 |
| D07 | 100 LAB workstations (CMDB + hardware assets) | Accepted | E65 |
| D08 | 20 LAB infrastructure CIs | Accepted | E66 |
| D09 | 40 LAB incidents (30 standard, 10 security) | Accepted after remediation (E67-X1) | E67 |
| D10 | 10 LAB knowledge articles | Accepted - publication deferred to Milestone 2 (E68-X1) | E68 |
| D11 | 15 LAB service requests through the native catalog | Accepted - native approvals pending (E69-X1) | E69 |
| - | Final integrity audit | Passed | E63 |

D11 is added to the D01-D10 register because the service requests are part of the Milestone 1 population scope.

## 2. Expected versus actual record counts

| Dataset | Source rows | Expected | Actual | Import run | Inserts | Updates | Ignored | Skipped | Errors |
|---|---|---|---|---|---|---|---|---|---|
| Employees (sys_user) | 100 | 100 | 100 | TH0001007 | 100 | 0 | 0 | 0 | 0 |
| Computers (cmdb_ci_computer) | 100 | 100 | 100 | TH0001008 | 0 | 0 | 100* | 0 | 0 |
| Infrastructure CIs (6 classes) | 20 | 20 | 20 | TH0001009 | 0 | 0 | 20* | 0 | 0 |
| Incidents | 40 | 40 | 40 | TH0001010 | 40 | 0 | 0 | 0 | 0 |
| Knowledge articles | 10 | 10 | 10 | TH0001011 | 10 | 0 | 0 | 0 | 0 |
| Service requests (REQ / RITM) | 15 | 15 / 15 | 15 / 15 | catalog orders | - | - | - | - | 0 |
| **Total** | **285** | **285** | **285** | | | | | | **0** |

\* CMDB rows show "Ignored" by design: the onBefore script hands each row to the Identification and Reconciliation Engine, which performs the write; success is verified in the CMDB (E65, E66).

Related records created natively by the platform: 116 hardware assets, 72 incident SLA records, 8 catalog tasks, 8 approval records, 80 notification emails (all set to send-ignored).

**Pilot records are excluded from all counts above.** Pilot records kept and unchanged: lab.pilot.user (LAB-EMP-0000), LAB-WS-0000, LAB-SRV-0000 (LAB-CI-0000), plus the pilot staging rows in ISET0010002-0010004.

## 3. Reference integrity

| Relationship | Checked | Correct |
|---|---|---|
| Employee -> department, company | 100 | 100 |
| Employee -> manager (95 with a manager, 5 directors without) | 100 | 100 |
| Computer -> assigned employee, department, company, manufacturer | 100 | 100 |
| Computer -> LAB product model | 100 | 100 |
| Computer asset -> LAB product model (none "Unknown") | 100 | 100 |
| Infrastructure CI -> class, manufacturer, LAB model, support group, company | 20 | 20 |
| Incident -> caller, assignment group, company | 40 | 40 |
| Incident -> CI (31 linked, 9 without CI by design) | 40 | 40 |
| Security incident -> LAB Security Operations | 10 | 10 |
| Article -> IT knowledge base, author | 10 | 10 |
| Request / requested item -> requested-for employee | 15 | 15 |
| Item-level approval -> requested-for employee's LAB manager | 4 | 4 |
| Duplicate users / serial numbers / incidents / article titles / requests | - | 0 |

## 4. Documented platform behaviours

| ID | Observation | Cause | Resolution |
|---|---|---|---|
| E67-X1 | INC0010018 (LAB-INC-0018) created assigned to demo user Fred Luddy and In Progress | Demo data-lookup rule (Inquiry/Help + Email -> Fred Luddy) with run-on-update enabled; it re-applied on the first correction attempt | Recategorised to Software/Email (valid mapping already used by LAB-INC-0016/0017), unassigned, New. Rule unchanged. Dataset and generator updated to match |
| E68-X1 | All 10 articles created as Draft, not Published | Knowledge v3 creates Draft; IT knowledge base publishes only through "Knowledge - Approval Publish" | Kept as Draft by decision; publication is a Milestone 2 exercise. No approvals submitted, no bypass |
| E69-X1 | Standard Laptop requests route to demo user Eric Schroeder | Demo approval rule "Catalog Request Approval > $1000" (laptop price $1,100) | Preserved as native behaviour; approvals left pending; no impersonation |
| Notifications | 80 notification emails queued (42 incident, 38 request) | Normal notification rules | All set to send-ignored and preserved; outbound email disabled throughout; 0 sent |

## 5. Controls confirmed

- No unrelated ServiceNow records modified (E63). INC0008111 unchanged (mod count 1, 2019-07-22).
- Demo data-lookup rule and demo approval rule unchanged.
- No roles or group memberships assigned to LAB users; role assignment total unchanged (5,335).
- No approvals actioned, no incidents worked or resolved, no articles published.
- Outbound email disabled (glide.email.smtp.active=false); send-ready queue back to its pre-existing 391 demo records.
- No security controls or authentication policies changed; no plugins installed; no records deleted.
- Each bulk transform ran only after explicit approval; each was validated before the next.

## 6. Limitations

1. Screenshots were captured in a narrow browser side panel at reduced page zoom; some columns are cut off. Textual evidence files hold the complete values.
2. Configuration exports are JSON/CSV/JS built from Table API reads, not native ServiceNow XML unload files.
3. Four infrastructure CIs (2 firewalls, 2 storage servers) have no hardware asset because the instance has no model category for those classes; no categories were added.
4. Knowledge articles have no category (the source dataset has no category column) and remain Draft until published in Milestone 2.
5. The Loaner Laptop catalog item has no fulfilment workflow in this instance; those 3 requests show no fulfilment stage.
6. The 4 Standard Laptop requests and 4 keyboard items await approvals that are deliberately left untouched.
7. Hardware assets are created asynchronously by a 15-minute scheduled job; asset counts were verified after the job ran.
8. Text stored in kb_knowledge encodes apostrophes as `&#39;` (HTML sanitiser); content is otherwise identical to the source.

## 7. Final assessment

All 285 synthetic records were imported or submitted with 0 import errors, 0 duplicates and full reference integrity. Existing demonstration data and pilot records are preserved. The three platform behaviours encountered were investigated, documented and handled under explicit decisions. **Milestone 1 is complete and ready for review.** Milestone 2 (troubleshooting exercises) has not been started.
