# E64 - Employee import validation (D06)
Collected 2026-12-09 14:31-14:33 ET. Method: read-only Table API queries in the authenticated browser session.

Source: data/lab_users.csv (SHA-256 prefix 5c096d3530b5bd8b; 87/87 validation checks passed on the attached copy)
Staging: ISET0010005 -> u_lab_user_import (LAB User Import), 100 rows, LAB-EMP-0001..0100, 0 duplicate keys, 0 empty required values
Transform: LAB User Transform (coalesce user_name), run TH0001007, approved by user 14:31 ET

| Measure | Expected | Actual |
|---|---|---|
| Transform state | Complete | Complete |
| Total / inserts | 100 / 100 | 100 / 100 |
| Updates / errors / skipped / ignored | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| sys_user total | 645 -> 745 | 645 -> 745 |
| lab.* users (incl. pilot) | 1 -> 101 | 1 -> 101 |
| Import rows in state "inserted" | 100 | 100 |
| Department matches source | 100 | 100 |
| Company = Northstar Technologies - LAB | 100 | 100 |
| Manager matches source (95 with manager, 5 directors without) | 100 | 100 |
| Email and employee number match source | 100 | 100 |
| Active and not locked out | 100 | 100 |
| Roles assigned to lab.* users | 0 | 0 (sys_user_has_role total unchanged 5335) |
| Group memberships for lab.* users | 0 | 0 (sys_user_grmember unchanged 184) |
| Duplicate emails among LAB users | 0 | 0 |
| Pilot user lab.pilot.user | unchanged | mod count 0, updated 2026-12-09 18:22:32 UTC (unchanged) |
| Non-LAB users modified during run | 0 | 0 |

Result: PASS
Screenshots: screenshots/E64a_user_transform_TH0001007.jpg, screenshots/E64b_lab_users_list_100.jpg
