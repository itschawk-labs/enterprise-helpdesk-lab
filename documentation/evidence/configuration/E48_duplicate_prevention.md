# E48 - Duplicate prevention test results (textual execution report)

Instance: <instance>.service-now.com | Collected: 2026-12-09 ~13:40-13:55 ET | Method: read-only Table API queries through the authenticated browser session (no credentials used or stored). Instance list/form times are shown in the instance's display time zone; API created-on values are UTC.
Test: LAB-WS-0000 / serial LABSN-PC-0000 was imported twice through LAB Computer Import (ISET0010003): first with ram 16384, then with ram 32768.
Result: 1 CI only (records matching that serial or name: 1). sys_audit shows one update, ram 16384 -> 32768 at 18:23:01 UTC, user admin. No second CI was inserted.
Server LAB-SRV-0000: 1 record. Pilot user lab.pilot.user: 1 record.
Result: VERIFIED for CMDB identification. Coalesce re-run behaviour of the User, Incident and KB maps was not live-tested (configuration only).
