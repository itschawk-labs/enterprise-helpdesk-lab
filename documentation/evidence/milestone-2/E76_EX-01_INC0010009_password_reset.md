# E76 - EX-01 case study: INC0010009 "Forgot password, cannot sign in" (D15)

**Who did the work:** every ServiceNow action below was executed by Claude (AI assistant) on behalf of Charles Hawkins, by impersonating the Tier 1 technician account lab.tech01 (Sage Wexford, fictional). The diagnostic script was written by Claude and run by Charles Hawkins on the lab workstation (run2, 2026-12-09 ~20:09 ET). Work notes on the record carry the same attribution.

**Evidence labels:** ACTUAL = genuine output from the read-only toolkit on the lab workstation (not the caller's device). SIMULATED = documented procedure, not performed against real infrastructure.

## 1. Initial state (captured 2026-12-09 ~20:00 ET)
| Field | Value |
|---|---|
| Caller | Vesper Ironwood (fictional, Northstar Technologies - LAB) |
| Opened | 2026-12-09 15:32 ET (Milestone 1 import) |
| Category / priority | Password Reset; impact 3, urgency 2 -> P4 |
| Group / assignee | LAB Tier 1 Service Desk / empty |
| State | New |
| SLA | P4 response (8 h) and P4 resolution (2 days) running, both within target |

## 2. Classification and assignment (20:04 ET)
Classification confirmed unchanged (P4, Password Reset). Assigned to Sage Wexford, state In Progress. The P4 response SLA stopped as **Completed, not breached** (55.7 % elapsed).

## 3. Diagnostics
- **ACTUAL** (Invoke-LabIdentityDiagnostics): local lockout policy 10 attempts / 10 min; account state queries work without elevation; workstation is in a workgroup (no domain, no Entra join); the Security log (events 4740/4625) returned **ACCESS_DENIED** for a standard session, so lockout evidence must come from an administrator or the directory.
- **SIMULATED**: caller identity verification per KB0010004 (two approved factors, recorded by method only); directory account status check; reset with "must change at next logon".
- **LIMITATION**: the LAB has no directory service and the itil role has no user-administration rights. **No password reset was performed and none is claimed.**

## 4. Decision: escalate (20:11 ET)
Reassigned to **LAB Identity and Access Management** (assignee cleared), state In Progress, with an escalation work note. Not resolved.

## 5. Final state and SLA observations
| SLA | Stage | Breached |
|---|---|---|
| P4 response (first, Tier 1) | Completed 20:04 ET | No |
| P4 resolution | In progress | No |
| P4 response (second) | In progress (start time back-dated to 15:32 ET) | No (55.7 %) |

**Finding SLA-OBS-1:** clearing *Assigned to* during reassignment made the response SLA start condition true again, so a second response SLA attached with its start back-dated to the incident's opened time. The response metric therefore measures "first touch by the current group", and inherits the full age of the ticket. See E84.

## 6. Communications
No caller communication was required at this stage. No email was generated (outbound email disabled; send-ready count unchanged at 391).

## 7. Lessons
1. Tier 1 cannot prove or clear a lockout without Security-log or directory access; the escalation note must hand IAM the verification method used, never the verification answers.
2. Reassignment practice: assign to a named IAM engineer in the same update, otherwise the response clock restarts with the ticket's full age.
