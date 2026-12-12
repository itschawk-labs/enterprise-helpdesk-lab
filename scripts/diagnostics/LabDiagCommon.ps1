<#
.SYNOPSIS
    Shared helpers for the Enterprise IT Service Desk Laboratory diagnostic toolkit.
.DESCRIPTION
    Dot-sourced by the Invoke-Lab*.ps1 scripts. Provides result collection, redaction of
    identifying data and report output (text + JSON). All helpers are read-only.
    Compatible with Windows PowerShell 5.1 and PowerShell 7.
#>


function New-LabDiagContext {
    param(
        [Parameter(Mandatory)] [string] $ScriptName,
        [Parameter(Mandatory)] [string] $Purpose,
        [string] $OutDir,
        [string] $ExecutedBy = 'unspecified',
        [string] $IncidentNumber = '',
        [switch] $NoRedact
    )
    if (-not $OutDir) {
        $OutDir = Join-Path (Get-Location) 'diagnostic-output'
    }
    if (-not (Test-Path -LiteralPath $OutDir)) {
        New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
    }
    $identity  = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($identity)
    $isAdmin   = $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

    [pscustomobject]@{
        ScriptName     = $ScriptName
        Purpose        = $Purpose
        OutDir         = (Resolve-Path -LiteralPath $OutDir).Path
        ExecutedBy     = $ExecutedBy
        IncidentNumber = $IncidentNumber
        Redact         = (-not $NoRedact)
        IsAdmin        = $isAdmin
        StartedUtc     = (Get-Date).ToUniversalTime()
        PSVersion      = $PSVersionTable.PSVersion.ToString()
        Results        = New-Object System.Collections.Generic.List[object]
    }
}

function Protect-LabText {
    <# Replaces identifying values with placeholders. #>
    param([Parameter(ValueFromPipeline)] [AllowNull()] [object] $Text, [bool] $Enabled = $true)
    process {
        if ($null -eq $Text) { return '' }
        $s = [string]$Text
        if (-not $Enabled) { return $s }

        $pairs = @()
        if ($env:USERPROFILE)  { $pairs += ,@($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:COMPUTERNAME) { $pairs += ,@($env:COMPUTERNAME, '<HOST>') }
        if ($env:USERNAME)     { $pairs += ,@($env:USERNAME, '<USER>') }
        if ($env:USERDOMAIN -and $env:USERDOMAIN -ne $env:COMPUTERNAME -and $env:USERDOMAIN -ne 'WORKGROUP') {
            $pairs += ,@($env:USERDOMAIN, '<DOMAIN>')
        }
        foreach ($p in $pairs) {
            if ($p[0].Length -ge 3) { $s = $s -replace [regex]::Escape($p[0]), $p[1] }
            elseif ($p[0].Length -gt 0) { $s = $s -replace ('\b' + [regex]::Escape($p[0]) + '\b'), $p[1] }
        }
        $s = $s -replace '(?i)\b([0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b', '<MAC>'
        $s = $s -replace 'S-1-5-21-\d+-\d+-\d+(-\d+)?', '<SID>'
        $s = $s -replace '(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b', '<GUID>'
        $s = $s -replace '(?i)[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}', '<EMAIL>'
        $s = $s -replace '(?i)\bfe80:[0-9a-f:]+(%\d+)?', '<IPv6-LINKLOCAL>'
        $s = $s -replace '(?i)\b[23][0-9a-f]{3}:[0-9a-f:]{4,}\b', '<IPv6-GLOBAL>'
        $s = [regex]::Replace($s, '\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\b', {
            param($m)
            foreach ($g in 1..4) { if ([int]$m.Groups[$g].Value -gt 255) { return $m.Value } }
            $o = @([int]$m.Groups[1].Value, [int]$m.Groups[2].Value)
            $private = ($o[0] -eq 10) -or ($o[0] -eq 127) -or ($o[0] -eq 192 -and $o[1] -eq 168) -or
                       ($o[0] -eq 172 -and $o[1] -ge 16 -and $o[1] -le 31) -or ($o[0] -eq 169 -and $o[1] -eq 254) -or
                       ($o[0] -eq 0) -or ($o[0] -ge 224)
            if ($private) { $m.Value } else { '<PUBLIC-IPv4>' }
        })
        return $s
    }
}

function Add-LabResult {
    <#
      Status values:
        OK            check ran, nothing abnormal observed
        WARN          check ran, observation worth attention
        FAIL          check ran, failure observed
        INFO          informational value only
        ACCESS_DENIED check needs rights this session does not have
        NOT_AVAILABLE feature or data not present on this system
        ERROR         check could not run
    #>
    param(
        [Parameter(Mandatory)] $Context,
        [Parameter(Mandatory)] [string] $Check,
        [Parameter(Mandatory)] [ValidateSet('OK','WARN','FAIL','INFO','ACCESS_DENIED','NOT_AVAILABLE','ERROR')] [string] $Status,
        [string] $Observation = '',
        [object] $Detail = $null
    )
    $detailText = ''
    if ($null -ne $Detail) {
        if ($Detail -is [string]) { $detailText = $Detail }
        else { $detailText = ($Detail | Out-String -Width 160).Trim() }
    }
    $Context.Results.Add([pscustomobject]@{
        Check       = $Check
        Status      = $Status
        Observation = (Protect-LabText -Text $Observation -Enabled $Context.Redact)
        Detail      = (Protect-LabText -Text $detailText -Enabled $Context.Redact)
    })
}

function Get-LabErrorStatus {
    param([System.Management.Automation.ErrorRecord] $ErrorRecord)
    $msg = $ErrorRecord.Exception.Message
    if ($ErrorRecord.Exception -is [System.UnauthorizedAccessException] -or
        $msg -match '(?i)access is denied|unauthorized|requested registry access|privilege|not have permission') {
        return 'ACCESS_DENIED'
    }
    return 'ERROR'
}

function Invoke-LabCheck {
    <# Runs a scriptblock that returns @{Status=..;Observation=..;Detail=..}; records errors safely. #>
    param([Parameter(Mandatory)] $Context, [Parameter(Mandatory)] [string] $Check, [Parameter(Mandatory)] [scriptblock] $Body)
    try {
        $r = & $Body
        if ($null -eq $r) { $r = @{ Status = 'INFO'; Observation = 'No data returned' } }
        Add-LabResult -Context $Context -Check $Check -Status $r.Status -Observation $r.Observation -Detail $r.Detail
    } catch {
        Add-LabResult -Context $Context -Check $Check -Status (Get-LabErrorStatus $_) -Observation $_.Exception.Message
    }
}

function Test-LabTcpPort {
    <# TCP connect test with timeout; returns @{Success;Ms;Error} #>
    param([string] $HostName, [int] $Port, [int] $TimeoutMs = 4000)
    $client = New-Object System.Net.Sockets.TcpClient
    $sw = [Diagnostics.Stopwatch]::StartNew()
    try {
        $iar = $client.BeginConnect($HostName, $Port, $null, $null)
        if (-not $iar.AsyncWaitHandle.WaitOne($TimeoutMs, $false)) {
            return @{ Success = $false; Ms = $sw.ElapsedMilliseconds; Error = "Timed out after $TimeoutMs ms" }
        }
        $client.EndConnect($iar)
        return @{ Success = $true; Ms = $sw.ElapsedMilliseconds; Error = '' }
    } catch {
        return @{ Success = $false; Ms = $sw.ElapsedMilliseconds; Error = $_.Exception.GetBaseException().Message }
    } finally {
        $client.Close()
    }
}

function Test-LabLogReadable {
    <#
      Returns $true when the event log can actually be read by this session.
      Needed because Get-WinEvent -FilterHashtable reports 'No events were found' instead of
      access denied when a standard user queries the Security log, which would otherwise
      produce a false 'OK'.
    #>
    param([Parameter(Mandatory)] [string] $LogName)
    try {
        $null = Get-WinEvent -LogName $LogName -MaxEvents 1 -ErrorAction Stop
        return $true
    } catch {
        if ($_.Exception.Message -match '(?i)No events were found') { return $true }
        return $false
    }
}

function Write-LabReport {
    param([Parameter(Mandatory)] $Context)
    $stamp = (Get-Date).ToString('yyyyMMdd-HHmmss')
    $base  = Join-Path $Context.OutDir ("{0}_{1}" -f $Context.ScriptName, $stamp)
    $finished = (Get-Date).ToUniversalTime()

    $counts = $Context.Results | Group-Object Status | ForEach-Object { "{0}={1}" -f $_.Name, $_.Count }
    $lines = New-Object System.Collections.Generic.List[string]
    $lines.Add("Enterprise IT Service Desk Laboratory - diagnostic report")
    $lines.Add("Script        : $($Context.ScriptName)")
    $lines.Add("Purpose       : $($Context.Purpose)")
    if ($Context.IncidentNumber) { $lines.Add("Incident      : $($Context.IncidentNumber)") }
    $lines.Add("Executed by   : $($Context.ExecutedBy)")
    $lines.Add("Started (UTC) : $($Context.StartedUtc.ToString('yyyy-MM-dd HH:mm:ss'))")
    $lines.Add("Finished (UTC): $($finished.ToString('yyyy-MM-dd HH:mm:ss'))")
    $lines.Add("PowerShell    : $($Context.PSVersion)   Elevated: $($Context.IsAdmin)   Redaction: $($Context.Redact)")
    $lines.Add("Mode          : read-only diagnostics; no settings changed")
    $lines.Add("Summary       : " + ($counts -join ', '))
    $lines.Add(('-' * 100))
    foreach ($r in $Context.Results) {
        $lines.Add(("[{0}] {1}" -f $r.Status, $r.Check))
        if ($r.Observation) { $lines.Add("    " + $r.Observation) }
        if ($r.Detail) { foreach ($d in ($r.Detail -split "`r?`n")) { $lines.Add("      " + $d) } }
    }
    $lines | Set-Content -LiteralPath "$base.txt" -Encoding UTF8

    [pscustomobject]@{
        script = $Context.ScriptName; purpose = $Context.Purpose; incident = $Context.IncidentNumber
        executedBy = $Context.ExecutedBy; startedUtc = $Context.StartedUtc.ToString('o'); finishedUtc = $finished.ToString('o')
        psVersion = $Context.PSVersion; elevated = $Context.IsAdmin; redacted = $Context.Redact
        results = $Context.Results
    } | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath "$base.json" -Encoding UTF8

    Write-Host ("{0}: {1}" -f $Context.ScriptName, ($counts -join ', '))
    Write-Host "Report: $base.txt"
    return "$base.txt"
}
