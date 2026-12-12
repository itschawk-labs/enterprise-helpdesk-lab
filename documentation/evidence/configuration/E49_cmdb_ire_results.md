# E49 - CMDB identification and reconciliation results (textual execution report)

Instance: <instance>.service-now.com | Collected: 2026-12-09 ~13:40-13:55 ET | Method: read-only Table API queries through the authenticated browser session (no credentials used or stored). Instance list/form times are shown in the instance's display time zone; API created-on values are UTC.
| CI | Class | Serial | Discovery source | Created (instance time) | Notes |
|---|---|---|---|---|---|
| LAB-WS-0000 | Computer | LABSN-PC-0000 | ImportSet | 2026-12-09 10:22:37 | manufacturer Dell Inc., assigned to Pilot User, dept LAB Operations, company resolved |
| LAB-SRV-0000 | Windows Server | LABSN-SRV-0000 | ImportSet | 2026-12-09 10:22:38 | support group LAB Systems Administration, correlation_id LAB-CI-0000 |

Import set rows show state "Ignored / Row transform ignored by onBefore script". This is expected: the onBefore script hands the row to IRE and then skips the direct insert.
Result: VERIFIED. Both CIs were created through IRE with discovery_source = ImportSet, and the re-import updated the existing CI (see E48).
FINDING: at 18:30 UTC, platform asset management automatically set asset and model_id on both pilot CIs. It created 2 hardware assets (asset tag LAB-PC-0000 and an untagged server asset) and 2 separate "Unknown" product models (cmdb_model, created by admin). At 120 CIs this could create many duplicate "Unknown" models. Recommendation before bulk import: add a model reference to the computer and infrastructure CSVs, or pre-create a small set of LAB product models. Nothing was changed to fix this.

## Update 2026-12-09 (Milestone 1) - finding superseded
Further investigation showed that "Unknown" product models are created once per model category, not once per CI. The pilot created one each for Computer and Windows Server. To make CI models explicit, 15 LAB product models were created and both CMDB maps now resolve model_id (E62). The Milestone 1 imports added no "Unknown" models (count stays 6; E63, E65, E66).
