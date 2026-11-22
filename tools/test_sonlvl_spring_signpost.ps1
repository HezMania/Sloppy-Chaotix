param([string]$SonLVLApiPath='F:\SonLVL\SonLVLAPI.dll')
$ErrorActionPreference='Stop'
Add-Type -Path $SonLVLApiPath
Add-Type -AssemblyName System.Drawing
$root=Split-Path -Parent $PSScriptRoot
$cases=@('Legacy Tower','Green Hill Zone Act 1','Botanic Base Level 1 - Day','Speed Slider Level 1 - Day','Amazing Arena Level 1 - Day','Marina Madness Level 1 - Day','Chaotix Techno Tower Level 1 - Day','Isolated Island Opening 1','World Entrance')
$rows=@()
foreach($profile in @('SonLVL.ini','SonLVL.rev00.ini')){
 [SonicRetro.SonLVL.API.LevelData]::LoadGame((Join-Path $root "SonLVL INI Files/$profile"))
 foreach($name in $cases){
  [SonicRetro.SonLVL.API.LevelData]::LoadLevel($name,$true)
  foreach($duplicate in @([byte]2,[byte]0x41)){
   if([SonicRetro.SonLVL.API.LevelData]::ObjTypes.ContainsKey($duplicate)){throw "Duplicate spring definition in $profile / $name : $duplicate"}
  }
  $types=[SonicRetro.SonLVL.API.LevelData]::ObjTypes
  if(-not $types.ContainsKey([byte]4)){throw "Object 04 missing: $profile / $name"}
  $spring=$types[[byte]4];$sign=$types[[byte]0x0D]
  if($spring.Name -notmatch 'Spring'){throw "Object 04 is not a spring: $name"}
  if($sign.Name -notmatch 'Signpost.*32X'){throw "Old signpost definition: $name"}
  if($sign.Image.Width -ne 48 -or $sign.Image.Height -ne 56){throw "Wrong signpost shape: $name $($sign.Image.Width)x$($sign.Image.Height)"}
  if($spring.GetType().FullName -eq 'SonicRetro.SonLVL.API.DefaultObjectDefinition'){throw "Spring used fallback definition: $name"}
  $subtypes=@($spring.Subtypes)
  if(-not $subtypes.Count){throw "Missing spring subtype choices: $name"}
  foreach($subtype in $subtypes){$image=$spring.SubtypeImage($subtype);if($image.Width -le 0 -or $image.Height -le 0){throw "Empty spring subtype $subtype : $name"}}
  $placed=0
  foreach($obj in [SonicRetro.SonLVL.API.LevelData]::Objects){
   if($obj.ID -eq 2 -or $obj.ID -eq 0x41){throw "Legacy spring ID in $name"}
   if($obj.ID -eq 4){$image=$spring.GetSprite($obj);if($image.Width -le 0 -or $image.Height -le 0){throw "Empty placed spring: $name"};$placed++}
  }
  $rows+=[pscustomobject]@{profile=$profile;level=$name;springID='04';spring=$spring.Name;subtypes=$subtypes.Count;placedSprings=$placed;signpost=$sign.Name;signpostWidth=$sign.Image.Width;signpostHeight=$sign.Image.Height;duplicatesAbsent=$true}
  Write-Output "$profile : $name : Object 04 : $($subtypes.Count) subtype previews : new signpost"
 }
}
[pscustomobject]@{status='PASS';selectedTest=1;cases=$rows;gameplayAndTimingNotRun=$true}|ConvertTo-Json -Depth 6|Set-Content (Join-Path $root '32x/generated/sonlvl-spring-signpost-api.json')
