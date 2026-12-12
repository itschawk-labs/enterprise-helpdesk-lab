# Data Validation Report - Milestone 1

Generated 2026-12-09 21:27. Result: **PASS** (87 passed, 0 failed).

## Record counts

| File | Records |
|---|---|
| `data/lab_users.csv` | 100 |
| `data/lab_computers.csv` | 100 |
| `data/lab_infrastructure_cis.csv` | 20 |
| `data/lab_incidents.csv` | 40 |
| `data/lab_kb_articles.csv` | 10 |
| `data/lab_service_requests.csv` | 15 |
| **Total** | **285** |

## Distributions

- Users by department: {'LAB Human Resources': 20, 'LAB Finance': 20, 'LAB Engineering': 20, 'LAB Operations': 20, 'LAB Administration': 20}
- Users by level: 5 directors (no manager), 10 managers, 85 staff
- Incidents by category: {'network': 11, 'password_reset': 6, 'software': 10, 'inquiry': 6, 'database': 1, 'hardware': 6}
- Incidents by group: {'LAB Tier 1 Service Desk': 14, 'LAB Network Operations': 4, 'LAB Tier 2 Technical Support': 5, 'LAB Identity and Access Management': 3, 'LAB Systems Administration': 4, 'LAB Security Operations': 10}
- Incidents by scenario: {'standard': 30, 'security': 10}
- Incidents with a linked CI: 31 of 40

## Checks

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | lab_users.csv: exact headers | PASS | employee_number,user_name,first_name,last_name,email,title,department,company,phone,manager_user_name,active |
| 2 | lab_users.csv: record count = 100 | PASS | 100 |
| 3 | lab_users.csv: no ragged rows | PASS | [] |
| 4 | lab_users.csv: values fit staging column lengths | PASS | [] |
| 5 | lab_users.csv: ASCII only | PASS | [] |
| 6 | lab_computers.csv: exact headers | PASS | asset_tag,name,serial_number,manufacturer,model_number,os,os_version,cpu_type,ram_mb,disk_space_gb,ip_address,mac_addres |
| 7 | lab_computers.csv: record count = 100 | PASS | 100 |
| 8 | lab_computers.csv: no ragged rows | PASS | [] |
| 9 | lab_computers.csv: values fit staging column lengths | PASS | [] |
| 10 | lab_computers.csv: ASCII only | PASS | [] |
| 11 | lab_infrastructure_cis.csv: exact headers | PASS | ci_id,ci_class,name,serial_number,ip_address,mac_address,manufacturer,model_number,os,os_version,short_description,suppo |
| 12 | lab_infrastructure_cis.csv: record count = 20 | PASS | 20 |
| 13 | lab_infrastructure_cis.csv: no ragged rows | PASS | [] |
| 14 | lab_infrastructure_cis.csv: values fit staging column lengths | PASS | [] |
| 15 | lab_infrastructure_cis.csv: ASCII only | PASS | [] |
| 16 | lab_incidents.csv: exact headers | PASS | lab_id,caller_user_name,short_description,description,category,subcategory,impact,urgency,contact_type,assignment_group, |
| 17 | lab_incidents.csv: record count = 40 | PASS | 40 |
| 18 | lab_incidents.csv: no ragged rows | PASS | [] |
| 19 | lab_incidents.csv: values fit staging column lengths | PASS | [] |
| 20 | lab_incidents.csv: ASCII only | PASS | [] |
| 21 | lab_kb_articles.csv: exact headers | PASS | article_id,short_description,text,knowledge_base,workflow_state,author_user_name,meta |
| 22 | lab_kb_articles.csv: record count = 10 | PASS | 10 |
| 23 | lab_kb_articles.csv: no ragged rows | PASS | [] |
| 24 | lab_kb_articles.csv: values fit staging column lengths | PASS | [] |
| 25 | lab_kb_articles.csv: ASCII only | PASS | [] |
| 26 | lab_service_requests.csv: exact headers | PASS | request_id,catalog_item,requested_for_user_name,quantity,notes |
| 27 | lab_service_requests.csv: record count = 15 | PASS | 15 |
| 28 | lab_service_requests.csv: no ragged rows | PASS | [] |
| 29 | lab_service_requests.csv: values fit staging column lengths | PASS | [] |
| 30 | lab_service_requests.csv: ASCII only | PASS | [] |
| 31 | Total records = 285 | PASS | 285 |
| 32 | Unique employee_number | PASS | [] |
| 33 | Unique user_name | PASS | [] |
| 34 | Unique email | PASS | [] |
| 35 | Unique phone | PASS | [] |
| 36 | Unique asset_tag | PASS | [] |
| 37 | Unique CI name (computers + infrastructure) | PASS | [] |
| 38 | Unique serial_number (computers + infrastructure) | PASS | [] |
| 39 | Unique ip_address (computers + infrastructure) | PASS | [] |
| 40 | Unique mac_address (computers + infrastructure) | PASS | [] |
| 41 | Unique ci_id | PASS | [] |
| 42 | Unique lab_id | PASS | [] |
| 43 | Unique KB article_id | PASS | [] |
| 44 | Unique KB title | PASS | [] |
| 45 | Unique request_id | PASS | [] |
| 46 | Employee IDs LAB-EMP-0001..0100 | PASS |  |
| 47 | Usernames start with lab. | PASS |  |
| 48 | Emails use @example.com | PASS |  |
| 49 | Phones match NNN-555-01xx | PASS |  |
| 50 | Users: company and active | PASS |  |
| 51 | Users: valid departments | PASS |  |
| 52 | Users: distributed across all 5 departments | PASS | {"LAB Human Resources": 20, "LAB Finance": 20, "LAB Engineering": 20, "LAB Operations": 20, "LAB Administration": 20} |
| 53 | Managers appear before direct reports | PASS | [] |
| 54 | Computers: LAB-PC/LAB-WS/LABSN-PC sequences 0001..0100 | PASS |  |
| 55 | Computers: Dell Inc. / Windows / Windows 11 Enterprise / status 1 | PASS |  |
| 56 | Computers: exactly one per employee | PASS |  |
| 57 | Computers: department matches assigned user | PASS |  |
| 58 | Computers: numeric RAM and disk | PASS |  |
| 59 | All IPs are RFC 1918 private | PASS |  |
| 60 | All MACs are unicast, locally administered | PASS |  |
| 61 | Infrastructure: classes in allowed list | PASS | {"cmdb_ci_win_server": 6, "cmdb_ci_linux_server": 4, "cmdb_ci_ip_router": 2, "cmdb_ci_ip_switch": 4, "cmdb_ci_ip_firewal |
| 62 | Infrastructure: LAB-prefixed id/name/serial | PASS |  |
| 63 | Infrastructure: valid support groups | PASS |  |
| 64 | Infrastructure: company and status 1 | PASS |  |
| 65 | Manufacturers already exist in instance (no new companies created) | PASS |  |
| 66 | Incidents: LAB-INC-0001..0040 | PASS |  |
| 67 | Incidents: callers are generated employees | PASS |  |
| 68 | Incidents: CI names exist in generated CIs (or blank) | PASS |  |
| 69 | Incidents: category valid | PASS |  |
| 70 | Incidents: subcategory valid for category (or blank) | PASS |  |
| 71 | Incidents: impact and urgency integers 1-3 | PASS |  |
| 72 | Incidents: contact_type valid | PASS |  |
| 73 | Incidents: assignment group valid | PASS |  |
| 74 | Incidents: 30 standard + 10 security | PASS | {"standard": 30, "security": 10} |
| 75 | Incidents: security scenarios assigned to LAB Security Operations | PASS |  |
| 76 | Incidents: no resolution evidence in text | PASS |  |
| 77 | KB: titles start with LAB: | PASS |  |
| 78 | KB: knowledge base IT, published | PASS |  |
| 79 | KB: authors are generated employees | PASS |  |
| 80 | KB: article body has a procedure | PASS |  |
| 81 | Requests: catalog items match verified names exactly | PASS | {"Standard Laptop": 4, "Install Software": 4, "Loaner Laptop": 3, "Wireless keyboard and  mouse": 4} |
| 82 | Requests: requested_for are generated employees | PASS |  |
| 83 | Requests: quantity positive integer | PASS |  |
| 84 | Requests: keyboard orders carry the mandatory justification | PASS |  |
| 85 | Pilot records excluded (no pilot IDs, names, serials, IPs, users) | PASS | [] |
| 86 | No credential-like content | PASS |  |
| 87 | No non-reserved email domains | PASS |  |

## Known considerations

- `Wireless keyboard and  mouse` contains two spaces; this is the exact catalog item name in the instance.
- Hardware, database and password_reset incidents have a blank subcategory, per the verified mapping list.
- `os` uses existing instance choice values (Windows, Linux Red Hat); realistic versions are in `os_version`.
- `model_number` is a text field; it does not set the CI's product model reference. Asset management may still create 'Unknown' models on import (evidence E49).
- Network gear and storage rows intentionally leave `os`/`os_version` blank.
- Incident descriptions contain symptoms only; no resolution notes, work notes or closure data.

