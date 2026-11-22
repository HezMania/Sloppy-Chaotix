param([string]$SonLVLApiPath='F:\SonLVL\SonLVLAPI.dll')
$ErrorActionPreference='Stop'
Add-Type -Path $SonLVLApiPath
$project=Split-Path -Parent $PSScriptRoot
foreach($profile in @('SonLVL.ini','SonLVL.rev00.ini')) {
 [SonicRetro.SonLVL.API.LevelData]::LoadGame((Join-Path $project "SonLVL INI Files\$profile"))
 try {[SonicRetro.SonLVL.API.LevelData]::LoadLevel("World Entrance",$true)} catch {Write-Output $_.Exception.ToString(); throw}
 if([SonicRetro.SonLVL.API.LevelData]::Tiles.Count -ne1132){throw 'World shared tile count differs'}
 Write-Output "$profile World Entrance loaded1132 shared tiles"
}
