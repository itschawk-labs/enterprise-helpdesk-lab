# E08 - Company transform field mappings and coalescing (textual execution report)

Instance: <instance>.service-now.com | Collected: 2026-12-09 ~13:40-13:55 ET | Method: read-only Table API queries through the authenticated browser session (no credentials used or stored). Instance list/form times are shown in the instance's display time zone; API created-on values are UTC.
Map: LAB Company Transform (u_lab_company_import -> core_company), sys_id 9996853d73899310ddeff05d4ab8b70c

| Source | Target | Coalesce |
|---|---|---|
| u_name | name | true |
| u_city | city | false |
| u_country | country | false |

Map settings: active true; Run business rules true; Enforce mandatory fields "All Fields"; Create new record on empty coalesce fields false; Copy empty fields false; no transform scripts.
Result: VERIFIED. Coalesce is on name only.
Note: field maps were created as sys_transform_entry records directly (equivalent to Mapping Assist output), not through the Mapping Assist drag-and-drop page.
