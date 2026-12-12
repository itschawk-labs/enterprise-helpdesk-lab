# E84 - SLA policy validation and LAB workflows WF-01 to WF-03 (Milestone 2 Phase 4)

**Who did the work:** Claude (AI assistant), as admin for configuration and impersonating LAB users for tests, on behalf of Charles Hawkins. Global SLA definitions and demo rules were **read only**; all new configuration is LAB-scoped (condition on company = Northstar Technologies - LAB).

## 1. SLA policy validation (read-only; definitions unchanged)
| SLA | Target / schedule | Start | Pause | Stop | Observed on LAB records | Result |
|---|---|---|---|---|---|---|
| Priority 1 resolution | 1 h, 24x7 | active, P1 | On Hold - Awaiting Caller | Closed | INC0010043: running, breach due 21:09 ET (WF-02 test) | Valid |
| Priority 2 response | 1 h, 8-5 weekdays (caller time zone) - corrected on re-verification; first draft said 30 min, 24x7 | active, P2, group not empty | - | state not New and assignee set | INC0010032: still New, unassigned -> running and breached | Valid |
| Priority 3 response | 4 h, 8-5 weekdays (caller time zone) | active, P3, group not empty | - | state not New and assignee set | INC0010003: stopped on assignment (already breached by ageing) | Valid |
| Priority 4 response | 8 h, 8-5 weekdays (caller time zone) | active, P4, group not empty | - | state not New and assignee set | INC0010009/0012/0016: stopped on assignment, not breached | Valid |
| (P4 resolution, supporting) | 2 days, 8-5 weekdays | - | On Hold - Awaiting Caller | Closed | INC0010012/0016: **Paused** after On Hold | Pause validated |

**SLA-OBS-1 - response SLA re-attaches on reassignment.** When an incident is reassigned to another group and *Assigned to* is cleared, the response start condition is true again and a new response SLA attaches **with its start back-dated to the opened time**. INC0010009 (P4) got a second response SLA at 55.7 %; INC0010003 (P3) got one already **breached** (111 %). Effect: double-counted response breaches in reporting. Not changed (global definitions); recommendations: assign a named engineer in the same update, or add a guard to LAB-specific response SLAs in a future milestone.

**SLA-OBS-2 - time zone.** 8-5 weekday SLAs use the caller's time zone; LAB users have none set, so the instance default (US/Pacific) applies, which is why business-hours percentages differ from wall-clock time for Eastern-time work.

## 2. WF-01 - LAB incident routing (assignment rules)
| Record | Condition | Group | Order |
|---|---|---|---|
| LAB Routing - Password reset to Identity and Access Management | company = Northstar LAB AND category = Password Reset | LAB Identity and Access Management | 50 |
| LAB Routing - Northstar default to Tier 1 Service Desk | company = Northstar LAB | LAB Tier 1 Service Desk | 60 |

Demo assignment and data-lookup rules unchanged. Tests (new LAB-TEST records, caller lab.tech01, priority 5):

| Test | Input | Expected | Actual | Result |
|---|---|---|---|---|
| INC0010041 | Hardware, no group | LAB Tier 1 Service Desk | LAB Tier 1 Service Desk | **PASS** |
| INC0010042 | Password Reset, no group | LAB Identity and Access Management | LAB Identity and Access Management | **PASS** |

## 3. WF-02 - LAB SLA-breach escalation (business rule)
Business rule "LAB - SLA breach escalation (WF-02)" on task_sla, after update, when `has_breached` changes to true for an incident. For **LAB incidents only** it raises Escalation to 1 - Moderate (response breach) or 2 - High (resolution breach), never lowers it, and adds a work note "[LAB automated escalation - WF-02] ...".

Note: the Escalation field is read-only in forms and the Table API (see E80), but a server-side rule can set it; WF-02 is the governed way to escalate.

| Test | Event | Expected | Actual | Result |
|---|---|---|---|---|
| INC0010043 (P1 network, LAB Tier 1) | P1 response breached 20:24 ET | Escalation Moderate + work note | Escalation **Moderate** at 20:24:02 ET, work note by system; 0 emails | **PASS** |
| INC0010043 | P1 resolution breached 21:09 ET | Escalation High + work note | Escalation **High** at 21:09:01 ET, work note by system; 0 emails | **PASS** |

Scope: by project owner decision (2026-12-09 20:35 ET) the rule was restricted at 20:43 ET to **LAB-TEST records only** (correlation_id LAB-TEST-* and company Northstar LAB). Before the restriction, no training incident had been escalated by WF-02 (only INC0010043 carried a WF-02 note or a raised escalation). The resolution test above ran after the restriction, so it also confirms the restricted rule.

## 4. WF-03 - Service request approval and fulfilment
Executed through the native catalog flow on RITM0010012 (details in E81): approval by the designated LAB manager -> stage Order Fulfillment -> SCTASK0010009 created (Procurement group). **PASS**, with observation WF-03-1 (demo fulfilment group).

## 5. Test records
INC0010041, INC0010042 (21:03 ET) and INC0010043 (21:10 ET, after the WF-02 resolution test) were resolved with close code "Resolved by caller" and closed, with the project owner's approval; each close note marks it as a test record and AI-executed. On closure the P5 response SLAs of INC0010041 and INC0010042 were **Cancelled** (never met: no assignee); the P1 response SLA of INC0010043 was **Cancelled** and the P1 resolution SLA **Completed** (both already breached). No emails were generated; send-ready count 391.
