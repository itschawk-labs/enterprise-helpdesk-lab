# E90 - Reconciliation of deliverables, evidence and acceptance reports (D27)

**Date:** 2026-12-10 · **Performed by:** Claude (AI assistant), from repository content only (the ServiceNow instance was not accessed in Milestone 3) · **Tools:** `tools/validate_repository.py`, hash recomputation, manual cross-reading of DELIVERABLES.md, EVIDENCE_INDEX.md, PROJECT_STATUS.md and both acceptance reports.

## 1. Checks performed
| # | Check | Result |
|---|---|---|
| 1 | Every path cited in EVIDENCE_INDEX.md exists (globs and ranges expanded) | PASS after corrections (see run in E97) |
| 2 | Every evidence, screenshot, script, configuration and data file is referenced by the index or a document | 1 orphan found (`data/01_companies.csv`) - corrected (C4) |
| 3 | Every deliverable cites evidence IDs present in the index; every evidence row cites an existing deliverable | PASS (D01-D34, E08-E97) |
| 4 | Status of each deliverable agrees across DELIVERABLES.md, EVIDENCE_INDEX.md, PROJECT_STATUS.md and the acceptance reports | 1 disagreement (D24/E85) - corrected (C3) |
| 5 | Six dataset SHA-256 values in data/IMPORT_MANIFEST.md | 6/6 match |
| 6 | Dataset regeneration (`generate_lab_data.py`, seed 20261209) in a scratch copy | 87/87 checks; all six CSV files byte-identical |
| 7 | CSV row counts against data/import_manifest.json | 6/6 match (285 records) |
| 8 | Guard-script SHA-256 prefixes and lengths recorded in E47 against `configuration/transform_scripts/` (final newline excluded, as E47 states) | 4/5 match. LAB Infrastructure CI differs (2,241 -> 2,553 bytes): changed deliberately in Milestone 1 to add the model lookup (E62), after E47 was recorded; the deployed hash of the new version was not re-recorded. Explained, not re-verifiable without the instance |
| 9 | E83 run-2 summary table against the headers of the run-2 reports | 5/5 match |
| 10 | All JSON files parse | 13/13 at audit time |
| 11 | Headline figures repeated across documents (285 records; 87/87 checks; queues 14/5/4/3/10/4; 391 send-ready demo emails; 43 LAB incidents after M2) | consistent |
| 12 | Authorship statements across M2 documents | consistent; the M2 exercise plan's original "owner performs every action" role statement is explicitly superseded in its section 7 |
| 13 | Claims in the repository about its own Git history | **1 false claim** (A-02) - corrected (C1, C2) |

## 2. Corrections made
| ID | File(s) | Was | Now |
|---|---|---|---|
| C1 | documentation/evidence/milestone-2/E83_powershell_diagnostic_toolkit.md | "commit 2c7e0a3 was amended ... no reachable commit holds them" | states the amend never happened, the raw values remain in the private commit, and how the public candidate avoids them (E88 A-02) |
| C2 | PROJECT_STATUS.md | "local history amended so no reachable commit holds the raw values" | corrected statement and instruction not to push the private repository publicly |
| C3 | EVIDENCE_INDEX.md (E85); documentation/M2_OPERATIONAL_ACCEPTANCE_REPORT.md (D24 row) | "Submitted" | "provisionally accepted by the project owner 2026-12-09", matching DELIVERABLES.md and PROJECT_STATUS.md; D24 row also cites E87 |
| C4 | EVIDENCE_INDEX.md (E09) | pilot company source file not referenced | `data/01_companies.csv` added to E09 |
| C5 | documentation/evidence/configuration/E47_validation_and_guard_scripts.md | local copies "in exports/transform_scripts/" | `configuration/transform_scripts/`, with a note on the Infrastructure CI change (check 8) |
| C6 | EVIDENCE_INDEX.md numbering note; DELIVERABLES.md and PROJECT_STATUS.md status lines | "E88+ unused"; "Milestone 3 not started" | E88-E97 assigned to Milestone 3; M3 status and register D25-D34 added |
| C7 | README.md | skeleton listing Wireshark, Postman and "REST API integration" as environment and scope | replaced by the portfolio README; undelivered outline items are stated as not delivered (TECHNICAL_GUIDE.md section 1) |

No evidence value (counts, times, record numbers, outcomes) was changed. Historical statements inside the acceptance reports, such as "Milestone 3 was not started" in the M2 report, were left as written because they were true when written.

## 3. Register after reconciliation
| Milestone | Deliverables | Evidence | Status |
|---|---|---|---|
| 1 | D01-D11 | E08-E12, E46-E50, E60-E69 | Accepted 2026-12-09 |
| 2 | D12-D24 (provisional IDs) | E70-E87 | Provisionally accepted 2026-12-09; M2-X2 open |
| 3 | D25-D34 (provisional IDs) | E88-E97 | Complete 2026-12-10, pending owner review |

The original D01-D30 register is still unavailable; D12-D34 remain this project's working register.

## 4. Items that cannot be reconciled from the repository
- Current live state of the instance after 2026-12-09 21:25 ET (last live verification, M2 report section 8). Milestone 3 had no instance access by design.
- The deployed hash of the updated Infrastructure CI guard script (check 8).
- Whether the owner personally performed any Milestone 1 configuration step: the record does not say, so the authorship record attributes it to the AI assistant.
