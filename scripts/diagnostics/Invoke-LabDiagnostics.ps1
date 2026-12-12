<#
.SYNOPSIS
    Runs the five read-only LAB diagnostic scripts in sequence.
.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\diagnostics\Invoke-LabDiagnostics.ps1 -OutDir .\documentation\evidence\milestone-2\diagnostics -ExecutedBy "Charles Hawkins"
.NOTES
    -ExecutionPolicy Bypass applies to this one PowerShell process only; it does not change the
    machine or user execution policy.
#>
[CmdletBinding()]
param(
    [string] $OutDir,
    [string] $ExecutedBy = 'unspecified',
    [switch] $NoRedact
)
$map = [ordered]@{
    'Invoke-LabIdentityDiagnostics.ps1'     = 'INC0010009'
    'Invoke-LabNetworkDiagnostics.ps1'      = 'INC0010003'
    'Invoke-LabEndpointDiagnostics.ps1'     = 'INC0010012'
    'Invoke-LabApplicationDiagnostics.ps1'  = 'INC0010016'
    'Invoke-LabSecurityEventCollection.ps1' = 'INC0010032'
}
foreach ($s in $map.Keys) {
    $path = Join-Path $PSScriptRoot $s
    Write-Host "=== $s ($($map[$s])) ==="
    & $path -OutDir $OutDir -ExecutedBy $ExecutedBy -IncidentNumber $map[$s] -NoRedact:$NoRedact
}
