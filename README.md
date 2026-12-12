# Enterprise IT Service Desk Laboratory

A ServiceNow IT service desk built for a fictional company, populated with synthetic data and operated through realistic support scenarios: incident triage and escalation, SLA management, request approval, knowledge publishing and first-response diagnostics. Every result is backed by an evidence file.

## At a glance
| | |
|---|---|
| Platform | ServiceNow Personal Developer Instance (Brazil release), ITSM: Incident, Service Catalog, Knowledge v3, CMDB + IRE, SLA engine |
| Company | *Northstar Technologies - LAB* (fictional): 5 departments, 6 resolver groups |
| Synthetic population | 100 employees, 100 workstations, 20 infrastructure CIs, 40 incidents, 10 knowledge articles, 15 catalog requests - **285 records, 0 import errors, 0 duplicates** |
| CMDB | 122 LAB configuration items: the 120 synthetic CIs plus 2 pilot CIs from import testing (LAB-WS-0000, LAB-SRV-0000) |
| Knowledge | 10 articles in the LAB IT Knowledge base: 1 published through the native approval workflow (KB0010006), 9 drafts |
| Operations | 5 incident exercises (identity, DNS, Windows Update, Outlook, phishing), 1 request approval, 1 knowledge publication, 3 workflows (routing, SLA-breach escalation, request fulfilment) |
| Tooling | Deterministic Python data generator; PowerShell diagnostic toolkit (5 read-only diagnostic scripts, a runner and a shared module); repository validation and sanitised-export tools |
| Evidence | 40 evidence reports, 44 screenshots, configuration exports, 11 sanitised diagnostic reports (each as TXT and JSON), 2 acceptance reports |
| Safety | All work scoped to the LAB company; demo data and global rules unchanged; outbound email disabled (0 emails sent); no credentials stored |

## Architecture
```mermaid
flowchart LR
    subgraph WS["Workstation"]
        G["Data generator"] --> R[("Repository")]
        T["Diagnostic toolkit"] --> R
        B["Browser session"]
    end
    subgraph SN["ServiceNow PDI"]
        I["Imports + guards"] --> P["Incident, Request,<br/>Knowledge, CMDB, SLA"]
        W["LAB workflows<br/>WF-01, WF-02, WF-03"] --> P
    end
    R -->|"CSV"| I
    B <-->|"UI, Table API"| SN
    R -->|"sanitise + validate"| PUB[("Public repository")]
```
Six detailed diagrams: [documentation/diagrams](documentation/diagrams/README.md) - architecture, data pipeline, routing, incident lifecycle and SLAs, request and knowledge workflows, toolkit and publication pipeline.

## Technical capabilities
- **ITSM process:** classification and priority, assignment, On Hold with SLA pause, escalation instead of false resolution, approvals through native workflows, knowledge lifecycle.
- **ServiceNow administration:** import sets, transform maps with guard scripts, coalescing, CMDB Identification and Reconciliation, assignment rules, business rules, user criteria, impersonation-based access testing.
- **Troubleshooting method:** separating observed facts (ACTUAL) from procedures that need infrastructure the lab does not have (SIMULATED); read-only diagnostics that report missing rights instead of producing false negatives.
- **Security and governance:** least-privilege testing, knowledge access control, phishing response boundaries, pre-publication data audit.
- **Documentation and audit:** every finding and limitation recorded, including errors found in the project's own records.

## Implementation
| Milestone | Scope | Result |
|---|---|---|
| 1 - Enterprise population | Organisation, import configuration, 285 synthetic records | Accepted 2026-12-09 ([report](documentation/M1_ACCEPTANCE_REPORT.md)) |
| 2 - Operational service desk | Technician account, 7 exercises, diagnostic toolkit, SLA validation, workflows | Provisionally accepted 2026-12-09 ([report](documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md)); reference run |
| 3 - Portfolio publication | Security audit, sanitised public repository, reconciliation, diagrams, documentation | Complete ([report](documentation/M3_PUBLICATION_READINESS_REPORT.md)) |

Configuration details and step-by-step reproduction: [TECHNICAL_GUIDE.md](documentation/TECHNICAL_GUIDE.md).

## Testing and validation
| Area | Test | Result | Evidence |
|---|---|---|---|
| Synthetic data | 87 automated checks (headers, counts, uniqueness, references, fictional-identity rules) | 87/87 passed; 285 records loaded with 0 errors and 0 duplicates | [E60](documentation/evidence/milestone-1/E60_synthetic_dataset_validation.md), [E63](documentation/evidence/milestone-1/E63_preflight_and_final_integrity.md) |
| Import guards | Live test with an invalid record | Rejected (0 inserts, 1 error) | [E47](documentation/evidence/configuration/E47_validation_and_guard_scripts.md) |
| Routing (WF-01) | 2 test incidents without a group | 2/2 routed to the expected group | [E84](documentation/evidence/milestone-2/E84_sla_and_workflow_validation.md) |
| SLA escalation (WF-02) | P1 response and resolution breaches on a test incident | Escalated to Moderate, then High, with system work notes; 0 emails | [E84](documentation/evidence/milestone-2/E84_sla_and_workflow_validation.md) |
| SLA definitions | 4 SLAs observed on LAB records | All valid; pause on On Hold confirmed | [E84](documentation/evidence/milestone-2/E84_sla_and_workflow_validation.md) |
| Request approval (WF-03) | RITM0010012 through manager approval | Reached Order Fulfillment; SCTASK0010009 created | [E81](documentation/evidence/milestone-2/E81_EX-06_RITM0010012_approval_WF-03.md) |
| Knowledge access | Impersonation tests on the LAB base | LAB users can read published articles; non-LAB users see none; unauthorised inserts are rejected (403) | [E82](documentation/evidence/milestone-2/E82_EX-07_LAB_IT_Knowledge_KB0010006.md) |
| Outbound email | Instance properties | Sending and receiving disabled; 0 emails sent | [E87](documentation/evidence/milestone-2/E87_outbound_email_verification.md) |
| Diagnostic toolkit | 2 runs on a Windows workstation; parser check | Run-1 defects fixed; 0 parse errors in Windows PowerShell 5.1 and PowerShell 7 | [E83](documentation/evidence/milestone-2/E83_powershell_diagnostic_toolkit.md) |
| Repository | `tools/validate_repository.py --strict` | Passes: secrets and PII scan, evidence register, links, data, diagrams, history | [M3 report](documentation/M3_PUBLICATION_READINESS_REPORT.md) |

## Results: selected case studies
| Case | What happened | Evidence |
|---|---|---|
| DNS failure that could not be fixed in the lab | Diagnosed as name-resolution-specific, escalated to Network Operations; the reassignment exposed a back-dated SLA double breach | [E77](documentation/evidence/milestone-2/E77_EX-02_INC0010003_dns.md) |
| Phishing with entered credentials | Treated as compromised regardless of a clean antivirus result; found the security queue had no members | [E80](documentation/evidence/milestone-2/E80_EX-05_INC0010032_phishing.md) |
| Least privilege blocked by the platform | An approved permission removal was re-created by a governance rule in the same second | [E75](documentation/evidence/milestone-2/E75_M2-X2_least_privilege_remediation.md) |
| Knowledge base open by default | A new base was readable by every user until platform defaults were removed | [E82](documentation/evidence/milestone-2/E82_EX-07_LAB_IT_Knowledge_KB0010006.md) |
| A diagnostic that lied by omission | A standard user's Security-log query said "No events were found"; the toolkit now reports ACCESS_DENIED | [E83](documentation/evidence/milestone-2/E83_powershell_diagnostic_toolkit.md) |
| The project's own record was wrong | The pre-publication audit found that a claimed history fix had never happened; this repository was built from a new history instead | [E88](documentation/evidence/milestone-3/E88_security_and_history_audit.md) |

## Quick start
```powershell
# validate the repository (secrets/PII scan, evidence register, links, data, diagrams)
python tools/validate_repository.py

# regenerate the synthetic datasets (deterministic, standard library only)
python scripts/generate_lab_data.py

# run the read-only diagnostics on a Windows machine, non-elevated
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\diagnostics\Invoke-LabDiagnostics.ps1 -OutDir .\diagnostic-output
```

## Documentation map
| Document | Purpose |
|---|---|
| [TECHNICAL_GUIDE.md](documentation/TECHNICAL_GUIDE.md) | Configuration inventory and step-by-step reproduction |
| [scripts/diagnostics/README.md](scripts/diagnostics/README.md) | Diagnostic toolkit reference |
| [SECURITY_FINDINGS_AND_LIMITATIONS.md](documentation/SECURITY_FINDINGS_AND_LIMITATIONS.md) | Every finding, its status, and every known limitation |
| [M2_HANDS_ON_TRAINING_GUIDE.md](documentation/M2_HANDS_ON_TRAINING_GUIDE.md) | Practising the service desk workflow on the training incidents |
| [DELIVERABLES.md](DELIVERABLES.md), [EVIDENCE_INDEX.md](EVIDENCE_INDEX.md), [PROJECT_STATUS.md](PROJECT_STATUS.md) | Registers and status |

## Repository layout
```text
data/                      synthetic datasets and import manifest (SHA-256)
configuration/             transform-map, group, department and menu exports; guard scripts
scripts/                   data generator; diagnostics/ PowerShell toolkit
documentation/             reports, guides, diagrams/, evidence/ by milestone
screenshots/               UI and console screenshots referenced by evidence files
tools/                     repository validator and sanitised-export builder
```

## Open items
- **M2-X2** least-privilege exception (platform re-adds a script-writer permission) - recheck after 2026-12-14.
- LAB Security Operations has no members; P2 security incidents cannot be picked up.
- WF-02 escalation is limited to test records by owner decision.
- 35 training incidents and 9 draft articles remain for hands-on practice.

## Development method and authorship
Charles Hawkins defined the project's scope, milestones and safety constraints, provisioned the ServiceNow instance and the workspace, approved each change before it was made, and ran the diagnostic toolkit on the lab workstation. Implementation was AI-assisted: an AI assistant (Claude) wrote the code and scripts, carried out the ServiceNow configuration and the Milestone 2 reference run through the owner's browser session, and drafted the documentation and evidence. The Milestone 2 exercises are therefore a reference run, not a record of personal ticket handling; the training incidents and draft articles above are reserved for hands-on practice. Execution records are kept as captured: evidence files E76-E84 state who performed each step, and ticket work notes, toolkit report headers and screenshot metadata are unchanged (E88 lists the one screenshot redacted for privacy).

## Data and privacy
All people, companies, devices and addresses are fictional: email on `example.com`, phone numbers in the 555-01xx range, IP addresses in 10.0.0.0/8, locally administered MAC addresses. Names in screenshots that are not LAB users are stock ServiceNow demonstration users. Diagnostic outputs from the owner's workstation were sanitised, and the instance hostname is redacted. The public repository was created with a new Git history; see [E88](documentation/evidence/milestone-3/E88_security_and_history_audit.md) and [E89](documentation/evidence/milestone-3/E89_sanitisation_manifest.md).

ServiceNow is a trademark of ServiceNow, Inc. This is an independent learning project, not affiliated with or endorsed by ServiceNow.

No licence has been granted yet; all rights are reserved until a licence file is added.
