<#
.SYNOPSIS
    Network connectivity and DNS diagnostics (read-only).
.DESCRIPTION
    Separates name-resolution faults from connectivity faults: adapter and IP configuration,
    configured DNS servers, gateway reachability, DNS resolution timing for internal and public
    names, TCP reachability and proxy settings. Does not flush caches or change settings.
.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File .\Invoke-LabNetworkDiagnostics.ps1 -IncidentNumber INC0010003 -ExecutedBy "Charles Hawkins"
#>
[CmdletBinding()]
param(
    [string] $OutDir,
    [string] $ExecutedBy = 'unspecified',
    [string] $IncidentNumber = '',
    [string[]] $DnsNames = @('intranet.northstar.lab', 'www.example.com', 'learn.microsoft.com'),
    [string[]] $TcpTargets = @('www.example.com:443', 'learn.microsoft.com:443'),
    [switch] $NoRedact
)
. (Join-Path $PSScriptRoot 'LabDiagCommon.ps1')
$ctx = New-LabDiagContext -ScriptName 'Invoke-LabNetworkDiagnostics' -Purpose 'Network connectivity and DNS resolution' `
       -OutDir $OutDir -ExecutedBy $ExecutedBy -IncidentNumber $IncidentNumber -NoRedact:$NoRedact

$gateway = $null
Invoke-LabCheck $ctx 'Active adapters and IP configuration' {
    $cfg = Get-NetIPConfiguration -ErrorAction Stop | Where-Object { $_.NetAdapter.Status -eq 'Up' }
    if (-not $cfg) { return @{ Status = 'FAIL'; Observation = 'No adapter is Up' } }
    $rows = foreach ($c in $cfg) {
        $v4 = ($c.IPv4Address | ForEach-Object { "$($_.IPAddress)/$($_.PrefixLength)" }) -join ','
        $gw = ($c.IPv4DefaultGateway | ForEach-Object { $_.NextHop }) -join ','
        if ($gw -and -not $script:gateway) { $script:gateway = ($c.IPv4DefaultGateway | Select-Object -First 1).NextHop }
        $apipa = ''; if ($v4 -match '169\.254\.') { $apipa = ' APIPA!' }
        "$($c.InterfaceAlias): IPv4 $v4; gateway $gw$apipa"
    }
    $status = 'OK'; if (($rows -join ' ') -match 'APIPA') { $status = 'FAIL' }
    @{ Status = $status; Observation = "$(@($cfg).Count) active adapter(s)"; Detail = ($rows -join "`n") }
}

Invoke-LabCheck $ctx 'Configured DNS servers' {
    $d = Get-DnsClientServerAddress -AddressFamily IPv4 -ErrorAction Stop | Where-Object { $_.ServerAddresses.Count -gt 0 }
    $rows = $d | ForEach-Object { "$($_.InterfaceAlias): $($_.ServerAddresses -join ', ')" }
    @{ Status = 'INFO'; Observation = "$(@($d).Count) interface(s) with DNS servers"; Detail = ($rows -join "`n") }
}

Invoke-LabCheck $ctx 'DNS suffix search list' {
    $g = Get-DnsClientGlobalSetting -ErrorAction Stop
    $list = ($g.SuffixSearchList -join ', ')
    if (-not $list) { $list = '(none)' }
    @{ Status = 'INFO'; Observation = "Suffix search list: $list. Short internal names only resolve if a matching suffix or DNS zone exists." }
}

Invoke-LabCheck $ctx 'Default gateway reachability (ICMP)' {
    if (-not $script:gateway) { return @{ Status = 'WARN'; Observation = 'No IPv4 default gateway found' } }
    $ok = Test-Connection -ComputerName $script:gateway -Count 2 -Quiet -ErrorAction SilentlyContinue
    $status = 'OK'; if (-not $ok) { $status = 'WARN' }
    @{ Status = $status; Observation = "Gateway $($script:gateway) replies to ping: $ok (some gateways block ICMP)" }
}

foreach ($name in $DnsNames) {
    Invoke-LabCheck $ctx "DNS resolution: $name" {
        $sw = [Diagnostics.Stopwatch]::StartNew()
        try {
            $r = Resolve-DnsName -Name $name -ErrorAction Stop -QuickTimeout
            $sw.Stop()
            $a = ($r | Where-Object { $_.Type -in 'A','AAAA' } | Select-Object -ExpandProperty IPAddress) -join ', '
            $status = 'OK'; if ($sw.ElapsedMilliseconds -gt 1000) { $status = 'WARN' }
            @{ Status = $status; Observation = "Resolved in $($sw.ElapsedMilliseconds) ms -> $a" }
        } catch {
            $sw.Stop()
            @{ Status = 'FAIL'; Observation = "Did not resolve after $($sw.ElapsedMilliseconds) ms: $($_.Exception.Message)" }
        }
    }
}

foreach ($t in $TcpTargets) {
    Invoke-LabCheck $ctx "TCP reachability: $t" {
        $h, $p = $t -split ':'
        $r = Test-LabTcpPort -HostName $h -Port ([int]$p)
        if ($r.Success) { @{ Status = 'OK'; Observation = "Connected in $($r.Ms) ms" } }
        else { @{ Status = 'FAIL'; Observation = "No connection: $($r.Error)" } }
    }
}

Invoke-LabCheck $ctx 'WinHTTP proxy' {
    $raw = & netsh.exe winhttp show proxy 2>&1
    @{ Status = 'INFO'; Observation = (($raw | Where-Object { $_ -match '\S' }) -join ' ').Trim() }
}

Invoke-LabCheck $ctx 'DNS client cache size' {
    $n = @(Get-DnsClientCache -ErrorAction Stop).Count
    @{ Status = 'INFO'; Observation = "$n cached entries (cache not flushed by this read-only script)" }
}

Write-LabReport $ctx | Out-Null
