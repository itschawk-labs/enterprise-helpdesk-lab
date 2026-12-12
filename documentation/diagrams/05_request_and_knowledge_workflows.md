# Diagram 5 - Service request approval (WF-03) and knowledge publication (EX-07)

Two native approval workflows exercised in Milestone 2. Each human approval step was authorised by the project owner first and then executed by impersonating the designated fictional approver.

```mermaid
sequenceDiagram
    autonumber
    actor Owner as Project owner
    participant AI as AI assistant
    participant Cat as Catalog flow
    participant Mgr as LAB manager (fictional)
    participant KB as LAB IT Knowledge
    participant Auth as Article author (fictional)
    participant KM as KB manager (fictional)

    rect rgba(127,127,127,0.08)
    Note over Owner,Cat: WF-03 - RITM0010012 "Wireless keyboard and mouse", $40
    Cat->>Mgr: approval Requested (stage: Manager Approval)
    Owner->>AI: authorise "Approve EX-06"
    AI->>Mgr: impersonate approver
    Mgr->>Cat: Approved, with reason and execution note
    Cat-->>Cat: stage Order Fulfillment, SCTASK0010009 created
    end

    rect rgba(127,127,127,0.08)
    Note over Owner,KM: EX-07 - KB0010006 "LAB: Windows Update stuck or failing"
    Owner->>AI: choose Option A, a dedicated LAB base (see E86)
    AI->>KB: create base, user criteria: read = Northstar LAB, contribute = LAB groups
    KB-->>AI: platform adds "Any User" read + "any role" contribute
    AI->>KB: remove the two defaults on the LAB base only
    AI->>Auth: impersonate author, click Publish
    Auth->>KM: Draft -> Review, approval created
    AI->>KM: impersonate KB manager
    KM->>KB: Approved -> Published
    KB-->>AI: access tests: LAB users read, ACME users 0, unauthorised inserts 403
    end
```

**Key points**
- No approval was bypassed or forced; the native approval records drove both state changes (E81, E82).
- A new knowledge base is *not* private by default: the platform added broad read and contribute criteria, and an ACME user could read the article until they were removed (E82 section 2).
- Naming a KB manager caused the platform to grant knowledge_manager and related roles (finding M2-X4, accepted by the owner).
- The catalog fulfilment task routes to the demo group Procurement (WF-03-1), preserved as native behaviour.

Sources: E81, E82, E84 section 4, E86.
