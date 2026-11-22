param([string]$SonLVLApiPath = (Join-Path $PSScriptRoot '..\..\..\SonLVLAPI.dll'))
$ErrorActionPreference = 'Stop'
Add-Type -Path ([IO.Path]::GetFullPath($SonLVLApiPath))
$bbzProject = Split-Path -Parent $PSScriptRoot
$bbzCommonHash = $null
foreach ($bbzConfig in @('SonLVL.ini','SonLVL.rev00.ini')) {
    [SonicRetro.SonLVL.API.LevelData]::LoadGame((Join-Path $bbzProject "SonLVL INI Files\$bbzConfig"))
    foreach ($bbzNumber in 1..5) {
        [SonicRetro.SonLVL.API.LevelData]::LoadLevel("Botanic Base Level $bbzNumber - Day", $true)
        $bbzBytes = New-Object IO.MemoryStream
        foreach ($bbzTile in 0..910) {
            $bbzData = [SonicRetro.SonLVL.API.LevelData]::Tiles[$bbzTile]
            $bbzBytes.Write($bbzData,0,$bbzData.Length)
        }
        $bbzSha = [Security.Cryptography.SHA256]::Create()
        $bbzHash = [BitConverter]::ToString($bbzSha.ComputeHash($bbzBytes.ToArray()))
        $bbzSha.Dispose(); $bbzBytes.Dispose()
        if ($null -eq $bbzCommonHash) { $bbzCommonHash = $bbzHash }
        if ($bbzHash -ne $bbzCommonHash) { throw "Common tiles differ in $bbzConfig level $bbzNumber" }
        Write-Output "$bbzConfig : Botanic Base $bbzNumber loaded; 911 common tiles match"
    }
}
