# E67 - Incident import validation (D09)
Collected 2026-12-09 15:32-15:36 ET. Method: read-only Table API queries in the authenticated browser session.

Source: data/lab_incidents.csv (SHA-256 prefix 488f8fe4d2da3911)
Staging: ISET0010008 -> u_lab_incident_import (LAB Incident Import), 40 rows, LAB-INC-0001..0040
Transform: LAB Incident Transform (coalesce correlation_id = lab_id; existing incidents never updated), run TH0001010, approved by user 15:32 ET
Business rules: enabled (numbering, priority calculation, SLA attachment)

| Measure | Expected | Actual |
|---|---|---|
| Transform state | Complete | Complete |
| Total / inserts | 40 / 40 | 40 / 40 |
| Updates / errors / skipped / ignored | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| incident total | 67 -> 107 | 67 -> 107 |
| LAB incidents (correlation_id LAB-INC-*) | 0 -> 40 | 0 -> 40 (numbers INC0010001-INC0010040) |
| Field-level match (caller, short description, category, subcategory, impact, urgency, contact type, group, CI, company, scenario) | 40 | 40 |
| Standard / security scenarios | 30 / 10 | 30 / 10 |
| Security incidents assigned to LAB Security Operations | 10 | 10 |
| Incidents linked to a CI | 31 | 31 |
| Priority distribution (calculated by platform) | - | P1 2, P2 8, P3 8, P4 14, P5 8 |
| SLA records attached (task_sla) | >0 | 71 |
| Resolved incidents | 0 | 0 |
| State New (after E67-X1 correction) | 40 | 40 |
| Assigned to a person (after correction) | 0 | 0 |
| SLA records after correction | - | 72, all in progress (71 at import + 1 P5 response SLA attached to INC0010018 once New); all 8 P5 incidents have an SLA |
| LAB email records | 0 pending | 42 created (41 import + 1 from first correction attempt), all set to send-ignored, 0 sent, 0 pending; 391 pre-existing demo emails untouched |
| INC0008111 | unchanged | mod count 1, updated 2019-07-22 21:05:48 UTC (unchanged) |
| Non-LAB incidents modified | 0 | 0 |

## Exception E67-X1
INC0010018 (LAB-INC-0018, "Email attachments blocked when sending", category inquiry / subcategory email) was created assigned to demo user Fred Luddy and in state In Progress (2).
Cause: pre-existing demo Data Lookup rule (dl_u_assignment: Inquiry / Help + Email -> assigned_to Fred Luddy) applied by the platform on insert. sys_mod_count 0, no audit entries: set during the insert, not by a later change.
Investigation: dl_definition "Assignment Lookup" (matcher table dl_u_assignment) has run_on_insert=true and run_on_update=true, so the rule re-applies on every update of a matching incident.

Remediation (approved by user 16:09 and 16:14 ET; demo rule left unchanged):
1. 16:10 ET - PATCH assigned_to empty, state New, with a work note. Result: the Assignment Lookup re-ran on update and reassigned Fred Luddy; the state returned to In Progress; the work note generated one additional send-ready email. Not retried.
2. 16:12 ET - 42 LAB incident emails (41 import + 1 work-note) set type send-ignored via the sys_email record (preserved for audit). 391 pre-existing demo send-ready emails untouched; glide.email.smtp.active remains false.
3. 16:14 ET (Option A) - LAB-INC-0018 recategorised from inquiry/email to software/email (valid mapping already used by LAB-INC-0016/0017), assigned_to cleared, state New, no work note. Result: held; assignment group LAB Tier 1 Service Desk preserved; no new email; P5 response SLA attached. Generator and data/lab_incidents.csv updated to match.

Final state INC0010018: software/email, New, unassigned, LAB Tier 1 Service Desk, sys_mod_count 2.
Lesson: data lookup rules with run_on_update can silently override manual assignment; check dl_definition flags when an assignment reverts on save.

Result: PASS after documented remediation (E67-X1)
Screenshots: screenshots/E67a_incident_transform_TH0001010.jpg, screenshots/E67b_lab_incidents_list_40.jpg
