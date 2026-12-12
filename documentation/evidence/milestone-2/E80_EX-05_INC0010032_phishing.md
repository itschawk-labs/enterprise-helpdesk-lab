# E80 - EX-05 case study: INC0010032 credentials entered on suspected phishing page (D19)

**Who did the work:** ServiceNow actions executed by Claude (AI assistant) on behalf of Charles Hawkins, impersonating lab.tech01 (Sage Wexford); one correction note added by Claude as admin. Diagnostics written by Claude, run by Charles Hawkins (run2). ACTUAL / SIMULATED labels as in E76.

## 1. Initial state (~20:00 ET)
| Field | Value |
|---|---|
| Report | Caller clicked a link in an email that appeared to come from the CEO and entered credentials |
| Caller / CI | Greer Juniperlane (fictional; also the EX-06 approver) / LAB-WS-0007 |
| Category / priority | Software / Email; impact 2, urgency 1 -> P2 |
| Group | LAB Security Operations (no analyst members), state New |
| SLA | P2 response (1 hour, 8-5 weekdays) already breached before pickup (corrected 2026-12-09 21:25 ET; first draft said 30 min) |

## 2. Intake (20:05 ET)
Tier 1 intake review recorded. Tier 1 does not take ownership of security containment, so the incident was left with LAB Security Operations and state New (no assignee in that group exists).

## 3. Diagnostics
- **ACTUAL** (Invoke-LabSecurityEventCollection, lab workstation): Defender real-time protection on, signatures current, tamper protection on, **no detections**; all firewall profiles on; UAC on; Security log events 4625/4648 **ACCESS_DENIED** from a standard session; PowerShell 4104 events counted (content not collected); no unexpected shutdown events.
- Assessment: credentials entered on a phishing page must be treated as **compromised credentials** regardless of endpoint health; a clean Defender result does not reduce the risk.
- **SIMULATED containment requiring SOC/IAM authority (not performed):** password reset, session and token revocation, MFA method review, mailbox rule review, message trace and purge of the lure.
- **LIMITATION:** no identity provider, mail system or SIEM in this LAB.

## 4. Decision: escalation (20:11 ET) and correction
The work note states escalation to **High**. The PATCH to the Escalation field was **silently ignored**: `task.escalation` is read-only at dictionary level (system-managed). A CORRECTION work note was added by admin stating the field remains Normal. The field was **not** forced.

## 5. Final state
| Field | Value |
|---|---|
| State / group | New / LAB Security Operations |
| Escalation field | Normal (see above) |
| SLA | P2 response in progress, breached; P2 resolution in progress (55.6 %) |

## 6. Findings
1. LAB Security Operations has no members, so P2 security incidents cannot be picked up: an operational gap (recommendation: add a SOC analyst account in a later milestone, with approval).
2. Escalation must be set through the platform's escalation mechanism (SLA-driven or a business rule), not by field edit - see WF-02 in E84.
