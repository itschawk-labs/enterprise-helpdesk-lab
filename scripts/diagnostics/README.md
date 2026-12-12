# LAB diagnostic toolkit (read-only PowerShell)

Five first-response diagnostic scripts for common service desk incident types, a runner, and a shared module. Each script gathers evidence from the **local** Windows workstation, classifies every check with a fixed status vocabulary, redacts identifying values, and writes a text report and a JSON report suitable for attaching to a ticket.

> Run by the project owner on the lab workstation. Evidence of the two runs and the defects fixed between them: [E83](../../documentation/evidence/milestone-2/E83_powershell_diagnostic_toolkit.md).

## Scripts
| Script | Incident type (lab incident) | Checks |
|---|---|---|
| `Invoke-LabIdentityDiagnostics.ps1` | Sign-in, password, lockout (INC0010009) | session identity and auth type; local Administrators membership; local account state; password and lockout policy (`net accounts`); device join state (`dsregcmd /status`); domain/workgroup; time sync (`w32tm`); W32Time service; stored-credential **count** only (`cmdkey /list`); Security events 4740/4625 |
| `Invoke-LabNetworkDiagnostics.ps1` | Name resolution, connectivity (INC0010003) | active adapters and APIPA; DNS servers; suffix search list; gateway ping; DNS resolution timing for `-DnsNames`; TCP connect for `-TcpTargets`; WinHTTP proxy; DNS cache size |
| `Invoke-LabEndpointDiagnostics.ps1` | Windows Update / endpoint health (INC0010012) | OS edition, build and UBR; uptime; system-drive free space (WARN below `-MinFreeGB` or 10 %); update-related services; pending-reboot markers; last five hotfixes; Windows Update client events (30 days); repair procedures listed, **not** run |
| `Invoke-LabApplicationDiagnostics.ps1` | Outlook / Microsoft 365 (INC0010016) | DNS, TCP 443 and HTTPS HEAD for each of `-Endpoints`; WinHTTP and user proxy; clock and time zone; Microsoft 365 Apps build and channel; Outlook process count |
| `Invoke-LabSecurityEventCollection.ps1` | Suspected phishing / compromise (INC0010032) | Defender status and signature age; Defender detections 1116/1117; firewall profiles; UAC; Security 4625 and 4648; PowerShell 4104 event **count** (content not collected); unexpected shutdowns 41/6008; containment actions listed, **not** performed |
| `Invoke-LabDiagnostics.ps1` | all | runs the five scripts in sequence, each tagged with its lab incident number |
| `LabDiagCommon.ps1` | - | context object, `Protect-LabText` redaction, `Add-LabResult` / `Invoke-LabCheck` result model, `Test-LabTcpPort`, `Test-LabLogReadable`, `Write-LabReport` |

## Requirements
- Windows 10/11; Windows PowerShell 5.1 or PowerShell 7 (both parse with 0 errors, verified 2026-12-10).
- A **standard, non-elevated** session is the intended mode. Checks that need more rights report `ACCESS_DENIED` instead of elevating.
- Outbound DNS and HTTPS for the network and application checks.

## Usage
From the repository root, in a non-elevated PowerShell window:

```powershell
# all five scripts
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\diagnostics\Invoke-LabDiagnostics.ps1 `
    -OutDir .\diagnostic-output -ExecutedBy "Your Name"

# one script, with its own parameters
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\diagnostics\Invoke-LabNetworkDiagnostics.ps1 `
    -OutDir .\diagnostic-output -IncidentNumber INC0010003 -DnsNames intranet.example.lab,www.example.com
```

`-ExecutionPolicy Bypass` applies to that single PowerShell process; it does not change the machine or user execution policy. To avoid it entirely, review the scripts and run `Unblock-File` on them, or sign them.

| Parameter | Scripts | Default | Meaning |
|---|---|---|---|
| `-OutDir` | all | `.\diagnostic-output` | report folder (created if missing). `diagnostic-output/` and `practice/` are git-ignored |
| `-ExecutedBy` | all | `unspecified` | name written in the report header |
| `-IncidentNumber` | single scripts | empty | ticket reference written in the report header |
| `-NoRedact` | all | off | **disables redaction - never use for anything you will share or commit** |
| `-DnsNames`, `-TcpTargets` | Network | lab intranet name, `www.example.com`, `learn.microsoft.com` | names and `host:port` pairs to test |
| `-Endpoints` | Application | Outlook, Entra sign-in, `www.example.com` | HTTPS endpoints to test |
| `-MinFreeGB` | Endpoint | 20 | free-space warning threshold |
| `-LookbackDays` | Security | 7 | event-log window |

## Output
Two files per script, `<Script>_<yyyyMMdd-HHmmss>.txt` and `.json`, with the same content: header (script, purpose, incident, operator, UTC start/finish, PowerShell version, elevation, redaction flag) and one entry per check.

| Status | Meaning |
|---|---|
| `OK` | check ran; nothing abnormal |
| `WARN` | check ran; worth attention |
| `FAIL` | check ran; failure observed |
| `INFO` | informational value |
| `ACCESS_DENIED` | needs rights this session lacks - escalate collection, do not elevate silently |
| `NOT_AVAILABLE` | feature or data not present on this system |
| `ERROR` | check could not run |

Sample genuine outputs (sanitised): [run 2](../../documentation/evidence/milestone-2/diagnostics/run2/).

## Safety design
- **Read-only.** The only files written are the report folder and the reports. No DISM, SFC, service restarts, cache flushes, registry or policy writes, or containment. A static search for state-changing cmdlets finds only `New-Item` (report folder) and `Set-Content` (reports).
- **No secrets collected.** Credential Manager is counted, never listed; PowerShell script-block events are counted, never read; passwords are never requested or displayed.
- **No false negatives from missing rights.** `Test-LabLogReadable` runs before every Security-log query, because a standard user's `Get-WinEvent -FilterHashtable` returns "No events were found" instead of access denied, which would read as "no lockouts" (run-1 defect, E83).
- **Redaction** (`Protect-LabText`, on by default) replaces: user-profile path, computer name, user name, non-local domain, MAC addresses, SIDs, GUIDs, email addresses, IPv6 (global and link-local) and public IPv4.

## Limitations (read before sharing output)
1. **Private IPv4 addresses are kept** by design, so the gateway/DNS relationship stays readable. Local password-policy values, password dates and the stored-credential count are also not redacted. Review and sanitise every report before committing or sharing it. This gap is how raw values reached a private commit in Milestone 2 (E88 finding A-01).
2. Four-part version strings whose parts are all 255 or less (for example `2.4.104.27`) are redacted as `<PUBLIC-IPv4>`. Cosmetic; parts above 255 are left alone (fixed in run 2).
3. A two-letter computer name is redacted as a whole word, so the same word elsewhere in a sentence can also be replaced (seen once in run 2; corrected by hand in the published output, E83).
4. Results describe the machine the script runs on. In this lab that is the owner's workgroup workstation, not the fictional callers' devices: outputs show the **method**, labelled ACTUAL; caller-side steps are labelled SIMULATED in the case studies (E76-E80).
5. Security-log checks need elevation or *Event Log Readers* membership; the toolkit reports that rather than working around it.
6. Not tested on domain-joined or Entra-joined devices, on PowerShell Core on non-Windows platforms, or under constrained language mode.
