# E46 - Custom LAB transform maps (textual execution report)

Instance: <instance>.service-now.com | Collected: 2026-12-09 ~13:40-13:55 ET | Method: read-only Table API queries through the authenticated browser session (no credentials used or stored). Instance list/form times are shown in the instance's display time zone; API created-on values are UTC.
Count: 6. All have active true; Run business rules true; Enforce mandatory fields "All Fields"; Create new on empty coalesce false; Copy empty fields false.

| Map | Source -> Target | Field maps | Match key |
|---|---|---|---|
| LAB Company Transform | u_lab_company_import -> core_company | 3 | name (coalesce) |
| LAB User Transform | u_lab_user_import -> sys_user | 11 | user_name (coalesce) |
| LAB Computer Transform | u_lab_computer_import -> cmdb_ci_computer | 16 | IRE (serial_number) |
| LAB Infrastructure CI Transform | u_lab_infra_ci_import -> cmdb_ci_hardware | 6 + script payload | IRE (serial_number) |
| LAB Incident Transform | u_lab_incident_import -> incident | 13 | correlation_id = lab_id (coalesce) |
| LAB Knowledge Transform | u_lab_kb_import -> kb_knowledge | 6 | short_description (coalesce) |

Reference handling: unknown department/company (users), caller/group/company (incidents) and knowledge base reject the row. Optional references (manager, assigned_to, manufacturer, cmdb_ci, author) are ignored if not found. Choice fields on incidents and KB workflow state reject unknown values; computer OS ignores unknown values. No map is set to create reference or choice records.
Built-in maps unchanged: User (7 entries, last updated 2015-07-07) and Computer (10 entries, last updated 2015-07-07).
Result: VERIFIED. Full export: exports/LAB_transform_maps_export.json
