# Diagram 4 - Incident lifecycle, SLA behaviour and WF-02 escalation

Incident states as worked in Milestone 2, with the SLA effect of each transition as observed on LAB records.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> New : created by import or caller
    New --> InProgress : assign named engineer + set state in the SAME update
    InProgress --> OnHold : Awaiting Caller
    OnHold --> InProgress : caller responds
    InProgress --> Reassigned : escalate to resolver group, assignee cleared
    Reassigned --> InProgress : resolver assigns engineer
    InProgress --> Resolved : fix verified with caller
    Resolved --> Closed : auto or confirmed
    Closed --> [*]

    InProgress : In Progress
    OnHold : On Hold
    Reassigned : Reassigned to resolver group

    note right of New
        Response SLA running
        P2 1h, P3 4h, P4 8h - business hours
        P1 resolution 1h, 24x7
    end note
    note right of OnHold
        Resolution SLA PAUSED
        validated on INC0010012, INC0010016
    end note
    note left of Reassigned
        SLA-OBS-1 - a new response SLA attaches,
        back-dated to the opened time
        INC0010003 shows two P3 breaches
    end note
```

```text
WF-02  task_sla after update, has_breached -> true, LAB-TEST incidents only
       response breach   -> Escalation 1 - Moderate + work note
       resolution breach -> Escalation 2 - High     + work note
       never lowers escalation; no email (SMTP disabled)
```

**Key points**
- No incident in the Milestone 2 reference run was resolved or closed: work that could not genuinely be fixed in a lab was escalated (EX-01, EX-02, EX-05) or placed On Hold awaiting the caller (EX-03, EX-04). Only the three LAB-TEST incidents were closed (E84).
- The Escalation field is read-only to forms and the Table API; a direct edit is silently ignored. WF-02 is the governed path (E80, E84).
- Business-hour SLAs use the caller's time zone; LAB users have none, so the instance default (US/Pacific) applies (SLA-OBS-2).

Sources: E72, E76-E80, E84, M2 acceptance report section 8.
