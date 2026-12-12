# E61 - Staging loads (D05)
Method: System Import Sets > Load Data (create_import_set.do) > Existing table > File, header row 1; no transform at load. Verified by read-only queries 2026-12-09 14:28-14:30 ET.

| Import set | Staging table | Rows | Key range | Duplicate keys | Empty required | State |
|---|---|---|---|---|---|---|
| ISET0010005 | u_lab_user_import | 100 | LAB-EMP-0001..0100 | 0 | 0 | loaded, 100 pending |
| ISET0010006 | u_lab_computer_import | 100 | LABSN-PC-0001..0100 | 0 | 0 | loaded, 100 pending |
| ISET0010007 | u_lab_infra_ci_import | 20 | LAB-CI-0001..0020 | 0 | 0 | loaded, 20 pending |
| ISET0010008 | u_lab_incident_import | 40 | LAB-INC-0001..0040 | 0 | 0 | loaded, 40 pending |
| ISET0010009 | u_lab_kb_import | 10 | LAB-KB-001..010 | 0 | 0 | loaded, 10 pending |

- No new staging columns created (column counts unchanged: 11/16/14/13/7)
- Long text intact: KB HTML 7,079 chars and incident descriptions 3,880 chars equal the source exactly
- Pilot staging rows (ISET0010002-0010004) remain in separate import sets and were not re-processed
