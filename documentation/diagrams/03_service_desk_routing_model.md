# Diagram 3 - Service desk organisation and routing (WF-01)

The fictional organisation, its six resolver queues, the Tier 1 technician account, and how new incidents are routed and escalated.

```mermaid
flowchart TB
    NEW(["New LAB incident<br/>company = Northstar Technologies - LAB"])
    R50{"WF-01 rule, order 50<br/>category = Password Reset?"}
    R60["WF-01 rule, order 60<br/>Northstar default"]

    subgraph GROUPS["Six LAB assignment groups - queue size at M2 baseline"]
        direction LR
        T1["LAB Tier 1 Service Desk<br/>14"]
        T2["LAB Tier 2 Technical Support<br/>5"]
        NET["LAB Network Operations<br/>4"]
        IAM["LAB Identity and Access Mgmt<br/>3"]
        SEC["LAB Security Operations<br/>10 - no members"]
        SYS["LAB Systems Administration<br/>4"]
    end

    TECH["lab.tech01 - Sage Wexford<br/>role: itil only<br/>member: LAB Tier 1"]
    CSW["Conditional Script Writer<br/>membership re-added by platform<br/>finding M2-X2, open"]

    NEW --> R50
    R50 -->|"yes"| IAM
    R50 -->|"no"| R60 --> T1
    TECH -->|"works queue"| T1
    TECH -.-> CSW

    T1 -->|"escalate: DNS / network<br/>EX-02"| NET
    T1 -->|"escalate: identity<br/>EX-01"| IAM
    T1 -->|"escalate: complex endpoint"| T2
    T1 -->|"hand over: security<br/>EX-05"| SEC
    T1 -->|"escalate: servers, apps"| SYS
```

**Key points**
- Queue sizes (14/5/4/3/10/4) are the Milestone 2 baseline after the dataset assigned groups at import (E71). WF-01 was added in Milestone 2 and validated with two LAB-TEST incidents (E84).
- Demo assignment and data-lookup rules were left unchanged; one of them still fires on *Inquiry/Help + Email* incidents (E67-X1).
- The technician holds only *itil* directly; scripting governance keeps re-adding a script-writer group membership that could not be removed without changing a global security control (E75, M2-X2).
- LAB Security Operations has no members, so P2 security incidents cannot be picked up - an operational gap recorded as a finding (E80).

Sources: E12, E71, E73, E75, E80, E84.
