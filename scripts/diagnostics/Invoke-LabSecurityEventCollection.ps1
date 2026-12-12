<#
.SYNOPSIS
    Security event and posture collection (read-only).
.DESCRIPTION
    First-response evidence for a suspected endpoint compromise (for example a user who clicked a
    phishing link): Microsoft Defender status and signature age, recent Defender detections,
    firewall profiles, UAC setting, failed / explicit-credential logons, PowerShell script-block
    events and unexpected shutdowns. Collects and summarises only; quarantines, blocks, resets
    and isolates nothing. Security-log checks need elevation and are reported as ACCESS_DENIED
    in a standard session, which is itself an escalation-relevant observation.
.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File .\Invoke-LabSecurityEventCollection.ps1 -IncidentNumber INC0010032 -ExecutedBy "Charles Hawkins"
#>
[CmdletBinding()]
param(
    [string] $OutDir,
    [string] $ExecutedBy = 'unspecified',
    [string] $IncidentNumber = '',
    [int] $LookbackDays = 7,
    [switch] $NoRedact
)
. (Join-Path $PSScriptRoot 'LabDiagCommon.ps1')
$ctx = New-LabDiagContext -ScriptName 'Invoke-LabSecurityEventCollection' -Purpose 'Security posture and event collection (first response)' `
       -OutDir $OutDir -ExecutedBy $ExecutedBy -IncidentNumber $IncidentNumber -NoRedact:$NoRedact
$since = (Get-Date).AddDays(-$LookbackDays)

function Get-LabEvents {
    param([hashtable] $Filter, [int] $Max = 50)
    try { return @(Get-WinEvent -FilterHashtable $Filter -MaxEvents $Max -ErrorAction Stop) }
    catch {
        if ($_.Exception.Message -match '(?i)No events were found') { return @() }
        throw
    }
}

Invoke-LabCheck $ctx 'Microsoft Defender Antivirus status' {
    if (-not (Get-Command Get-MpComputerStatus -ErrorAction SilentlyContinue)) { return @{ Status = 'NOT_AVAILABLE'; Observation = 'Defender module not available' } }
    $s = Get-MpComputerStatus -ErrorAction Stop
    $status = 'OK'
    if (-not $s.AntivirusEnabled -or -not $s.RealTimeProtectionEnabled) { $status = 'FAIL' }
    elseif ($s.AntivirusSignatureAge -gt 3) { $status = 'WARN' }
    @{ Status = $status
       Observation = "AV enabled: $($s.AntivirusEnabled); real-time: $($s.RealTimeProtectionEnabled); signature age: $($s.AntivirusSignatureAge) day(s); tamper protection: $($s.IsTamperProtected)"
       Detail = "Signature version $($s.AntivirusSignatureVersion), last updated $($s.AntivirusSignatureLastUpdated); last quick scan age $($s.QuickScanAge) day(s)" }
}

Invoke-LabCheck $ctx "Defender detections (Operational log 1116/1117, last $LookbackDays days)" {
    $ev = Get-LabEvents @{ LogName = 'Microsoft-Windows-Windows Defender/Operational'; Id = 1116, 1117; StartTime = $since }
    if ($ev.Count -eq 0) { return @{ Status = 'OK'; Observation = 'No detections or remediation events recorded' } }
    $rows = $ev | Select-Object -First 10 | ForEach-Object {
        $name = ''; if ($_.Message -match 'Name:\s*(.+)') { $name = $Matches[1].Trim() }
        "{0:yyyy-MM-dd HH:mm}  id {1}  {2}" -f $_.TimeCreated, $_.Id, $name }
    @{ Status = 'WARN'; Observation = "$($ev.Count) detection/remediation event(s)"; Detail = ($rows -join "`n") }
}

Invoke-LabCheck $ctx 'Windows Firewall profiles' {
    $p = Get-NetFirewallProfile -ErrorAction Stop
    $off = @($p | Where-Object { -not $_.Enabled }).Count
    $status = 'OK'; if ($off -gt 0) { $status = 'FAIL' }
    @{ Status = $status; Observation = (($p | ForEach-Object { "$($_.Name): $($_.Enabled)" }) -join '; ') }
}

Invoke-LabCheck $ctx 'User Account Control' {
    $k = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' -ErrorAction Stop
    $status = 'OK'; if ($k.EnableLUA -ne 1) { $status = 'FAIL' }
    @{ Status = $status; Observation = "EnableLUA: $($k.EnableLUA); admin consent prompt behaviour: $($k.ConsentPromptBehaviorAdmin)" }
}

Invoke-LabCheck $ctx "Failed logons (Security 4625, last $LookbackDays days)" {
    if (-not (Test-LabLogReadable 'Security')) { return @{ Status = 'ACCESS_DENIED'; Observation = 'Security log not readable in this session (requires elevation). Escalate log collection to the security team.' } }
    $ev = Get-LabEvents @{ LogName = 'Security'; Id = 4625; StartTime = $since } 200
    $status = 'OK'; if ($ev.Count -ge 10) { $status = 'WARN' }
    @{ Status = $status; Observation = "$($ev.Count) failed logon event(s)" }
}

Invoke-LabCheck $ctx "Explicit-credential logons (Security 4648, last $LookbackDays days)" {
    if (-not (Test-LabLogReadable 'Security')) { return @{ Status = 'ACCESS_DENIED'; Observation = 'Security log not readable in this session (requires elevation). Escalate log collection to the security team.' } }
    $ev = Get-LabEvents @{ LogName = 'Security'; Id = 4648; StartTime = $since } 200
    @{ Status = 'INFO'; Observation = "$($ev.Count) explicit-credential logon event(s)" }
}

Invoke-LabCheck $ctx "PowerShell script-block events (4104, last $LookbackDays days)" {
    $ev = Get-LabEvents @{ LogName = 'Microsoft-Windows-PowerShell/Operational'; Id = 4104; StartTime = $since } 200
    $n = "$($ev.Count)"; if ($ev.Count -ge 200) { $n = '200 or more (query capped at 200)' }
    @{ Status = 'INFO'; Observation = "$n script-block logging event(s) (content not collected)" }
}

Invoke-LabCheck $ctx "Unexpected shutdowns (System 41/6008, last $LookbackDays days)" {
    $ev = Get-LabEvents @{ LogName = 'System'; Id = 41, 6008; StartTime = $since }
    $status = 'OK'; if ($ev.Count -gt 0) { $status = 'WARN' }
    @{ Status = $status; Observation = "$($ev.Count) unexpected shutdown event(s)" }
}

Invoke-LabCheck $ctx 'Containment actions not executed (documentation)' {
    @{ Status = 'INFO'; Observation = 'Not performed by this script: network isolation, credential reset, session revocation, quarantine or log export. These are containment decisions for the security team and require authorisation.' }
}

Write-LabReport $ctx | Out-Null
