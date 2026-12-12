# E65 - Computer import validation (D07)
Collected 2026-12-09 14:35-14:46 ET. Method: read-only Table API queries in the authenticated browser session.

Source: data/lab_computers.csv (SHA-256 prefix bc15fa289ef4e0c2)
Staging: ISET0010006 -> u_lab_computer_import (LAB Computer Import), 100 rows, LABSN-PC-0001..0100
Transform: LAB Computer Transform -> CMDBTransformUtil (Identification and Reconciliation Engine), run TH0001008, approved by user 14:35 ET
Product models: 4 LAB hardware models pre-created (Dell Latitude 5450, Latitude 7450, OptiPlex 7020 Micro, Precision 3680 Tower); field map u_model_number -> model_id with choice action "reject"

| Measure | Expected | Actual |
|---|---|---|
| Transform state | Complete | Complete |
| Total / ignored (IRE write path) | 100 / 100 | 100 / 100 |
| Inserts / updates / errors / skipped | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| cmdb_ci_computer total | 857 -> 957 | 857 -> 957 |
| cmdb_ci total | 2786 -> 2886 | 2786 -> 2886 |
| LAB-WS computers (incl. pilot LAB-WS-0000) | 1 -> 101 | 1 -> 101 |
| CI records per LABSN-PC serial (incl. pilot) | 101 | 101 (no duplicates) |
| Field-level match to source (name, serial, asset tag, model, assigned user, department, company, manufacturer, RAM, IP, OS version) | 100 | 100 |
| Class cmdb_ci_computer, discovery_source ImportSet | 100 | 100 |
| CIs linked to a LAB product model | 100 | 100 |
| Hardware assets created by "Asset - Create asset delayed sync" (15-min job) | 100 | 100 (alm_hardware 904 -> 1004) |
| Assets tagged LAB-PC-xxxx | 100 | 100 |
| Assets linked to "Unknown" model | 0 | 0 |
| "Unknown" product models | 6 (unchanged) | 6 |
| Product models total | 219 (unchanged) | 219 |
| Pilot LAB-WS-0000 | unchanged | mod count 2, updated 2026-12-09 18:30:06 UTC (unchanged) |
| Non-LAB CIs modified during run | 0 | 0 |

Note: assets are created asynchronously by the scheduled job "Asset - Create asset delayed sync" (every 15 minutes); they appeared at the 14:45 ET run.
Result: PASS
Screenshots: screenshots/E65a_computer_transform_TH0001008.jpg, screenshots/E65b_lab_computers_list_100.jpg
