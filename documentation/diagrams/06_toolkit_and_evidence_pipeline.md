# Diagram 6 - Diagnostic toolkit and evidence-to-publication pipeline

How a diagnostic run becomes ticket evidence and, after sanitisation and validation, public portfolio content - including the control that failed in Milestone 2 and how Milestone 3 contained it.

```mermaid
flowchart TB
    subgraph RUN["1 - Collect, read-only"]
        direction LR
        RUNNER["Invoke-LabDiagnostics.ps1<br/>maps script to incident"]
        S["Identity - Network - Endpoint<br/>Application - Security"]
        COMMON["LabDiagCommon.ps1<br/>status model, TCP test,<br/>log-readability pre-check"]
        RED["Protect-LabText<br/>redacts user, host, SID, MAC,<br/>GUID, email, IPv6, public IPv4<br/>keeps private IPv4"]
        RUNNER --> S --> COMMON --> RED
    end

    subgraph EVID["2 - Evidence"]
        direction LR
        OUT["TXT + JSON report<br/>OK WARN FAIL INFO<br/>ACCESS_DENIED NOT_AVAILABLE ERROR"]
        NOTE["Work note on the incident<br/>ACTUAL vs SIMULATED"]
        E["Evidence file E76-E80<br/>and E83"]
        OUT --> NOTE --> E
    end

    subgraph PUBL["3 - Publish"]
        direction LR
        SAN["Manual sanitisation<br/>private IPs, password policy,<br/>account dates, credential count"]
        GAP["Private commit 2c7e0a3<br/>raw values remain - E88 A-01"]
        BUILD["build_public_candidate.py<br/>generic rules R1-R4, manifest"]
        VAL{"validate_repository.py<br/>--strict --history"}
        CAND[("Public candidate<br/>new history")]
        SAN --> BUILD --> VAL -->|"PASS"| CAND
        VAL -->|"FAIL"| BUILD
    end

    RED --> OUT
    E --> SAN
    E -.->|"committed before sanitisation"| GAP
    GAP -.-x|"never copied"| BUILD
```

**Key points**
- Every script is read-only: no DISM, SFC, service restarts, cache flushes or containment actions; it records what *would* need elevation instead of elevating (E83).
- Two run-1 defects mattered for correctness: a non-elevated Security-log query returned "No events were found" (a false *no lockouts*), and version strings were redacted as IP addresses. Both were fixed before run 2 (E83).
- Redaction keeps RFC 1918 addresses by design, so outputs must be reviewed before committing. That gap let raw values into a private commit; Milestone 3 contained it by building the public repository from a new history rather than rewriting the original (E88).

Sources: scripts/diagnostics/, E76-E80, E83, E88, E89.
