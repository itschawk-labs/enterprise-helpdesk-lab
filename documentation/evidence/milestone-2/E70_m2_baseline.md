# E70 - Milestone 2 read-only baseline (D12)
Collected 2026-12-09 19:26-19:30 ET (after re-authentication). Read-only Table API queries in the authenticated browser session.

| Check | Expected (end of M1) | Actual |
|---|---|---|
| LAB incidents | 40 | 40 |
| State | 40 New | 40 New |
| Individually assigned | 0 | 0 |
| Priority distribution | P1 2, P2 8, P3 8, P4 14, P5 8 | same |
| Callers populated | 40 | 40 |
| Linked CIs | 31 | 31 |
| Queue counts (T1/T2/NetOps/IAM/SecOps/SysAdmin) | 14/5/4/3/10/4 | 14/5/4/3/10/4 |
| LAB incidents with sys_mod_count > 0 | 1 (INC0010018, E67-X1) | 3 (see M2-X1) |
| task_sla records on LAB incidents | 72 | 72 |
| INC0008111 | unchanged | unchanged (mod count 1) |
| Outbound email | disabled | disabled; send-ready queue 391 (demo baseline) |

## Observation M2-X1 - SLA breaches and system updates on P1 incidents
- INC0010030 (LAB-INC-0030) and INC0010035 (LAB-INC-0035), the two P1 incidents, show one modification each, made by user "system" at 22:32:52 and 22:32:54 UTC (2 hours after import), with no audited field change and no journal entry. Consistent with SLA breach processing; no LAB data fields changed.
- 12 SLA records have breached because the training tickets have aged since 15:32 ET: Priority 1 response and resolution on INC0010030 and INC0010035, and Priority 2 response (1 hour) on INC0010019, 0021, 0022, 0032, 0033, 0036, 0038 and 0040.
- No action taken. Breached SLAs are realistic queue-ageing conditions for the exercises.

## Observation M2-X3 - duplicate knowledge article numbers
KB0010002 and KB0010004 each exist twice: a 2017 demo article in "KCS Knowledge Base (demo data)" and a LAB article in IT. The number counter for kb_knowledge had not advanced past the demo data. No renumbering performed; LAB articles should be referenced by number and title.
