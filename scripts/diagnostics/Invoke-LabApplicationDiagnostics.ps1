<#
.SYNOPSIS
    Application connectivity diagnostics (read-only).
.DESCRIPTION
    Isolates client, network and service causes for SaaS / email application complaints:
    DNS + TCP + HTTPS reachability of service endpoints, TLS handshake, proxy configuration,
    local clock (TLS and token validity) and Office / Outlook client presence.
    Sends only HEAD requests; signs in to nothing; changes nothing.
.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File .\Invoke-LabApplicationDiagnostics.ps1 -IncidentNumber INC0010016 -ExecutedBy "Charles Hawkins"
#>
[CmdletBinding()]
param(
    [string] $OutDir,
    [string] $ExecutedBy = 'unspecified',
    [string] $IncidentNumber = '',
    [string[]] $Endpoints = @('outlook.office365.com', 'login.microsoftonline.com', 'www.example.com'),
    [switch] $NoRedact
)
. (Join-Path $PSScriptRoot 'LabDiagCommon.ps1')
$ctx = New-LabDiagContext -ScriptName 'Invoke-LabApplicationDiagnostics' -Purpose 'Application and email service connectivity' `
       -OutDir $OutDir -ExecutedBy $ExecutedBy -IncidentNumber $IncidentNumber -NoRedact:$NoRedact

# Session-only TLS setting for Windows PowerShell 5.1 (not persisted)
try { [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12 } catch { }

foreach ($ep in $Endpoints) {
    Invoke-LabCheck $ctx "Endpoint $ep - DNS" {
        $sw = [Diagnostics.Stopwatch]::StartNew()
        $r = Resolve-DnsName -Name $ep -ErrorAction Stop -QuickTimeout
        $sw.Stop()
        $cname = ($r | Where-Object { $_.Type -eq 'CNAME' } | Select-Object -First 1).NameHost
        @{ Status = 'OK'; Observation = "Resolved in $($sw.ElapsedMilliseconds) ms$(if ($cname) { " (CNAME $cname)" })" }
    }
    Invoke-LabCheck $ctx "Endpoint $ep - TCP 443" {
        $r = Test-LabTcpPort -HostName $ep -Port 443
        if ($r.Success) { @{ Status = 'OK'; Observation = "Connected in $($r.Ms) ms" } } else { @{ Status = 'FAIL'; Observation = $r.Error } }
    }
    Invoke-LabCheck $ctx "Endpoint $ep - HTTPS HEAD" {
        $sw = [Diagnostics.Stopwatch]::StartNew()
        try {
            $resp = Invoke-WebRequest -Uri "https://$ep/" -Method Head -UseBasicParsing -TimeoutSec 15 -MaximumRedirection 5 -ErrorAction Stop
            $code = [int]$resp.StatusCode
        } catch {
            $code = $null
            if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
            if (-not $code) { throw }
        }
        $sw.Stop()
        # Any HTTP status proves DNS, TCP, TLS and an HTTP response from the service front end
        @{ Status = 'OK'; Observation = "HTTP $code in $($sw.ElapsedMilliseconds) ms (TLS handshake completed)" }
    }
}

Invoke-LabCheck $ctx 'Proxy configuration (WinHTTP and user)' {
    $w = ((& netsh.exe winhttp show proxy 2>&1) | Where-Object { $_ -match '\S' }) -join ' '
    $ie = Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -ErrorAction SilentlyContinue
    $u = 'user proxy: disabled'
    if ($ie -and $ie.ProxyEnable -eq 1) { $u = "user proxy: enabled ($($ie.ProxyServer))" }
    if ($ie -and $ie.AutoConfigURL) { $u += '; PAC script configured' }
    @{ Status = 'INFO'; Observation = "$($w.Trim()); $u" }
}

Invoke-LabCheck $ctx 'Local clock and time zone' {
    $tz = [TimeZoneInfo]::Local.Id
    @{ Status = 'INFO'; Observation = ("Local time {0:yyyy-MM-dd HH:mm:ss} ({1}); UTC {2:HH:mm:ss}. Large clock skew breaks TLS and sign-in tokens." -f (Get-Date), $tz, (Get-Date).ToUniversalTime()) }
}

Invoke-LabCheck $ctx 'Microsoft 365 Apps / Outlook client' {
    $c2r = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Office\ClickToRun\Configuration' -ErrorAction SilentlyContinue
    $proc = @(Get-Process -Name OUTLOOK -ErrorAction SilentlyContinue).Count
    if (-not $c2r) {
        $newOutlook = @(Get-AppxPackage -Name 'Microsoft.OutlookForWindows' -ErrorAction SilentlyContinue).Count
        return @{ Status = 'NOT_AVAILABLE'; Observation = "Microsoft 365 Apps (Click-to-Run) not installed; new Outlook app packages: $newOutlook; classic Outlook processes: $proc" }
    }
    @{ Status = 'INFO'; Observation = "Microsoft 365 Apps $($c2r.VersionToReport) ($($c2r.Platform)), channel $($c2r.CDNBaseUrl -replace '.*/',''); Outlook processes running: $proc" }
}

Write-LabReport $ctx | Out-Null
