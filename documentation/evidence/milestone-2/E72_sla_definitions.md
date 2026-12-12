# E72 - SLA definitions and applicability to LAB incidents (D12)
14 active SLA definitions on the incident table. No definitions were changed.

| Definition | Type | Duration | Applies to LAB incidents | LAB SLA records |
|---|---|---|---|---|
| Priority 1 response (15 minutes) | SLA | 15 min | Yes (P1) | 2 |
| Priority 1 resolution (1 hour) | SLA | 1 h | Yes (P1) | 2 |
| Priority 2 response (1 hour) | SLA | 1 h | Yes (P2) | 8 |
| Priority 2 resolution (8 hour) | SLA | 8 h | Yes (P2) | 8 |
| Priority 3 response (4 hours) | SLA | 4 h | Yes (P3) | 8 |
| Priority 3 resolution (1 day) | SLA | 1 day | Yes (P3) | 8 |
| Priority 4 response (8 hours) | SLA | 8 h | Yes (P4) | 14 |
| Priority 4 resolution (2 day) | SLA | 2 days | Yes (P4) | 14 |
| Priority 5 response (40 hours) | SLA | 40 h | Yes (P5) | 8 |
| ATF - test all conditions | SLA | 1 h | No (short description "ATF SLA Incident 2") | 0 |
| ATF - test start/pause/stop conditions | SLA | 1 h | No (short description "ATF SLA Incident") | 0 |
| Database group resolution (P1 only) | OLA | 1 h | No (assignment group Database) | 0 |
| Network group resolution | OLA | 4 h | No (demo group Network, not LAB Network Operations) | 0 |
| SAN 001 contract resolution (3.5 hour) | Underpinning contract | 3.5 h | No (contract-specific) | 0 |
| Total | | | 9 of 14 apply | 72 |

Notes
- There is no Priority 5 resolution SLA in this instance; P5 incidents carry only a response SLA.
- Response SLAs exclude some assignment groups in their start conditions ("Assignment group is not ..."); all LAB groups attach normally (observed: 72 records).
- Breaches as of 19:28 ET: 12 (see E70, M2-X1).
