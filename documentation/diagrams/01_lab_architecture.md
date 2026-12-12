# Diagram 1 - Laboratory architecture and trust boundaries

What runs where, who acts on it, and which paths data takes. Dashed lines are human or assistant actions; solid lines are data flows.

```mermaid
flowchart LR
    OWNER(["Project owner<br/>direction, approvals, toolkit runs"])
    AI(["AI assistant<br/>implementation, execution"])

    subgraph WS["Owner workstation - Windows 11, standard user"]
        direction TB
        REPO[("Private Git repository<br/>docs, data, scripts, evidence<br/>no remote")]
        GEN["generate_lab_data.py<br/>Python stdlib, seed 20261209"]
        TK["Diagnostic toolkit<br/>5 read-only PowerShell scripts"]
        BR["Browser session<br/>authenticated, no stored credentials"]
    end

    subgraph PDI["ServiceNow Personal Developer Instance - Brazil release"]
        direction TB
        IMP["Import sets and transform maps"]
        ITSM["Incident, Request, Knowledge,<br/>CMDB, SLA engine"]
        CFG["LAB-scoped config<br/>WF-01 rules, WF-02 business rule,<br/>LAB IT Knowledge base"]
        DEMO["Demo data and global rules<br/>read-only by constraint"]
        MAIL["Outbound email<br/>disabled - 0 sent"]
    end

    subgraph PUB["Publication - not yet performed"]
        CAND[("Sanitised public candidate<br/>new Git history")]
        GH["GitHub - owner publishes"]
    end

    GEN -->|"6 CSV files, 285 rows"| REPO
    REPO -->|"CSV upload"| IMP
    IMP --> ITSM
    CFG --> ITSM
    BR <-->|"UI and Table API reads"| PDI
    TK -->|"TXT and JSON reports"| REPO
    BR -->|"screenshots and reports"| REPO
    REPO -->|"build_public_candidate.py<br/>sanitise + validate"| CAND
    CAND -.->|"manual, owner decision"| GH

    OWNER -.->|"approves changes"| AI
    OWNER -.->|"runs"| TK
    AI -.->|"operates"| BR
    AI -.->|"writes"| GEN
    AI -.->|"writes"| TK
    ITSM -.-x MAIL
```

**Key points**
- The instance was reached only through an authenticated browser session; no credential was written to disk (E88).
- All LAB configuration is scoped to the company *Northstar Technologies - LAB*; demo data, global SLA definitions and demo rules were read but never changed (E63, E84).
- Outbound email stayed disabled; the instance has no email of type *sent* in its history (E87).
- The private repository holds unsanitised history and has no remote; only the sanitised candidate, with its own history, is meant for publication (E88, E89).

Sources: PROJECT_STATUS.md, E63, E83, E84, E87, E88, E89.
