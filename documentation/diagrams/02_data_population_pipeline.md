# Diagram 2 - Milestone 1 data population pipeline

How 285 synthetic records travelled from a deterministic generator into native ServiceNow tables, and where the guards and the CMDB Identification and Reconciliation Engine (IRE) sit.

```mermaid
flowchart LR
    subgraph LOCAL["Local - repository"]
        direction TB
        G["generate_lab_data.py<br/>seed 20261209"]
        V{"87 validation checks<br/>87 passed"}
        CSV["6 CSV datasets<br/>SHA-256 in IMPORT_MANIFEST"]
        G --> V --> CSV
    end

    subgraph STAGE["ServiceNow - staging"]
        direction TB
        S1["u_lab_user_import"]
        S2["u_lab_computer_import"]
        S3["u_lab_infra_ci_import"]
        S4["u_lab_incident_import"]
        S5["u_lab_kb_import"]
    end

    subgraph XFORM["Transform maps + onBefore guard scripts"]
        direction TB
        T1["LAB User Transform<br/>coalesce user_name<br/>guard: lab. prefix,<br/>example.com/.org/.net email"]
        T2["LAB Computer Transform<br/>guard: LAB- name, serial, model<br/>write via CMDBTransformUtil"]
        T3["LAB Infrastructure CI Transform<br/>class allow-list, model lookup<br/>write via IdentificationEngine"]
        T4["LAB Incident Transform<br/>coalesce correlation_id<br/>never updates existing"]
        T5["LAB Knowledge Transform<br/>coalesce title, LAB: prefix"]
    end

    IRE{{"IRE<br/>hardware rule: serial_number"}}
    REJ["Rejected row<br/>error logged, no insert<br/>tested live: TH0001003"]

    subgraph TARGET["Native tables - results"]
        direction TB
        U["sys_user - 100"]
        C["cmdb_ci_computer - 100"]
        I["6 infrastructure classes - 20"]
        A["alm_hardware - 116 assets<br/>created by platform job"]
        INC["incident - 40<br/>72 SLA records"]
        KB["kb_knowledge - 10 Draft"]
        REQ["15 REQ / 15 RITM<br/>8 SCTASK, 8 approvals"]
    end

    CSV -->|"Load Data"| S1 & S2 & S3 & S4 & S5
    S1 --> T1 --> U
    S2 --> T2 --> IRE
    S3 --> T3 --> IRE
    IRE --> C & I
    C & I -.-> A
    S4 --> T4 --> INC
    S5 --> T5 --> KB
    CSV -->|"service requests: ordered<br/>through the catalog, not imported"| REQ
    T1 & T2 & T3 & T4 & T5 -.->|"guard fails"| REJ
```

**Key points**
- Load order matters: users first (callers, managers, authors, assignees), then CIs, then incidents and articles (data/IMPORT_MANIFEST.md).
- CMDB rows show *Ignored* in transform history by design: the onBefore script hands each row to IRE, which performs the write (E49, E65, E66).
- Every bulk transform ran only after the project owner's explicit approval, and was validated before the next one (E64-E69).
- Result: 285/285 records, 0 errors, 0 duplicates, full reference integrity (E63, M1 acceptance report).

Sources: E46-E49, E60-E69, data/IMPORT_MANIFEST.md, configuration/exports/LAB_transform_maps_export.json.
