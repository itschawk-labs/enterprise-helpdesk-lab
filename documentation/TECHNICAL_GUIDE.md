# Technical guide and reproduction instructions

How the Enterprise IT Service Desk Laboratory is built, what is configured where, and how to rebuild it on a fresh ServiceNow Personal Developer Instance (PDI). Diagrams: [documentation/diagrams](diagrams/README.md). Development method: [README](../README.md#development-method-and-authorship).

## 1. Scope
| In the laboratory | Not in the laboratory (simulated or out of scope) |
|---|---|
| ServiceNow ITSM on a PDI (Brazil release): Incident, Service Catalog requests and approvals, Knowledge v3, CMDB with the Identification and Reconciliation Engine (IRE), SLA engine, assignment rules, business rules | Directory service (Active Directory / Entra ID), DNS zone for the fictional intranet, mail system, SIEM, the fictional callers' devices |
| One fictional company with 100 employees, 100 workstations, 20 infrastructure CIs, 40 incidents, 10 articles, 15 requests - all synthetic | Real users or real company data |
| Read-only PowerShell diagnostics run on one Windows 11 workstation | Remote execution on caller devices; any remediation or containment |
| | REST API integration, Wireshark and Postman work listed in the original project outline. Instance reads used the Table API through the browser session for evidence only; no integration was built |

## 2. Repository layout
| Path | Contents |
|---|---|
| `README.md`, `PROJECT_STATUS.md`, `DELIVERABLES.md`, `EVIDENCE_INDEX.md` | entry point, status, deliverable register D01-D34, evidence register E08-E97 |
| `data/` | six synthetic CSV datasets, the pilot company file, import manifest (Markdown and JSON, with SHA-256) |
| `scripts/generate_lab_data.py` | deterministic dataset generator and validator (Python 3 standard library) |
| `scripts/diagnostics/` | read-only PowerShell toolkit ([README](../scripts/diagnostics/README.md)) |
| `configuration/exports/` | transform maps (JSON), departments, assignment groups, menu modules (CSV) - read from the instance through the Table API |
| `configuration/transform_scripts/` | the five onBefore guard scripts as deployed |
| `documentation/` | acceptance reports, exercise plan, training guide, this guide, security findings, interview guide, diagrams |
| `documentation/evidence/` | evidence files by milestone; `milestone-2/diagnostics/` holds sanitised toolkit outputs |
| `screenshots/` | 44 UI and console screenshots referenced by the evidence files |
| `tools/` | `validate_repository.py` (publication checks), `build_public_candidate.py` (sanitised export) |

## 3. Prerequisites
- A ServiceNow PDI with admin access (the lab used the Brazil release; later releases should work but are untested). Use a fresh PDI: the guide assumes the stock demo data.
- Windows 10/11 with Windows PowerShell 5.1 or PowerShell 7, and Python 3 (standard library only; verified 2026-12-10 with Python 3.14: regeneration is byte-identical to the SHA-256 values in `data/IMPORT_MANIFEST.md`).
- Git.

## 4. Configuration inventory
| Item | Where it lives | Exported here? | Evidence |
|---|---|---|---|
| Company *Northstar Technologies - LAB* (Boston, United States) | core_company | `data/01_companies.csv` (source) | E08-E10 |
| 5 departments `LAB-DEPT-ADM/ENG/FIN/HR/OPS` | cmn_department | `configuration/exports/LAB_departments.csv` | E11 |
| 6 assignment groups (type itil, no email) | sys_user_group | `configuration/exports/LAB_assignment_groups.csv` | E12 |
| Staging tables `u_lab_company_import`, `u_lab_user_import`, `u_lab_computer_import`, `u_lab_infra_ci_import`, `u_lab_incident_import`, `u_lab_kb_import` | import set tables | created by the first CSV load | E46, E61 |
| 6 transform maps (field maps, coalesce keys) | sys_transform_map / sys_transform_entry | `configuration/exports/LAB_transform_maps_export.json` | E46 |
| 5 onBefore guard scripts | sys_transform_script | `configuration/transform_scripts/*.js` | E47 |
| 15 LAB hardware product models | cmdb_hardware_product_model | listed in E62 | E62 |
| *LAB Service Desk* application menu, 27 modules | sys_app_application / sys_app_module | `configuration/exports/LAB_service_desk_menu_modules.csv` | E50 |
| Technician `lab.tech01` (Sage Wexford), role itil, LAB Tier 1 | sys_user | documented | E73 |
| WF-01: two assignment rules (order 50, 60) | sysrule_assignment | **documented only** (spec in 6.6) | E84 |
| WF-02: business rule *LAB - SLA breach escalation (WF-02)* on task_sla | sys_script | **documented only** (spec in 6.7) | E84 |
| *LAB IT Knowledge* base and two user criteria | kb_knowledge_base, user_criteria | **documented only** | E82 |

Exports are JSON/CSV/JS built from Table API reads, not native XML update sets. A fully scripted rebuild therefore needs the manual steps below.

## 5. Rebuild part A - local (no instance needed)
```powershell
git clone <repository-url>
cd enterprise-helpdesk-lab

# regenerate the datasets (deterministic, seed 20261209) and re-validate them
python scripts/generate_lab_data.py
#   expected: "87 checks passed, 0 failed; 285 records"
#   and no change to the CSV files (git status shows only the manifest/report timestamps)

# validate the repository: secrets/PII scan, evidence register, links, data, diagrams
python tools/validate_repository.py
```
Note: `generate_lab_data.py` rewrites `data/IMPORT_MANIFEST.md`, `data/import_manifest.json` and `documentation/DATA_VALIDATION_REPORT.md` (timestamps change), even with `--validate`. The CSV files and their SHA-256 values must not change.

## 6. Rebuild part B - ServiceNow
Work as admin. Request nothing from real users: every identity below is fictional and uses `example.com`.

### 6.1 Safety baseline (do this first)
1. Confirm outbound email is off: system property `glide.email.smtp.active` = false. Keep it false for the whole lab (E87).
2. Record baseline counts you will compare later: users, CIs, incidents, `sys_user_has_role`, send-ready emails (the lab recorded 5,335 role assignments and 391 send-ready demo emails, E63).
3. Pick one untouched demo record as a canary (the lab used INC0008111) and note its update count.

### 6.2 Organisation
1. Load `data/01_companies.csv` (System Import Sets > Load Data, create table `u_lab_company_import`). Create transform map *LAB Company Transform* to core_company: name (coalesce), city, country. Transform; expect 1 insert.
2. Create the five departments and six groups from the CSV exports in `configuration/exports/` (manually or by import). Groups: type itil, no email.

### 6.3 Import configuration
1. For each dataset, do a first Load Data of the CSV to create the staging table (names in section 4).
2. Create each transform map with the field maps and coalesce keys in `LAB_transform_maps_export.json` (coalesce: user_name; correlation_id = lab_id for incidents; short_description for articles; CMDB maps write through IRE, so they have no coalesce field).
3. Add the onBefore script from `configuration/transform_scripts/` to each map except the company map (order 100). They reject rows that would touch non-LAB data and route CMDB rows through `CMDBTransformUtil` / `sn_cmdb.IdentificationEngine`.
4. Create the 15 product models in E62 (the Computer map resolves `model_id` by name; the Infrastructure CI script resolves manufacturer + model and errors if missing).
5. Optional: create the *LAB Service Desk* menu from `LAB_service_desk_menu_modules.csv` (role itil). The queue modules filter on group sys_ids, which differ per instance: re-point them to your groups.
6. Test the user guard with a single row whose email is not on an `example.*` domain: expect *Complete with errors*, 0 inserts (E47).

### 6.4 Load order and expected results (Milestone 1)
| # | File | Transform result | Native result |
|---|---|---|---|
| 1 | `lab_users.csv` | 100 inserts, 0 errors | 100 users; 95 with a manager |
| 2 | `lab_computers.csv` | 100 *Ignored* (IRE writes) | 100 computers; ~100 hardware assets after the 15-minute asset job |
| 3 | `lab_infrastructure_cis.csv` | 20 *Ignored* | 20 CIs in 6 classes; 16 assets (firewall and storage classes have no model category) |
| 4 | `lab_incidents.csv` | 40 inserts | 40 New incidents, 72 SLA records |
| 5 | `lab_kb_articles.csv` | 10 inserts | 10 Draft articles (Knowledge v3 creates Draft) |
| 6 | `lab_service_requests.csv` | not imported | order each row through the catalog as the requested-for user: 15 REQ / 15 RITM, 8 SCTASK, 8 approvals |

After step 4, set any notification emails generated by the import to send-ignored. Watch for the demo data-lookup rule that assigns *Inquiry/Help + Email* incidents to a demo user (E67-X1); the dataset already avoids that combination.

### 6.5 Technician account (Milestone 2)
Create `lab.tech01` (Sage Wexford, `sage.wexford@example.com`, employee LAB-TECH-0001, no password), grant **itil** only, add to *LAB Tier 1 Service Desk*. Test access by impersonation. Expect the platform to add the user to *Conditional Script Writer* while scripting governance is enabled; this cannot be removed durably without changing a global control (E75, M2-X2).

### 6.6 WF-01 routing - assignment rules (specification)
| Rule | Table | Condition | Assign to | Order |
|---|---|---|---|---|
| LAB Routing - Password reset to Identity and Access Management | incident | company is Northstar Technologies - LAB AND category is Password Reset | LAB Identity and Access Management | 50 |
| LAB Routing - Northstar default to Tier 1 Service Desk | incident | company is Northstar Technologies - LAB | LAB Tier 1 Service Desk | 60 |

Test with two new incidents with no group: Hardware -> Tier 1; Password Reset -> IAM (E84 section 2).

### 6.7 WF-02 SLA-breach escalation - business rule (specification)
| Property | Value |
|---|---|
| Table / when | task_sla, after update |
| Condition | `has_breached` changes to true; task is an incident; incident company is Northstar Technologies - LAB **and** correlation_id starts with `LAB-TEST` (scope restriction chosen by the owner) |
| Action | response SLA breached -> raise incident escalation to 1 - Moderate; resolution SLA breached -> raise to 2 - High; never lower it; add a work note beginning `[LAB automated escalation - WF-02]` |

The incident Escalation field is read-only to forms and the Table API, so a server-side rule is the supported way to set it (E80). Test with a P1 LAB-TEST incident and wait for the response (Moderate) and resolution (High) breaches. The deployed script was not exported; write and review your own against this specification.

### 6.8 Knowledge base for the LAB (EX-07)
1. Create *LAB IT Knowledge* (KB v3) with owner/manager a LAB engineering manager; publish flow *Knowledge - Approval Publish*.
2. Create user criteria *Northstar LAB users (read)* = company Northstar Technologies - LAB, and *Northstar LAB contributors* = the six LAB IT groups plus LAB Engineering and LAB Operations. Attach them as Can read / Can contribute.
3. **Remove the platform defaults** that a new base receives (*Any User* read, *has a role* contribute) from this base only, then verify that a non-LAB user cannot read it (E82 section 2).
4. Move the 10 Draft articles into the base; publish one by impersonating its author (Publish) and the KB manager (approve).

### 6.9 Verification checklist
Expected end state of the reference run: 43 LAB incidents (36 New, 2 In Progress, 2 On Hold, 3 closed test records); RITM0010012 in Order Fulfillment with SCTASK0010009; LAB IT Knowledge with 1 Published and 9 Draft; WF-01 and WF-02 active; 0 emails of type *sent*; demo records, demo rules and global SLA definitions unchanged (M2 acceptance report section 8).

## 7. Rebuild part C - diagnostics
See [scripts/diagnostics/README.md](../scripts/diagnostics/README.md). Run non-elevated, write to `diagnostic-output/` (git-ignored) and sanitise before committing anything.

## 8. Publishing a sanitised copy
```powershell
python tools/build_public_candidate.py --target ..\enterprise-helpdesk-lab-public --git-init
```
The script copies only tracked and non-ignored files, applies generic sanitisation rules, writes the manifest E89, creates a new single-commit history and runs `validate_repository.py --strict --history` on the result. It never pushes.

## 9. Known reproduction gaps
1. WF-01, WF-02 and the knowledge-base criteria are specified, not exported.
2. Menu modules reference group sys_ids from the original instance.
3. Some Milestone 1 behaviours depend on demo data (the demo approval rule for laptops over $1,000; the demo data-lookup rule). A non-demo instance will behave differently.
4. Hardware assets are created asynchronously by a scheduled job; check counts after it runs.
5. The ServiceNow work in Milestones 1 and 2 was executed by an AI assistant through a browser session; these steps were written from the evidence and have not been re-run end to end by a person.
