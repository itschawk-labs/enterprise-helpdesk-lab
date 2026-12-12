# Project Status - Enterprise IT Service Desk Laboratory

Last updated: 2026-12-10 (Milestone 3 portfolio publication preparation)
Fictional company: Northstar Technologies - LAB
Instance: ServiceNow Personal Developer Instance (Brazil)

## Summary

| Area | Status |
|---|---|
| Instance, admin access, local workspace, Git repository | Complete |
| Organizational structure (company, 5 departments, 6 groups) | Complete |
| Import configuration (staging tables, transform maps, guards, IRE, product models) | Complete |
| LAB Service Desk navigation menu | Complete |
| Milestone 1 - enterprise population (285 records) | **Complete - accepted 2026-12-09** |
| Milestone 2 - Block B01 operational preparation | **Complete 2026-12-09** |
| Milestone 2 - EX-01 to EX-10 (incidents, request, knowledge, toolkit, SLA/workflows, acceptance) | **Provisionally accepted 2026-12-09** - reference run (open items below) |
| Milestone 3 - portfolio publication preparation | **Complete 2026-12-10, pending owner review** - sanitised candidate built and validated; not published |

Deliverables: DELIVERABLES.md. Evidence: EVIDENCE_INDEX.md. Acceptance reports: documentation/M1_ACCEPTANCE_REPORT.md, documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md. Training: documentation/M2_HANDS_ON_TRAINING_GUIDE.md.

## Milestone 1 results

| Dataset | Expected | Actual | Errors |
|---|---|---|---|
| Employees | 100 | 100 | 0 |
| Computers | 100 | 100 (+100 hardware assets) | 0 |
| Infrastructure CIs | 20 | 20 (+16 hardware assets) | 0 |
| Incidents | 40 | 40 (all New, unassigned, 72 SLAs) | 0 |
| Knowledge articles | 10 | 10 (Draft) | 0 |
| Service requests | 15 | 15 REQ / 15 RITM / 8 SCTASK | 0 |

Pilot records (lab.pilot.user, LAB-WS-0000, LAB-SRV-0000) are kept unchanged and excluded from the counts.

## Documented platform behaviours (portfolio cases)
- **E67-X1** - A demo data-lookup rule with run-on-update assigned LAB-INC-0018 to a demo user. Investigated and remediated by recategorising the ticket; the rule is unchanged.
- **E68-X1** - Knowledge v3 creates imported articles as Draft; the IT knowledge base publishes through an approval flow. Publication is deferred to Milestone 2.
- **E69-X1** - The demo approval rule "Catalog Request Approval > $1000" routes Standard Laptop requests to a demo approver. Preserved as native behaviour.
- **Notifications** - 80 notification emails were isolated as send-ignored; outbound email stayed disabled and nothing was sent.

## Data generation
- Generator: `scripts/generate_lab_data.py` (Python 3, standard library, seed 20261209). Run it to regenerate, or add `--validate` to check existing files.
- Manifest: `data/IMPORT_MANIFEST.md`, `data/import_manifest.json`. Validation: `documentation/DATA_VALIDATION_REPORT.md`.
- Dataset revision: LAB-INC-0018 is software/email (changed from inquiry/email to match the E67-X1 remediation).

## Milestone 2 - Block B01 (2026-12-09)
- Baseline re-verified: 40 LAB incidents New and unassigned; queues 14/5/4/3/10/4; 9 of 14 SLA definitions apply; 12 SLAs breached through ageing (E70-E72).
- Technician lab.tech01 (Sage Wexford): itil only, LAB Tier 1 Service Desk; access verified by impersonation with no record changes (E73).
- Exercises selected: INC0010009, INC0010003, INC0010012, INC0010016, INC0010032; RITM0010012; KB0010006 (E74, documentation/M2_EXERCISE_PLAN.md).
- Observations: M2-X1 SLA breaches / system updates on P1 incidents; M2-X2 automatic "Conditional Script Writer" membership; M2-X3 duplicate KB numbers with demo articles.
- M2-X2 Least-Privilege Access Remediation (E75): approved removal executed, but the "Contextual Writer Group Management" business rule re-created the membership while scripting governance is enabled. Technician retains itil and Tier 1 access; script-writing permission remains. Open; a durable fix needs a global governance change. Re-check after 2026-12-14.
- Deliverable IDs D12-D21 are provisional until reconciled with the original D01-D30 register.

## Milestone 2 - accelerated operational execution (2026-12-09)
- Mode: reference run, mostly as lab.tech01 by impersonation; toolkit run by Charles Hawkins. Not a record of personal ticket handling (see the README section Development method and authorship).
- Toolkit: scripts/diagnostics (7 read-only scripts); run 1 defects fixed; run 2 used (E83).
- Incidents: INC0010009 and INC0010003 escalated; INC0010012 and INC0010016 On Hold - Awaiting Caller; INC0010032 with LAB Security Operations. None resolved (E76-E80).
- RITM0010012 approved by its LAB manager (owner-authorised) and in Order Fulfillment, SCTASK0010009 (E81).
- LAB IT Knowledge base created; 10 drafts moved intact; KB0010006 published; 9 remain Draft (E82, E86).
- Workflows: WF-01 routing rules, WF-02 SLA-breach escalation rule, WF-03 catalog flow validated (E84).
- Report: documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md (E85), with live verification (section 8) and outbound-email proof (E87). Three documentation errors found on re-verification were corrected (EX-04 caller name, P2 response target in E80/E84).

## Milestone 3 - portfolio publication preparation (2026-12-10)
- Mode: no ServiceNow access; private history not rewritten; nothing published.
- Audit (E88): no credentials or secrets anywhere. Two high findings: A-01 raw diagnostic values in private commit 2c7e0a3; A-02 the record falsely said that commit had been amended (corrected). Instance hostname and one real webmail domain redacted in the public candidate.
- Public candidate (E89): `../enterprise-helpdesk-lab-public`, built by `tools/build_public_candidate.py` with a new single-commit history; validated by `tools/validate_repository.py --strict --history`.
- Reconciliation (E90), six diagrams (E91), README and authorship statement (E92), technical guide (E93), toolkit README (E94), findings register (E95), interview guide (E96), readiness report (E97).
- Owner decisions pending: publish or not; licence; owner name in public materials (kept by default).

## Open items
- M2-X2 (open security exception) - the weekly membership job next runs 2026-12-14 06:00 ET (11:00 UTC; shown as 03:00 in the admin's Pacific display). Recheck scheduled for 2026-12-14 09:07 ET. (An earlier note of 21:00 ET on 2026-12-13 was a time-zone error.)
- M2-X4 - platform granted knowledge_manager and related roles to KB manager Zephyr Fallowmere; kept by owner decision (accepted risk).
- WF-02 restricted to LAB-TEST records (owner decision); test incidents INC0010041-INC0010043 closed. Widening WF-02 to training incidents is a future decision.
- SLA-OBS-1 (response SLA re-attaches on reassignment) - practice: assign a named engineer in the same update.
- LAB Security Operations has no members.
- Diagnostics outputs sanitised for publication (E83). **Corrected 2026-12-10 (E88 A-02):** the history was *not* amended; private commit 2c7e0a3 still holds the raw values. Do not push this repository to a public remote; publish the sanitised candidate (new history) instead.
- Remaining 35 training incidents, 9 draft articles and other pending approvals are available for hands-on practice.
- Note for incident work: editing a ticket categorised Inquiry/Help + Email re-triggers the demo assignment rule (see E67-X1).

## Constraints maintained
INC0008111 unchanged; demo records and rules unchanged; no roles assigned to LAB users by hand (the platform auto-granted roles in M2-X2 and M2-X4); outbound email disabled; no security, authentication or plugin changes; no deletions of existing records (two default criteria mappings auto-created on the new LAB knowledge base were removed, E82); no publication to GitHub.
