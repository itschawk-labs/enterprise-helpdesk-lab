# E78 - EX-03 case study: INC0010012 Windows Update stuck at 0 % (D17)

**Who did the work:** ServiceNow actions executed by Claude (AI assistant) on behalf of Charles Hawkins, impersonating lab.tech01 (Sage Wexford). Diagnostics written by Claude, run by Charles Hawkins (run2). ACTUAL / SIMULATED labels as in E76.

## 1. Initial state (~20:00 ET)
| Field | Value |
|---|---|
| Symptom | "Working on updates 0 %" for over an hour after restart (device LAB-WS-0095) |
| Caller | Quill Thornfield (fictional) |
| Category / priority | Software / Operating System; P4 |
| Group / assignee | LAB Tier 1 Service Desk / empty, state New |
| SLA | P4 response and P4 resolution running, within target |

## 2. Classification and assignment (20:04 ET)
Classification confirmed (P4). Assigned to Sage Wexford, In Progress. P4 response **Completed, not breached** (55.7 %).

## 3. Diagnostics
- **ACTUAL** (Invoke-LabEndpointDiagnostics, lab workstation): Windows 11 build 26200; update-related services healthy (BITS, CryptSvc, UsoSvc running; wuauserv and TrustedInstaller trigger-start); **C: 22.5 GB free = 4.4 % -> WARN** (below the 10 % / 20 GB threshold); **reboot pending** (PendingFileRenameOperations present); hotfixes installed 2026-12-09.
- The lab workstation itself shows the two most common causes of a stalled update (low free space, pending reboot). This demonstrates the method; it is **not** telemetry from LAB-WS-0095.
- Not run, by design: DISM /RestoreHealth, SFC, SoftwareDistribution reset (repairs, outside the read-only scope).
- **SIMULATED caller communication (not sent):** a request for the C: free-space figure and whether a restart is pending on LAB-WS-0095.

## 4. Decision: On Hold - Awaiting Caller (20:11 ET)
State On Hold, reason Awaiting Caller, assignee kept. Not resolved: the fix depends on information only the caller's device can give.

## 5. Final state and SLA observations
| SLA | Stage | Note |
|---|---|---|
| P4 response | Completed | not breached |
| P4 resolution | **Paused** (9.3 % elapsed) | pause condition validated |

Because the assignee was kept, no second response SLA attached (contrast with E76/E77).

## 6. Next step for the trainee
When the caller replies: if free space < 10 %, guide Disk Cleanup / Storage Sense, then restart once; if still stuck, escalate to LAB Systems Administration for component-store repair.
