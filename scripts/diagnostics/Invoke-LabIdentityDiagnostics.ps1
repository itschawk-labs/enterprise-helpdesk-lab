<#
.SYNOPSIS
    Identity and account diagnostics (read-only).
.DESCRIPTION
    Collects account-status evidence relevant to sign-in, password and lockout incidents on the
    local Windows workstation: user context, local account state, password and lockout policy,
    device join state, time synchronisation and stored-credential count.
    Changes nothing. Does not read or display passwords or credential contents.
.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File .\Invoke-LabIdentityDiagnostics.ps1 -OutDir ..\..\evidence -ExecutedBy "Charles Hawkins" -IncidentNumber INC0010009
#>
[CmdletBinding()]
param(
    [string] $OutDir,
    [string] $ExecutedBy = 'unspecified',
    [string] $IncidentNumber = '',
    [switch] $NoRedact
)
. (Join-Path $PSScriptRoot 'LabDiagCommon.ps1')
$ctx = New-LabDiagContext -ScriptName 'Invoke-LabIdentityDiagnostics' -Purpose 'Identity and account status (sign-in, password, lockout)' `
       -OutDir $OutDir -ExecutedBy $ExecutedBy -IncidentNumber $IncidentNumber -NoRedact:$NoRedact

Invoke-LabCheck $ctx 'Session user context' {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    @{ Status = 'INFO'
       Observation = "User $($id.Name); authentication $($id.AuthenticationType); elevated session: $($ctx.IsAdmin)"
       Detail = "User SID: $($id.User.Value)" }
}

Invoke-LabCheck $ctx 'Local administrators membership of current user' {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $inAdmins = $false
    foreach ($g in $id.Groups) { if ($g.Value -eq 'S-1-5-32-544') { $inAdmins = $true } }
    $status = 'INFO'; if ($inAdmins) { $status = 'WARN' }
    @{ Status = $status; Observation = "Member of BUILTIN\Administrators (token): $inAdmins. Daily-use accounts should normally be standard users." }
}

Invoke-LabCheck $ctx 'Current local account state' {
    if (-not (Get-Command Get-LocalUser -ErrorAction SilentlyContinue)) {
        return @{ Status = 'NOT_AVAILABLE'; Observation = 'Get-LocalUser not available in this PowerShell edition' }
    }
    $u = Get-LocalUser -Name $env:USERNAME -ErrorAction SilentlyContinue
    if (-not $u) { return @{ Status = 'NOT_AVAILABLE'; Observation = 'Current user is not a local SAM account (domain, Entra ID or Microsoft account sign-in)' } }
    $age = ''
    if ($u.PasswordLastSet) { $age = [int]((Get-Date) - $u.PasswordLastSet).TotalDays }
    $status = 'OK'
    if (-not $u.Enabled) { $status = 'FAIL' }
    @{ Status = $status
       Observation = "Enabled: $($u.Enabled); password last set $age days ago; password expires: $($u.PasswordExpires); principal source: $($u.PrincipalSource)"
       Detail = "LastLogon: $($u.LastLogon); PasswordRequired: $($u.PasswordRequired); UserMayChangePassword: $($u.UserMayChangePassword)" }
}

Invoke-LabCheck $ctx 'Local password and lockout policy (net accounts)' {
    $raw = & net.exe accounts 2>&1
    if ($LASTEXITCODE -ne 0) { return @{ Status = 'ERROR'; Observation = ($raw -join ' ') } }
    $map = @{}
    foreach ($line in $raw) { if ($line -match '^(.+?):\s+(.+)$') { $map[$Matches[1].Trim()] = $Matches[2].Trim() } }
    $th = $map['Lockout threshold']
    $status = 'INFO'
    if ($th -eq 'Never' -or $th -eq '0') { $status = 'WARN' }
    @{ Status = $status
       Observation = "Lockout threshold: $th; lockout duration (min): $($map['Lockout duration (minutes)']); max password age (days): $($map['Maximum password age (days)']); min length: $($map['Minimum password length'])"
       Detail = ($raw -join "`n") }
}

Invoke-LabCheck $ctx 'Device join state (dsregcmd /status)' {
    $exe = Join-Path $env:SystemRoot 'System32\dsregcmd.exe'
    if (-not (Test-Path $exe)) { return @{ Status = 'NOT_AVAILABLE'; Observation = 'dsregcmd not present' } }
    $raw = & $exe /status 2>&1
    $want = 'AzureAdJoined','EnterpriseJoined','DomainJoined','WorkplaceJoined','AzureAdPrt','DeviceAuthStatus'
    $found = foreach ($line in $raw) { foreach ($w in $want) { if ($line -match "^\s*$w\s*:\s*(.+)$") { "$w : $($Matches[1].Trim())" } } }
    @{ Status = 'INFO'; Observation = ($found -join '; ') }
}

Invoke-LabCheck $ctx 'Computer domain / workgroup' {
    $cs = Get-CimInstance Win32_ComputerSystem
    @{ Status = 'INFO'; Observation = "PartOfDomain: $($cs.PartOfDomain); Domain/Workgroup: $($cs.Domain)" }
}

Invoke-LabCheck $ctx 'Time synchronisation (Kerberos needs < 5 min skew)' {
    $raw = & w32tm.exe /query /status 2>&1
    if ($LASTEXITCODE -ne 0) {
        $txt = ($raw -join ' ')
        if ($txt -match '0x80070426') { return @{ Status = 'INFO'; Observation = 'Windows Time service not running, so w32tm cannot report sync status. W32Time is trigger-start on workgroup PCs; this is normal unless time-sync problems are suspected.' } }
        $st = 'ERROR'; if ($txt -match '(?i)access is denied') { $st = 'ACCESS_DENIED' }
        return @{ Status = $st; Observation = $txt }
    }
    $src = ($raw | Where-Object { $_ -match '^Source:' }) -join ''
    $last = ($raw | Where-Object { $_ -match '^Last Successful Sync Time:' }) -join ''
    @{ Status = 'INFO'; Observation = "$src; $last"; Detail = ($raw -join "`n") }
}

Invoke-LabCheck $ctx 'Windows Time service' {
    $s = Get-Service -Name W32Time -ErrorAction Stop
    $status = 'INFO'; if ($s.StartType -eq 'Disabled') { $status = 'WARN' }
    @{ Status = $status; Observation = "W32Time status: $($s.Status); start type: $($s.StartType) (stopped + Manual is normal for a trigger-start service on a workgroup PC)" }
}

Invoke-LabCheck $ctx 'Stored credentials (count only, no contents)' {
    $raw = & cmdkey.exe /list 2>&1
    $n = @($raw | Where-Object { $_ -match '^\s*Target:' }).Count
    @{ Status = 'INFO'; Observation = "Windows Credential Manager entries for this user: $n (targets not recorded). Stale saved credentials are a common cause of repeated lockouts after a password change." }
}

Invoke-LabCheck $ctx 'Recent lockout events (Security log 4740/4625)' {
    if (-not (Test-LabLogReadable 'Security')) { return @{ Status = 'ACCESS_DENIED'; Observation = 'Security log not readable in this session (requires elevation or Event Log Readers membership). Lockout evidence must come from an administrator or the domain controller.' } }
    try {
        $ev = Get-WinEvent -FilterHashtable @{ LogName = 'Security'; Id = 4740, 4625; StartTime = (Get-Date).AddDays(-1) } -MaxEvents 20 -ErrorAction Stop
        @{ Status = 'INFO'; Observation = "$(@($ev).Count) lockout/failed-logon events in the last 24 h (local log)" }
    } catch {
        if ($_.Exception.Message -match '(?i)No events were found') { return @{ Status = 'OK'; Observation = 'No lockout or failed-logon events in the last 24 h (local log)' } }
        throw
    }
}

Write-LabReport $ctx | Out-Null
