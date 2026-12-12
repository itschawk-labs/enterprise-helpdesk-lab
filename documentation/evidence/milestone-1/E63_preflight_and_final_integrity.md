# E63 - Pre-flight baseline and final integrity audit (all deliverables)
Baseline taken 2026-12-09 14:14 ET before any Milestone 1 import; final audit 2026-12-09 16:30 ET. Read-only queries.

| Table / control | Baseline | Final | Change explained by |
|---|---|---|---|
| sys_user | 645 | 745 | +100 LAB employees (D06) |
| LAB employees (excl. pilot) | 0 | 100 | D06 |
| Role assignments (sys_user_has_role) | 5335 | 5335 | none assigned to LAB users |
| cmdb_ci | 2786 | 2906 | +100 computers (D07), +20 infrastructure CIs (D08) |
| alm_hardware | 904 | 1020 | +116 assets by "Asset - Create asset delayed sync" (100 PCs + 16 servers/network) |
| cmdb_model | 219* | 219 | *after 15 LAB models (E62); no models added by imports |
| "Unknown" product models | 6 | 6 | none added |
| incident | 67 | 107 | +40 LAB incidents (D09) |
| LAB incidents New / assigned / resolved | - | 40 / 0 / 0 | E67-X1 remediated |
| task_sla on LAB incidents | 0 | 72 | native SLA attachment |
| kb_knowledge | 53 | 63 | +10 LAB articles, all Draft (D10) |
| sc_request | 1 | 16 | +15 LAB requests (D11) |
| sc_req_item / sc_task (LAB) | 0 / 0 | 15 / 8 | native fulfilment |
| sys_email send-ready | 391 | 391 | 80 LAB notifications set to send-ignored (42 incident, 38 request) |
| Emails sent today | 0 | 0 | glide.email.smtp.active=false throughout |
| INC0008111 | mod 1, 2019-07-22 21:05:48 | mod 1, 2019-07-22 21:05:48 | unchanged |
| Pilot records (lab.pilot.user, LAB-WS-0000, LAB-SRV-0000) | present | present, mod counts unchanged | unchanged |
| Demo data-lookup rule (Fred Luddy) | mod 2, 2016-01-25 | mod 2, 2016-01-25 | unchanged |
| Demo approval rule "Catalog Request Approval > $1000" | 2007-04-24 | 2007-04-24 | unchanged |
| Non-LAB incidents / KB articles updated today | - | 0 / 0 | - |
| Non-LAB users updated today | - | 2 | mid_server_default and walkup, 18:30:04 UTC by a background process with no audited field changes; this timestamp already existed in the baseline taken before the user import, so it predates Milestone 1 imports |
