# E47 - Import validation and guard scripts (textual execution report)

Instance: <instance>.service-now.com | Collected: 2026-12-09 ~13:40-13:55 ET | Method: read-only Table API queries through the authenticated browser session (no credentials used or stored). Instance list/form times are shown in the instance's display time zone; API created-on values are UTC.
5 onBefore scripts (order 100, active), one per map except LAB Company Transform.

| Map | Guard rules | Length | SHA-256 (first 16) |
|---|---|---|---|
| LAB User | user_name must start "lab."; email must end @example.com/.org/.net | 459 | 6f7710e429ae312f |
| LAB Computer | name must start "LAB-"; serial_number required; write through CMDBTransformUtil (IRE) | 803 | 71879d20d4a9880e |
| LAB Infrastructure CI | class allow-list (6 classes); name "LAB-"; serial required; IRE createOrUpdateCI | 2241 | 72e7d0c96a2b5077 |
| LAB Incident | lab_id must start "LAB-INC-"; existing incidents never updated | 449 | 2ce8cb0463f8e18f |
| LAB Knowledge | title must start "LAB:"; existing articles never updated | 340 | 204729f51184cfc0 |

Integrity: the hash and length of each deployed script were computed in the browser and matched the local copies in configuration/transform_scripts/ exactly (path corrected 2026-12-10, E90; the Infrastructure CI script was later changed in Milestone 1, E62, so its current hash differs - see E90). The hashes exclude the files' final newline.
Live guard test (pilot): user lab.guard.test with guard.test@<non-reserved-domain> -> TH0001003 "Complete with errors", Inserts 0, Errors 1, message "LAB guard: email must use example.com, example.org or example.net". sys_user records created: 0.
Result: VERIFIED for the User guard. The other guards are verified by configuration only; their reject paths were not live-tested, to avoid creating extra records.
