# Milestone 2 - Operational Acceptance Report (E85)

Project: Enterprise IT Service Desk Laboratory - Northstar Technologies - LAB (fictional)
Instance: ServiceNow Personal Developer Instance (Brazil release)
Date: 2026-12-09 (Eastern Time)
Prepared for: Charles Hawkins (project owner)

## 1. Execution mode - read first
Milestone 2 was run as **"Accelerated Operational Execution"**, authorised by the project owner. The ServiceNow work in EX-01 to EX-07 and the workflow configuration were **executed by Claude**, mostly by impersonating the fictional Tier 1 technician lab.tech01 (Sage Wexford). Every work note on the records says so. The PowerShell toolkit was written by Claude and **run by Charles Hawkins** on his lab workstation. This milestone shows the procedures and evidence; it is **not** a record of the project owner performing the tickets personally. The hands-on training guide (documentation/M2_HANDS_ON_TRAINING_GUIDE.md) is for doing that.

Evidence labels used throughout: **ACTUAL** = genuine output from the read-only toolkit on the lab workstation; **SIMULATED** = documented procedure not performed, because the infrastructure (directory, DNS zone, caller devices, mail system, SIEM) does not exist in this LAB.

## 2. Results by deliverable (IDs provisional, see DELIVERABLES.md)
| ID | Exercise / item | Outcome | Evidence | Acceptance |
|---|---|---|---|---|
| D15 | EX-01 INC0010009 forgotten password | Triaged, diagnosed, **escalated** to LAB IAM; no reset claimed | E76 | Accepted |
| D16 | EX-02 INC0010003 intranet by hostname | Triaged, diagnosed, **escalated** to LAB Network Operations | E77 | Accepted |
| D17 | EX-03 INC0010012 Windows Update stuck | Diagnosed, **On Hold - Awaiting Caller**, SLA paused | E78 | Accepted |
| D18 | EX-04 INC0010016 Outlook | Diagnosed, **On Hold - Awaiting Caller**, SLA paused | E79 | Accepted |
| D19 | EX-05 INC0010032 phishing / credentials | Intake and evidence; left with LAB Security Operations; escalation field limitation documented | E80 | Accepted with findings |
| D20 | EX-06 RITM0010012 approval (WF-03) | Approved as designated manager (owner-authorised); flow reached Order Fulfillment, SCTASK0010009 created | E81 | Accepted |
| D21 | EX-07 KB0010006 publication | LAB IT Knowledge base; 10 drafts moved intact; KB0010006 published through native approval; access tests passed | E82, E86 | Accepted with finding M2-X4 |
| D22 | EX-08 Read-only PowerShell diagnostic toolkit | 7 scripts, 2 runs, run-1 defects fixed | E83 | Accepted |
| D23 | EX-09 SLA validation and workflows WF-01/02/03 | 4 SLAs validated; WF-01 PASS; WF-02 response and resolution PASS (now restricted to LAB-TEST records); WF-03 PASS | E84 | Accepted |
| D24 | EX-10 Final operational acceptance: this report and the training guide | this report; hands-on guide | E85, E87 | Submitted; provisionally accepted by the project owner 2026-12-09 (reconciled 2026-12-10, E90) |

**No incident was resolved or closed.** Unresolvable work was escalated or placed on hold, as instructed.

## 3. Configuration added in Milestone 2 (all LAB-scoped)
| Record | Purpose |
|---|---|
| Assignment rules "LAB Routing - Password reset to IAM" (order 50), "LAB Routing - Northstar default to Tier 1" (order 60) | WF-01 |
| Business rule "LAB - SLA breach escalation (WF-02)" on task_sla | WF-02 |
| Knowledge base "LAB IT Knowledge", user criteria "LAB KB - Northstar LAB users (read)" and "LAB KB - Northstar LAB contributors" | EX-07 |
| Test incidents INC0010041-INC0010043 ("[LAB TEST]") | workflow tests; closed 21:03-21:10 ET with owner approval |

## 4. Findings and exceptions
| ID | Finding | Status |
|---|---|---|
| M2-X2 | Platform re-adds lab.tech01 to "Conditional Script Writer" | **Open** - security exception kept unresolved by decision; recheck after 2026-12-14 |
| M2-X4 | Naming a KB manager granted Zephyr Fallowmere knowledge_manager (+ inherited knowledge, canvas_user, actsub_user) and script-writer permission | **Accepted** by owner (2026-12-09): role kept so the manager can approve publications; include in access reviews |
| SLA-OBS-1 | Response SLA re-attaches, back-dated, when reassignment clears the assignee (double breach on INC0010003) | Documented; global SLAs unchanged |
| SLA-OBS-2 | LAB users have no time zone; business-hour SLAs use US/Pacific | Documented |
| E80 | task.escalation is read-only to forms/REST; escalation only via server-side rule | Documented; WF-02 is the governed path |
| E80 | LAB Security Operations has no members; P2 security incidents cannot be picked up | Recommendation for M3 |
| WF-03-1 | Catalog fulfilment task routes to demo group "Procurement" | Preserved (demo flow) |
| E82 | New KB bases receive "Any User" read and "any role" contribute by default; removed from the LAB base only | Resolved for LAB base |
| E86 | Demo IT knowledge base is ACME-only for read and contribute | Governance case study; demo unchanged |
| M2-X3 | Duplicate KB numbers with demo articles (for example KB0010002) | Open, unchanged |

## 5. Controls maintained
- Outbound email disabled. Independent evidence in **E87**: glide.email.smtp.active false since before the project, **zero emails of type 'sent' in the instance's entire history**, no SMTP log activity, newest send-ready email predates the LAB work. The 3 notifications created in M2 (knowledge publication) were set to send-ignored. (An unchanged send-ready count alone is not proof; see E87.)
- No demo records, demo rules, global SLA definitions, authentication policies or security controls changed. INC0008111 unchanged.
- No other LAB incident, request or approval modified (verified after each block; instance-wide pending approvals 386 -> 385, the single authorised approval).
- Deletions: **two** user-criteria mappings that the platform had just auto-created on the new LAB IT Knowledge base (needed to scope access as instructed). No pre-existing record was deleted.
- No passwords set, no credentials exposed, no ServiceNow API authentication outside the browser session, no GitHub publication.
- Approvals obtained from the project owner before acting as a designated approver (EX-06) and before the KB0010006 publication (EX-07).

## 6. Owner decisions (2026-12-09 20:35 ET)
1. M2-X4: Zephyr Fallowmere keeps knowledge_manager (accepted risk).
2. WF-02: restricted to LAB-TEST records (done 20:43 ET; resolution test passed afterwards).
3. INC0010041-INC0010043: closed as test records (done).

Still open: M2-X2 (recheck scheduled for 2026-12-14 09:07 ET).

## 7. Recommendation
Milestone 2 operational scope is **accepted for portfolio evidence**, with the open items above. Milestone 3 was not started.

## 8. Verification against the live instance (2026-12-09 21:25 ET)
Re-queried read-only after the report was drafted. Three documentation errors were found and corrected in place (marked "corrected" in the files).

| Claim | Live result | Status |
|---|---|---|
| EX-01 INC0010009 escalated to LAB IAM, not resolved | In Progress, LAB IAM, unassigned; P4 response Completed, P4 resolution running, 2nd P4 response running; 2 work notes | Verified |
| EX-02 INC0010003 escalated to LAB Network Operations | In Progress, LAB Network Operations, unassigned; 1st P3 response Completed (breached), 2nd P3 response running (breached) | Verified |
| EX-03 INC0010012 On Hold - Awaiting Caller | On Hold / Awaiting Caller, Sage Wexford; P4 resolution Paused | Verified (caller full name added: Quill Thornfield) |
| EX-04 INC0010016 On Hold - Awaiting Caller | On Hold / Awaiting Caller, Sage Wexford; P4 resolution Paused | Verified; **caller corrected** to Avery Kestrelby |
| EX-05 INC0010032 with Security Operations, escalation Normal | New, LAB Security Operations, escalation Normal, 3 work notes; P2 response breached | Verified; **P2 response target corrected** to 1 h on 8-5 weekdays (E80, E84) |
| Four SLA policies | P1 resolution (1 h, no schedule = 24x7), P2 response (1 h, 8-5), P3 response (4 h, 8-5), P4 response (8 h, 8-5); all active; last changed 2019; **0 SLA definitions changed since 2026-12-09** | Verified (P2 corrected) |
| WF-01 routing | 2 LAB rules active (order 50 -> IAM, 60 -> Tier 1); INC0010041 -> Tier 1, INC0010042 -> IAM; demo assignment and data-lookup rules changed since 2026-12-09: 0 | Verified |
| WF-02 escalation | rule active, after update on task_sla, restricted to LAB-TEST; INC0010043 escalation High with 2 system notes | Verified |
| WF-03 / EX-06 | RITM0010012 Order Fulfillment, Approved; SCTASK0010009 Open (Procurement); pending approvals 385 | Verified |
| EX-07 | LAB IT Knowledge: 1 Published (KB0010006), 9 Draft; read = Northstar LAB users, contribute = LAB contributors, cannot = Guest User; IT base and its criteria unchanged since 2025 | Verified |
| Test incidents | INC0010041-0010043 Closed (Resolved by caller) | Verified |
| LAB incident totals | 43 = 36 New, 2 In Progress, 2 On Hold, 3 Closed (test) | Verified |
| M2-X2 | lab.tech01 still in Conditional Script Writer | Open, as recorded |
| M2-X4 | Zephyr Fallowmere holds knowledge_manager | Accepted, as recorded |
| Outbound email | see E87 | Verified |
