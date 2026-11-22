param([string]$SonLVLApiPath='F:\SonLVL\SonLVLAPI.dll')
$ErrorActionPreference='Stop'
Add-Type -Path $SonLVLApiPath
$project=Split-Path -Parent $PSScriptRoot
foreach($profile in @('SonLVL.ini','SonLVL.rev00.ini')) {
 [SonicRetro.SonLVL.API.LevelData]::LoadGame((Join-Path $project "SonLVL INI Files\$profile"))
 foreach($section in 1..5) {
  try {[SonicRetro.SonLVL.API.LevelData]::LoadLevel("Isolated Island Opening $section",$true)} catch {Write-Output $_.Exception.ToString(); throw}
  if([SonicRetro.SonLVL.API.LevelData]::Tiles.Count -ne1018){throw 'Island shared tile count differs'}
  Write-Output "$profile Opening$section loaded1018 shared tiles"
 }
}
