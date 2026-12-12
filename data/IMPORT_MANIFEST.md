# Import Manifest - Milestone 1

Generated 2026-12-09 21:27 by `scripts/generate_lab_data.py` (seed 20261209). Total records: 285.

| Order | File | Records | Load into | Transform | Target | Unique key |
|---|---|---|---|---|---|---|
| 1 | `data/lab_users.csv` | 100 | LAB User Import (u_lab_user_import) | LAB User Transform | sys_user | user_name (coalesce) |
| 2 | `data/lab_computers.csv` | 100 | LAB Computer Import (u_lab_computer_import) | LAB Computer Transform | cmdb_ci_computer via IRE | serial_number (Hardware identification rule) |
| 3 | `data/lab_infrastructure_cis.csv` | 20 | LAB Infrastructure CI Import (u_lab_infra_ci_import) | LAB Infrastructure CI Transform | cmdb_ci_* classes via IRE | serial_number (Hardware identification rule) |
| 4 | `data/lab_incidents.csv` | 40 | LAB Incident Import (u_lab_incident_import) | LAB Incident Transform | incident | correlation_id = lab_id |
| 5 | `data/lab_kb_articles.csv` | 10 | LAB Knowledge Import (u_lab_kb_import) | LAB Knowledge Transform | kb_knowledge | short_description (coalesce) |
| 6 | `data/lab_service_requests.csv` | 15 | Not imported | Service Catalog order (normal request lifecycle) | sc_request / sc_req_item | request_id kept in request notes |

## Notes

- **data/lab_users.csv**: Run the transform twice if any manager lookup is skipped; rows are ordered managers-first so one pass should resolve all.
- **data/lab_computers.csv**: Requires users loaded first (assigned_to). Platform asset management will create hardware assets and may create 'Unknown' product models (see E49).
- **data/lab_infrastructure_cis.csv**: Rows show 'Ignored' on success because IRE performs the write.
- **data/lab_incidents.csv**: Requires users and CIs loaded first. Existing LAB incidents are never overwritten on re-run.
- **data/lab_kb_articles.csv**: Requires users loaded first (author).
- **data/lab_service_requests.csv**: Do not load into request tables. Order through the catalog after approval.

## Procedure (ServiceNow)

1. System Import Sets > Load Data > Existing table > select the staging table > upload the CSV (header row 1).
2. Review the loaded rows (count must match the Records column).
3. Request approval, then run the transform from the import set's Transform link.
4. Check the transform history: Errors must be 0. For CMDB files, success rows show Ignored.

## SHA-256

- `data/lab_users.csv` 5c096d3530b5bd8bdf624b80564416d4ab3e6e3160da083c253ac6b2709c7200
- `data/lab_computers.csv` bc15fa289ef4e0c29a62d363d4aacdb34b08714900c242c8587abd2b95923cde
- `data/lab_infrastructure_cis.csv` a2173dfa55bb13a35dd668273362a585efad69efdbdd82ac5d318898afb02075
- `data/lab_incidents.csv` 4f1daa86be8c34e4f56fa0e93db0167b2f80f53ba9ea209ab59d5333fcddea8d
- `data/lab_kb_articles.csv` c8b37ca0fcd0be94ced9bdace1aff9cc273d689acb192e4783073e5de2d28259
- `data/lab_service_requests.csv` 982cf03fefef2ac88e54a82d6f5bfd64ebf4d0da64b1725a1b686546361c363c
