# E66 - Infrastructure CI import validation (D08)
Collected 2026-12-09 15:13-15:17 ET. Method: read-only Table API queries in the authenticated browser session.

Source: data/lab_infrastructure_cis.csv (SHA-256 prefix a2173dfa55bb13a3)
Staging: ISET0010007 -> u_lab_infra_ci_import (LAB Infrastructure CI Import), 20 rows, LAB-CI-0001..0020
Transform: LAB Infrastructure CI Transform -> sn_cmdb.IdentificationEngine.createOrUpdateCI (source ImportSet), run TH0001009, approved by user 15:13 ET
Product models: 11 LAB hardware models pre-created; onBefore script resolves model by manufacturer + name and errors if not found

| Measure | Expected | Actual |
|---|---|---|
| Transform state | Complete | Complete |
| Total / ignored (IRE write path) | 20 / 20 | 20 / 20 |
| Inserts / updates / errors / skipped | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| cmdb_ci total | 2886 -> 2906 | 2886 -> 2906 |
| LAB-CI correlation IDs (incl. pilot LAB-CI-0000) | 1 -> 21 | 1 -> 21 |
| Classes: 6 win server, 4 linux server, 2 router, 4 switch, 2 firewall, 2 storage server | 6 classes | 6 classes, counts as expected |
| Field-level match (name, class, serial, IP, manufacturer, model, support group, company, install status, discovery source) | 20 | 20 |
| Server OS version matches source | 10 | 10 |
| CI records per LABSN-CI serial | 20 | 20 (no duplicates) |
| CIs linked to a LAB product model | 20 | 20 |
| Hardware assets created by 15:15 ET asset sync | 16 (categories exist) | 16: Windows Server 6, Linux Server 4, IP Router 2, IP Switch 4 |
| Assets linked to "Unknown" model | 0 | 0 |
| CIs without asset (no model category in instance) | 4 | 4: LAB-FW-EDGE01, LAB-FW-VPN01, LAB-NAS-01, LAB-NAS-02 |
| alm_hardware total | 1004 -> 1020 | 1004 -> 1020 |
| "Unknown" models / total models | 6 / 219 (unchanged) | 6 / 219 |
| Pilot LAB-SRV-0000 | unchanged | mod count 1, updated 2026-12-09 18:30:05 UTC (unchanged) |
| Non-LAB CIs modified during run | 0 | 0 |

Result: PASS (4 firewall/storage CIs have no asset by design: no model category exists; no categories were added)
Screenshots: screenshots/E66a_infra_transform_TH0001009.jpg, screenshots/E66b_lab_infra_cis_list_20.jpg
