# E79 - EX-04 case study: INC0010016 Outlook not connecting (D18)

**Who did the work:** ServiceNow actions executed by Claude (AI assistant) on behalf of Charles Hawkins, impersonating lab.tech01 (Sage Wexford). Diagnostics written by Claude, run by Charles Hawkins (run2). ACTUAL / SIMULATED labels as in E76.

## 1. Initial state (~20:00 ET)
| Field | Value |
|---|---|
| Symptom | Outlook stuck on 'Trying to connect' (device LAB-WS-0089) |
| Caller | Avery Kestrelby (fictional) - corrected 2026-12-09 21:25 ET; first draft named the EX-06 requester by mistake |
| Category / priority | Software / Email; P4 |
| Group / assignee | LAB Tier 1 Service Desk / empty, state New |

## 2. Classification and assignment (20:04 ET)
Classification confirmed (P4). Assigned to Sage Wexford, In Progress. P4 response **Completed, not breached**.

## 3. Diagnostics
- **ACTUAL** (Invoke-LabApplicationDiagnostics, lab workstation): outlook.office365.com and login.microsoftonline.com resolve, accept TCP 443 and answer HTTPS (status 417 and 200 - any HTTP answer proves the service is reachable); no proxy; clock and time zone correct; Click-to-Run Office version recorded.
- Interpretation: the Microsoft 365 service path is reachable from a normal network, so a broad outage is unlikely; the next layer is the client profile or the caller's network.
- **SIMULATED:** with the caller, check Work Offline and the connection status window, test with a new mail profile, test Outlook on the web.
- **SIMULATED caller communication (not sent):** a request for a 10-minute session at the caller's desk.
- **LIMITATION:** no access to LAB-WS-0089 or the mailbox; no client repair was performed.

## 4. Decision: On Hold - Awaiting Caller (20:11 ET)
State On Hold, reason Awaiting Caller, assignee kept. Not resolved.

## 5. Final state
P4 response Completed (not breached); P4 resolution **Paused** (9.3 %). No emails generated.

## 6. Lesson
Proving the service is reachable before touching the client avoids unnecessary profile rebuilds. A 417 or 401 from the endpoint is a success for a reachability test.
