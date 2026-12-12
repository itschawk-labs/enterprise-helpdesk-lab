# E83 - Read-only PowerShell diagnostic toolkit (Milestone 2 Phase 1)

**Authorship:** the toolkit was written by Claude (AI assistant). Charles Hawkins ran it on the lab workstation, because the assistant cannot type into a Windows terminal. All outputs are genuine console output from that workstation, not from the fictional callers' devices.

## Files
| Script | Incident | Read-only checks |
|---|---|---|
| scripts/diagnostics/LabDiagCommon.ps1 | - | shared helpers: context, redaction, result recording, TCP test, log-readability test, TXT + JSON report writer |
| Invoke-LabIdentityDiagnostics.ps1 | INC0010009 | session context, admin membership, local account state, lockout policy, dsregcmd join state, time sync, stored-credential count (count only), Security events 4740/4625 |
| Invoke-LabNetworkDiagnostics.ps1 | INC0010003 | adapters/APIPA, DNS servers, suffix list, gateway ping, name-resolution timing, TCP 443 tests, WinHTTP proxy, DNS cache size |
| Invoke-LabEndpointDiagnostics.ps1 | INC0010012 | OS build/UBR, uptime, free space, update services, pending-reboot markers, last hotfixes, Windows Update client events |
| Invoke-LabApplicationDiagnostics.ps1 | INC0010016 | Microsoft 365 endpoint DNS / TCP / HTTPS, proxy, clock and time zone, Office Click-to-Run version |
| Invoke-LabSecurityEventCollection.ps1 | INC0010032 | Defender status and detections, firewall profiles, UAC, Security 4625/4648, PowerShell 4104 count, unexpected-shutdown events |
| Invoke-LabDiagnostics.ps1 | all | runner; maps each script to its incident |

Design rules: Windows PowerShell 5.1 compatible; no changes to the system (no DISM, SFC, service restarts, cache flushes or containment); process-scoped `-ExecutionPolicy Bypass` only; every check returns OK / WARN / FAIL / INFO / ACCESS_DENIED / NOT_AVAILABLE / ERROR; output redacts profile path, computer name, user name, domain, MAC addresses, SIDs, GUIDs, email addresses, IPv6 and public IPv4 (private IPv4 kept).

## Run history
| Run | When (ET) | Result |
|---|---|---|
| Parser check | 2026-12-09 ~20:00 | 0 parse errors in all 7 files (screenshot supplied by Charles Hawkins; not included in the repository) |
| Run 1 | 2026-12-09 20:04-20:05 | completed; **superseded** because of the defects below (kept in diagnostics/ for transparency) |
| Run 2 | 2026-12-09 20:09-20:10 | completed after fixes; used for all case studies (diagnostics/run2/) |

### Run 1 defects found by reviewing genuine output, and fixes
| Defect | Fix |
|---|---|
| Get-WinEvent returned "No events were found" for the Security log in a non-elevated session, which reads as "no lockouts" (false negative) | Test-LabLogReadable pre-check; result now ACCESS_DENIED |
| Version numbers (for example 16.0.x.x) were redacted as IP addresses | IPv4 redaction skips any value with an octet above 255 |
| A two-letter computer name was not redacted | short names redacted as whole words |
| HTTPS HEAD failed on redirects (MaximumRedirection 0) | follow up to 5 redirects; any HTTP status proves reachability |
| 4.4 % free disk was reported OK | WARN below 20 GB or 10 % |
| W32Time "service not started" flagged as a warning | INFO (trigger-start service) unless Disabled |

### Run 2 summary
| Script | Summary |
|---|---|
| Identity | INFO 8, OK 1, ACCESS_DENIED 1 (identity script ran twice; both kept) |
| Network | OK 6, INFO 4, FAIL 1 (intranet.northstar.lab NXDOMAIN - expected, no internal zone) |
| Endpoint | OK 8, INFO 2, WARN 2 (low free space; reboot pending) |
| Application | OK 9, INFO 3 |
| Security | OK 5, ACCESS_DENIED 2, INFO 2 |

Screenshot: screenshots/milestone-2/E83a_toolkit_run2_console.png (Windows profile folder name redacted 2026-12-11, E88 A-06)

## Known limitations
- Results describe the lab workstation, which is not joined to any domain; they demonstrate the method only.
- Security-log checks need elevation; the toolkit reports that rather than elevating.
- One cosmetic redaction artefact: the word "PC" in a sentence was replaced by `<HOST>`.
- **Publication sanitisation (2026-12-09 21:20 ET, applied to run 1 and run 2, TXT and JSON):** private IPv4 addresses replaced with role labels (`<PRIVATE-IPv4-GATEWAY>`, `<PRIVATE-IPv4-WIFI>`, `<PRIVATE-IPv4-HOSTONLY>`), so the gateway/DNS relationship stays readable; password age, password expiry and last-logon dates, the PasswordRequired flag, local password-length/age/history policy values and the stored-credential count replaced with `<REDACTED...>` tokens. Lockout threshold and duration (10 / 10 min) were kept because E76 relies on them. The `<HOST>` artefact was corrected to "PC". All JSON files still parse.

## History
The raw outputs were committed in local commit 2c7e0a3 of the private working repository (never pushed; no remote configured).

**Correction (2026-12-10, Milestone 3, E88 finding A-02):** an earlier version of this section said that commit 2c7e0a3 had been amended with the sanitised files so that no reachable commit held the raw values. That was wrong: the amend was never performed. The sanitised files existed only as uncommitted working-tree changes, and commit 2c7e0a3 still contains the raw values (10 diagnostic report files, plus the committed revision of this file, which quoted one adapter address). Milestone 3 did not rewrite the private history (constraint). Instead, the public repository candidate was built with a new, unrelated history from the sanitised working tree (D26, E89), so the raw values cannot be published through it. The private repository must not be pushed to a public remote unless its history is purged first.
