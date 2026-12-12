<#
.SYNOPSIS
    Windows endpoint and Windows Update diagnostics (read-only).
.DESCRIPTION
    Collects the evidence a Tier 1 technician needs before touching a stuck or failing update:
    OS build, uptime, system-drive free space, update-related services, pending-reboot markers,
    recent hotfixes and recent Windows Update client events. Runs no repair commands
    (DISM / SFC are documented as procedures because they require elevation and change state).
.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File .\Invoke-LabEndpointDiagnostics.ps1 -IncidentNumber INC0010012 -ExecutedBy "Charles Hawkins"
#>
[CmdletBinding()]
param(
    [string] $OutDir,
    [string] $ExecutedBy = 'unspecified',
    [string] $IncidentNumber = '',
    [int] $MinFreeGB = 20,
    [switch] $NoRedact
)
. (Join-Path $PSScriptRoot 'LabDiagCommon.ps1')
$ctx = New-LabDiagContext -ScriptName 'Invoke-LabEndpointDiagnostics' -Purpose 'Windows endpoint health and Windows Update state' `
       -OutDir $OutDir -ExecutedBy $ExecutedBy -IncidentNumber $IncidentNumber -NoRedact:$NoRedact

Invoke-LabCheck $ctx 'Operating system and build' {
    $os = Get-CimInstance Win32_OperatingSystem -ErrorAction Stop
    $cv = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' -ErrorAction SilentlyContinue
    $disp = ''; $ubr = ''
    if ($cv) { $disp = $cv.DisplayVersion; $ubr = $cv.UBR }
    @{ Status = 'INFO'; Observation = "$($os.Caption) $disp, build $($os.BuildNumber).$ubr, $($os.OSArchitecture)" }
}

Invoke-LabCheck $ctx 'Uptime since last boot' {
    $os = Get-CimInstance Win32_OperatingSystem -ErrorAction Stop
    $up = (Get-Date) - $os.LastBootUpTime
    $status = 'OK'; if ($up.TotalDays -gt 14) { $status = 'WARN' }
    @{ Status = $status; Observation = ("Up {0:N1} days (last boot {1:yyyy-MM-dd HH:mm})" -f $up.TotalDays, $os.LastBootUpTime) }
}

Invoke-LabCheck $ctx 'System drive free space' {
    $drive = $env:SystemDrive
    $d = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='$drive'" -ErrorAction Stop
    $freeGB = [math]::Round($d.FreeSpace / 1GB, 1); $pct = [math]::Round(100 * $d.FreeSpace / $d.Size, 1)
    $status = 'OK'; if ($freeGB -lt $MinFreeGB -or $pct -lt 10) { $status = 'WARN' }
    @{ Status = $status; Observation = "$drive free: $freeGB GB ($pct %). Warn below $MinFreeGB GB or 10 % free (updates need working space)" }
}

foreach ($svc in 'wuauserv', 'BITS', 'CryptSvc', 'UsoSvc', 'TrustedInstaller') {
    Invoke-LabCheck $ctx "Service: $svc" {
        $s = Get-Service -Name $svc -ErrorAction Stop
        $status = 'OK'; if ($s.StartType -eq 'Disabled') { $status = 'FAIL' }
        @{ Status = $status; Observation = "$($s.DisplayName): $($s.Status), start type $($s.StartType) (Manual/stopped is normal when idle)" }
    }
}

Invoke-LabCheck $ctx 'Pending reboot markers' {
    $markers = @()
    if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired') { $markers += 'WindowsUpdate RebootRequired' }
    if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') { $markers += 'CBS RebootPending' }
    $pfro = (Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager' -Name PendingFileRenameOperations -ErrorAction SilentlyContinue)
    if ($pfro) { $markers += 'PendingFileRenameOperations' }
    if ($markers.Count -gt 0) { @{ Status = 'WARN'; Observation = "Reboot pending: $($markers -join ', ')" } }
    else { @{ Status = 'OK'; Observation = 'No pending-reboot markers found' } }
}

Invoke-LabCheck $ctx 'Most recent installed updates (Get-HotFix)' {
    $h = Get-HotFix -ErrorAction Stop | Where-Object { $_.InstalledOn } | Sort-Object InstalledOn -Descending | Select-Object -First 5
    $rows = $h | ForEach-Object { "{0}  {1}  {2:yyyy-MM-dd}" -f $_.HotFixID, $_.Description, $_.InstalledOn }
    $latest = $null; if ($h) { $latest = ($h | Select-Object -First 1).InstalledOn }
    $status = 'OK'
    if ($latest -and ((Get-Date) - $latest).TotalDays -gt 45) { $status = 'WARN' }
    @{ Status = $status; Observation = "Latest update installed: $(if ($latest) { $latest.ToString('yyyy-MM-dd') } else { 'unknown' })"; Detail = ($rows -join "`n") }
}

Invoke-LabCheck $ctx 'Windows Update client events (System log, last 30 days)' {
    try {
        $ev = Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Microsoft-Windows-WindowsUpdateClient'; StartTime = (Get-Date).AddDays(-30) } -MaxEvents 15 -ErrorAction Stop
    } catch {
        if ($_.Exception.Message -match '(?i)No events were found') { return @{ Status = 'INFO'; Observation = 'No Windows Update client events in the last 30 days' } }
        throw
    }
    $fail = @($ev | Where-Object { $_.Id -eq 20 -or $_.LevelDisplayName -eq 'Error' }).Count
    $rows = $ev | ForEach-Object { "{0:yyyy-MM-dd HH:mm}  id {1}  {2}" -f $_.TimeCreated, $_.Id, (($_.Message -split "`r?`n")[0]) }
    $status = 'OK'; if ($fail -gt 0) { $status = 'WARN' }
    @{ Status = $status; Observation = "$(@($ev).Count) recent events, $fail install failure(s) (event 20 / errors)"; Detail = ($rows -join "`n") }
}

Invoke-LabCheck $ctx 'Repair procedures not executed (documentation)' {
    @{ Status = 'INFO'; Observation = 'Not run by this read-only script: DISM /Online /Cleanup-Image /RestoreHealth and sfc /scannow (require elevation and modify system files); Windows Update troubleshooter. Use only with change approval.' }
}

Write-LabReport $ctx | Out-Null
