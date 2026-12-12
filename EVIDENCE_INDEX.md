# Evidence Index - Enterprise IT Service Desk Laboratory

Type: **S** = screenshot of the ServiceNow UI; **R** = textual execution report built from read-only queries; **X** = configuration export, script or tool; **D** = portfolio document (Milestone 3).
All evidence was collected from the authenticated browser session without credentials. Nothing in the instance was changed to obtain evidence (changes recorded in E76-E84 were the authorised exercise actions themselves).

## Configuration (collected 2026-12-09, before Milestone 1 imports)

| ID | Deliverable | Description | Files | Type | Result |
|---|---|---|---|---|---|
| E08 | D02 | Company transform field mappings and coalescing | documentation/evidence/configuration/E08_company_field_mappings.md; screenshots/configuration/E08_company_transform_field_maps.jpg; configuration/exports/LAB_transform_maps_export.json | R, S, X | Verified |
| E09 | D02 | Company transformation results (TH0001001); source file of the pilot company load | documentation/evidence/configuration/E09_company_transform_results.md; screenshots/configuration/E09_company_transform_history_TH0001001.jpg; data/01_companies.csv | R, S, X | Verified |
| E10 | D02 | Northstar Technologies - LAB company record | documentation/evidence/configuration/E10_company_record.md; screenshots/configuration/E10_company_record_list.jpg | R, S | Verified (Country in report only) |
| E11 | D03 | Five LAB departments | documentation/evidence/configuration/E11_lab_departments.md; screenshots/configuration/E11_lab_departments.jpg; configuration/exports/LAB_departments.csv | R, S, X | Verified |
| E12 | D04 | Six LAB assignment groups | documentation/evidence/configuration/E12_lab_assignment_groups.md; screenshots/configuration/E12_lab_assignment_groups.jpg; configuration/exports/LAB_assignment_groups.csv | R, S, X | Verified |
| E46 | D05 | Six custom LAB transform maps | documentation/evidence/configuration/E46_lab_transform_maps.md; screenshots/configuration/E46_lab_transform_maps.jpg; configuration/exports/LAB_transform_maps_export.json | R, S, X | Verified |
| E47 | D05 | Import validation and guard scripts | documentation/evidence/configuration/E47_validation_and_guard_scripts.md; screenshots/configuration/E47a_lab_transform_scripts.jpg; screenshots/configuration/E47b_guard_rejection_TH0001003.jpg; configuration/transform_scripts/*.js | R, S, X | Verified |
| E48 | D05 | Duplicate prevention test | documentation/evidence/configuration/E48_duplicate_prevention.md; screenshots/configuration/E48a_single_computer_record_per_pilot.jpg; screenshots/configuration/E48b_reimport_audit_ram_update.jpg | R, S | Verified |
| E49 | D05 | CMDB identification and reconciliation test | documentation/evidence/configuration/E49_cmdb_ire_results.md; screenshots/configuration/E49_ire_cis_discovery_source_importset.jpg | R, S | Verified (finding superseded, see E62) |
| E50 | D05 | LAB Service Desk navigation menu | documentation/evidence/configuration/E50_lab_service_desk_menu.md; screenshots/configuration/E50_lab_service_desk_modules.jpg; configuration/exports/LAB_service_desk_menu_modules.csv | R, S, X | Verified |

Note: configuration/exports and configuration/transform_scripts reflect the state after the Milestone 1 model changes (computer model_id field map and infrastructure model lookup).

## Milestone 1 (collected 2026-12-09)

| ID | Deliverable | Description | Files | Type | Result |
|---|---|---|---|---|---|
| E60 | D05 | Synthetic dataset validation (285 records, 87/87 checks) | documentation/evidence/milestone-1/E60_synthetic_dataset_validation.md; documentation/DATA_VALIDATION_REPORT.md; data/IMPORT_MANIFEST.md | R | Passed |
| E61 | D05 | Staging loads ISET0010005-0010009 | documentation/evidence/milestone-1/E61_staging_loads.md | R | Passed |
| E62 | D05 | 15 LAB hardware product models | documentation/evidence/milestone-1/E62_product_models.md | R | Passed |
| E63 | All | Pre-flight baseline and final integrity audit | documentation/evidence/milestone-1/E63_preflight_and_final_integrity.md | R | Passed |
| E64 | D06 | 100 employees (TH0001007) | documentation/evidence/milestone-1/E64_user_import_validation.md; screenshots/milestone-1/E64a_user_transform_TH0001007.jpg; screenshots/milestone-1/E64b_lab_users_list_100.jpg | R, S | Passed |
| E65 | D07 | 100 computers and assets (TH0001008) | documentation/evidence/milestone-1/E65_computer_import_validation.md; screenshots/milestone-1/E65a_computer_transform_TH0001008.jpg; screenshots/milestone-1/E65b_lab_computers_list_100.jpg | R, S | Passed |
| E66 | D08 | 20 infrastructure CIs (TH0001009) | documentation/evidence/milestone-1/E66_infrastructure_ci_import_validation.md; screenshots/milestone-1/E66a_infra_transform_TH0001009.jpg; screenshots/milestone-1/E66b_lab_infra_cis_list_20.jpg | R, S | Passed |
| E67 | D09 | 40 incidents (TH0001010) incl. exception E67-X1 | documentation/evidence/milestone-1/E67_incident_import_validation.md; screenshots/milestone-1/E67a_incident_transform_TH0001010.jpg; screenshots/milestone-1/E67b_lab_incidents_list_40.jpg | R, S | Passed after remediation |
| E68 | D10 | 10 knowledge articles (TH0001011) incl. E68-X1 | documentation/evidence/milestone-1/E68_knowledge_import_validation.md; screenshots/milestone-1/E68a_kb_transform_TH0001011.jpg; screenshots/milestone-1/E68b_lab_kb_articles_list_10.jpg | R, S | Accepted, publication deferred |
| E69 | D11 | 15 catalog requests incl. E69-X1 | documentation/evidence/milestone-1/E69_service_request_validation.md; screenshots/milestone-1/E69a_lab_requested_items_15.jpg; screenshots/milestone-1/E69b_lab_request_approvals_8.jpg | R, S | Passed |

## Milestone 2 - Block B01: operational service desk preparation (collected 2026-12-09)

| ID | Deliverable | Description | Files | Type | Result |
|---|---|---|---|---|---|
| E70 | D12 | Read-only baseline of M1 environment; observations M2-X1 (SLA breaches, system updates on P1 incidents) and M2-X3 (duplicate KB numbers) | documentation/evidence/milestone-2/E70_m2_baseline.md | R | Verified |
| E71 | D12 | Six LAB operational queues (14/5/4/3/10/4) | documentation/evidence/milestone-2/E71_operational_queues.md; screenshots/milestone-2/E71a-E71f_queue_*.jpg | R, S | Verified |
| E72 | D12 | 14 incident SLA definitions; 9 apply to LAB incidents | documentation/evidence/milestone-2/E72_sla_definitions.md | R | Verified |
| E73 | D13 | Technician lab.tech01 (itil, LAB Tier 1) and impersonation access test; observation M2-X2 (automatic membership) | documentation/evidence/milestone-2/E73_technician_account.md; screenshots/milestone-2/E73a_technician_direct_roles_itil_only.jpg; screenshots/milestone-2/E73b_technician_group_memberships.jpg; screenshots/milestone-2/E73c_impersonated_technician_tier1_queue.jpg | R, S | Verified |
| E74 | D14 | Exercise selection (5 incidents, 1 request, 1 article) | documentation/evidence/milestone-2/E74_exercise_selection.md; documentation/M2_EXERCISE_PLAN.md | R | Complete |
| E75 | D13 | M2-X2 Least-Privilege Access Remediation: before/after, platform re-add, post-change access test | documentation/evidence/milestone-2/E75_M2-X2_least_privilege_remediation.md; screenshots/milestone-2/E75a_before_memberships_conditional_script_writer.jpg; screenshots/milestone-2/E75b_before_roles_itil_and_inherited_script_writer.jpg; screenshots/milestone-2/E75c_after_membership_readded_by_platform.jpg; screenshots/milestone-2/E75d_after_delete_audit_single_removal.jpg | R, S | Executed; blocked by platform control (open) |

## Milestone 2 - Accelerated operational execution (collected 2026-12-09)

Each evidence file E76-E84 opens with a line stating who performed the work; see also the README section [Development method and authorship](README.md#development-method-and-authorship).

| ID | Deliverable | Description | Files | Type | Result |
|---|---|---|---|---|---|
| E76 | D15 | EX-01 INC0010009 password reset - triage, ACTUAL vs SIMULATED diagnostics, escalation to LAB IAM | documentation/evidence/milestone-2/E76_EX-01_INC0010009_password_reset.md; screenshots/milestone-2/E76a_initial_five_exercise_incidents.jpg | R, S | Escalated (no reset claimed) |
| E77 | D16 | EX-02 INC0010003 intranet by hostname - DNS diagnostics, escalation to Network Operations, SLA-OBS-1 | documentation/evidence/milestone-2/E77_EX-02_INC0010003_dns.md | R | Escalated |
| E78 | D17 | EX-03 INC0010012 Windows Update stuck - endpoint diagnostics, On Hold, SLA pause | documentation/evidence/milestone-2/E78_EX-03_INC0010012_windows_update.md | R | On Hold - Awaiting Caller |
| E79 | D18 | EX-04 INC0010016 Outlook - M365 reachability, On Hold, SLA pause | documentation/evidence/milestone-2/E79_EX-04_INC0010016_outlook.md | R | On Hold - Awaiting Caller |
| E80 | D19 | EX-05 INC0010032 phishing - security evidence, escalation field limitation | documentation/evidence/milestone-2/E80_EX-05_INC0010032_phishing.md | R | With LAB Security Operations |
| E81 | D20 | EX-06 / WF-03 RITM0010012 manager approval and fulfilment | documentation/evidence/milestone-2/E81_EX-06_RITM0010012_approval_WF-03.md; screenshots/milestone-2/E81a_RITM0010012_before_manager_approval.jpg; screenshots/milestone-2/E81b_RITM0010012_after_order_fulfillment.jpg; screenshots/milestone-2/E81c_approval_record_approved_by_greer.jpg | R, S | Passed |
| E82 | D21 | EX-07 LAB IT Knowledge base, move of 10 drafts, KB0010006 publication, access tests, M2-X4 | documentation/evidence/milestone-2/E82_EX-07_LAB_IT_Knowledge_KB0010006.md; screenshots/milestone-2/E82a_KB0010006_draft_in_LAB_IT_Knowledge_with_platform_messages.jpg; screenshots/milestone-2/E82b_KB0010006_published_viewed_as_sage_wexford.jpg | R, S | Passed with finding |
| E83 | D22 | EX-08 Read-only PowerShell diagnostic toolkit, run 1 defects and fixes, run 2 outputs, publication sanitisation | documentation/evidence/milestone-2/E83_powershell_diagnostic_toolkit.md; scripts/diagnostics/*.ps1; documentation/evidence/milestone-2/diagnostics/ (run 1, superseded); documentation/evidence/milestone-2/diagnostics/run2/; screenshots/milestone-2/E83a_toolkit_run2_console.png | R, X | Passed |
| E84 | D23 | EX-09 SLA validation (4 policies) and workflows WF-01, WF-02, WF-03 | documentation/evidence/milestone-2/E84_sla_and_workflow_validation.md | R | Passed |
| E85 | D24 | EX-10 Milestone 2 operational acceptance report, incl. live verification (section 8) | documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md | R | Provisionally accepted by project owner 2026-12-09 (status reconciled in E90) |
| E86 | D21 | Governance case study: ACME-only IT knowledge base access | documentation/evidence/milestone-2/E86_governance_ACME_IT_knowledge_restriction.md | R | Documented |
| E87 | D24 | Outbound email verification: SMTP property, zero 'sent' emails, SMTP log, queue analysis | documentation/evidence/milestone-2/E87_outbound_email_verification.md | R | Verified |

## Milestone 3 - Portfolio publication (collected 2026-12-10)

Milestone 3 work was read-only with respect to the ServiceNow instance (no instance access was used) and without rewriting the private Git history. Nothing was published.

| ID | Deliverable | Description | Files | Type | Result |
|---|---|---|---|---|---|
| E88 | D25 | Security and history audit: working tree, all Git objects incl. unreachable, commit identities, 44 images (metadata and visual) | documentation/evidence/milestone-3/E88_security_and_history_audit.md; tools/validate_repository.py | R, X | Completed; 2 high findings (A-01 contained, A-02 corrected) |
| E89 | D26 | Sanitisation manifest of the public candidate: rules, per-file replacement counts, SHA-256 of every file | documentation/evidence/milestone-3/E89_sanitisation_manifest.md; tools/build_public_candidate.py | R, X | Generated by the build |
| E90 | D27 | Reconciliation of deliverables, evidence and acceptance reports, with hash re-verification | documentation/evidence/milestone-3/E90_reconciliation.md | R | Completed; 7 corrections |
| E91 | D28 | Six architecture and workflow diagrams (Mermaid; render-tested) | documentation/diagrams/ | D | Complete |
| E92 | D29 | GitHub README, including the development-method and authorship section | README.md | D | Complete |
| E93 | D30 | Technical guide: configuration inventory and reproduction instructions | documentation/TECHNICAL_GUIDE.md | D | Complete |
| E94 | D31 | Diagnostic toolkit documentation (parser- and redaction-tested) | scripts/diagnostics/README.md | D | Complete |
| E95 | D32 | Security findings and limitations register | documentation/SECURITY_FINDINGS_AND_LIMITATIONS.md | D | Complete |
| E96 | D33 | Interview and demonstration guide (retained in the private working repository; not part of the public portfolio) | | D | Complete |
| E97 | D34 | Publication readiness validation and Milestone 3 report | documentation/M3_PUBLICATION_READINESS_REPORT.md | R | Ready for owner review; not published |

## Numbering reconciliation (2026-12-09)
- Evidence IDs are unique and sequential within each block: E08-E12 and E46-E50 (configuration), E60-E69 (Milestone 1), E70-E75 (Milestone 2 Block B01). E13-E45, E51-E59 and E98+ are unused. Milestone 2 continued with E76-E87 (2026-12-09); Milestone 3 used E88-E97 (2026-12-10). Gaps are intentional (IDs E08/E46/E64 were assigned by the project owner); no ID is reused.
- E75, first reserved for EX-01, was assigned to M2-X2; exercise reservations moved to E76-E82 in this index, DELIVERABLES.md and documentation/M2_EXERCISE_PLAN.md.
- E76-E82 kept their reserved assignment to EX-01..EX-07. E83-E85 follow the project owner's Milestone 2 list (toolkit, SLA/workflow testing, acceptance report). E86 was added for the governance case study requested on 2026-12-09 (attached to D21); E87 for the outbound-email verification (attached to D24).
- Exercise labels: EX-01..EX-07 = D15-D21 / E76-E82; EX-08 toolkit = D22 / E83; EX-09 SLA and workflow testing = D23 / E84; EX-10 final operational acceptance = D24 / E85, E87.
- Deliverables D01-D11 (Milestone 1) and provisional D12-D24 (Milestone 2): the original D01-D30 register was not found in the repository or past conversations, so D12-D24 form this project's working register; it maps one-to-one to EX-01..EX-10 as above and will be cross-referenced to D01-D30 only if that register is supplied.
- Milestone 3 (2026-12-10): D25-D34 map one-to-one to the ten Milestone 3 tasks and to E88-E97. The working register now has 34 entries, which confirms it is not the original D01-D30 register.

## Known evidence limitations
- Screenshots were taken in a narrow browser side panel at reduced page zoom; some columns are cut off. The reports hold the complete values.
- Exports are JSON/CSV/JS from Table API reads, not native ServiceNow XML unload files.
- The menu (E50) was not captured as rendered in the navigator.
