# Deliverables - Enterprise IT Service Desk Laboratory

Status as of 2026-12-10 (Milestone 3 complete, pending owner review; see documentation/M3_PUBLICATION_READINESS_REPORT.md. Milestone 2 provisionally accepted; see documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md). Full detail: documentation/M1_ACCEPTANCE_REPORT.md. Evidence: EVIDENCE_INDEX.md.

## Milestone 1 - Organization, configuration and enterprise population

| ID | Deliverable | Expected | Actual | Status | Evidence |
|---|---|---|---|---|---|
| D01 | Instance, admin access, workspace, Git repository | Ready | Ready | Complete | PROJECT_STATUS.md |
| D02 | Pilot company import | 1 company | 1 (Boston, United States) | Accepted | E08-E10 |
| D03 | LAB departments | 5 | 5 | Accepted | E11 |
| D04 | LAB assignment groups | 6 | 6 | Accepted | E12 |
| D05 | Import configuration and datasets | 5 staging tables, 6 maps, 15 models, menu, 285 validated rows | as expected | Accepted | E46-E50, E60-E62 |
| D06 | Employees | 100 | 100 | Accepted | E64 |
| D07 | Computers (with assets) | 100 | 100 (+100 assets) | Accepted | E65 |
| D08 | Infrastructure CIs | 20 | 20 (+16 assets) | Accepted | E66 |
| D09 | Incidents | 40 (30 standard, 10 security) | 40 | Accepted after remediation (E67-X1) | E67 |
| D10 | Knowledge articles | 10 | 10 (Draft) | Accepted, publication deferred to M2 (E68-X1) | E68 |
| D11 | Service requests (native catalog) | 15 | 15 REQ / 15 RITM | Accepted, native approvals pending (E69-X1) | E69 |

**Milestone 1: COMPLETE** - 285/285 records, 0 import errors, 0 duplicates, final integrity audit passed (E63).

## Milestone 2 - Operational service desk and troubleshooting exercises

Provisional IDs: the original D01-D30 register was not found in the repository or past conversations. D12-D24 are this project's working register (see numbering note in EVIDENCE_INDEX.md); they will be mapped to the original D01-D30 register only if it is provided.

| ID (provisional) | Deliverable | Status | Evidence |
|---|---|---|---|
| D12 | M2 baseline, queue verification and SLA applicability review | Complete | E70, E71, E72 |
| D13 | LAB technician account (itil, LAB Tier 1) with access verification and least-privilege remediation | Complete - technician ready; M2-X2 remediation blocked by scripting governance (open) | E73, E75 |
| D14 | Exercise selection and M2 exercise plan | Complete | E74, documentation/M2_EXERCISE_PLAN.md |
| D15 | EX-01 Identity and authentication - INC0010009 | Complete - escalated to LAB IAM (reference run, see E85 section 1) | E76 |
| D16 | EX-02 Network connectivity - INC0010003 | Complete - escalated to LAB Network Operations | E77 |
| D17 | EX-03 Windows endpoint - INC0010012 | Complete - On Hold, Awaiting Caller | E78 |
| D18 | EX-04 Application support - INC0010016 | Complete - On Hold, Awaiting Caller | E79 |
| D19 | EX-05 Security escalation - INC0010032 | Complete - with LAB Security Operations; findings documented | E80 |
| D20 | EX-06 Service request approval and fulfilment - RITM0010012 (WF-03) | Complete - approved by designated LAB manager with owner authorisation; Order Fulfillment | E81 |
| D21 | EX-07 Knowledge publication - KB0010006 (LAB IT Knowledge) | Complete - published; 9 drafts kept; M2-X4 accepted by owner | E82, E86 |
| D22 | EX-08 Read-only PowerShell diagnostic toolkit (7 scripts; outputs sanitised for publication) | Complete | E83 |
| D23 | EX-09 SLA validation and LAB workflows WF-01 routing, WF-02 escalation, WF-03 request flow | Complete - all tests passed; WF-02 restricted to LAB-TEST records | E84 |
| D24 | EX-10 Final operational acceptance: report, live verification, outbound-email verification, training guide | Provisionally accepted by project owner 2026-12-09 | E85, E87, documentation/M2_HANDS_ON_TRAINING_GUIDE.md |

**Milestone 2: operational scope complete (2026-12-09)** - provisionally accepted by the project owner on 2026-12-09; open item: M2-X2 (recheck 2026-12-14). EX-08 to EX-10 of the coaching plan are the toolkit (D22), SLA and workflow testing (D23) and final operational acceptance (D24); they were completed within the accelerated execution and are not repeated.

## Milestone 3 - Portfolio publication preparation

Working register (provisional, see EVIDENCE_INDEX.md numbering note). Nothing was published, the ServiceNow instance was not accessed, and the private Git history was not rewritten.

| ID (provisional) | Deliverable | Status | Evidence |
|---|---|---|---|
| D25 | Repository and Git-history security audit | Complete - 2 high findings: A-01 contained by new public history, A-02 corrected | E88 |
| D26 | Separate sanitised public repository candidate (new history; original preserved) | Complete - validated, not published | E89 |
| D27 | Reconciliation of deliverables, evidence and acceptance reports | Complete - 7 corrections | E90 |
| D28 | Six architecture and workflow diagrams | Complete - render-tested | E91 |
| D29 | Professional GitHub README with development-method and authorship section | Complete | E92 |
| D30 | Technical documentation and reproduction instructions | Complete | E93 |
| D31 | Diagnostic toolkit documentation | Complete | E94 |
| D32 | Security findings and limitations | Complete | E95 |
| D33 | Interview and demonstration guide | Complete | E96 |
| D34 | Publication readiness validation and Milestone 3 report | Complete - ready for owner review | E97 |

**Milestone 3: complete (2026-12-10), pending owner review.** Publication to GitHub is the owner's decision and has not been performed.
