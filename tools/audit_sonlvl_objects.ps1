param([string]$ReportPath='32x/generated/sonlvl-object-audit.json')
$ErrorActionPreference='Stop'
Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
[Reflection.Assembly]::LoadWithPartialName('System.Drawing')|Out-Null
Add-Type -ReferencedAssemblies 'F:\SonLVL\SonLVLAPI.dll' -TypeDefinition @"
using System;using System.Collections.Concurrent;using SonicRetro.SonLVL.API;
public static class SonLVLAuditLog { public static ConcurrentQueue<string> Lines=new ConcurrentQueue<string>();public static void Attach(){LevelData.LogEvent+=a=>{foreach(string s in a)Lines.Enqueue(s);};}public static void Clear(){string v;while(Lines.TryDequeue(out v)){} } }
"@
[SonLVLAuditLog]::Attach()
$root=Split-Path -Parent $PSScriptRoot
$report=@()
foreach($profile in @('SonLVL.ini','SonLVL.rev00.ini')){
 [SonicRetro.SonLVL.API.LevelData]::LoadGame((Join-Path $root "SonLVL INI Files\$profile"))
 $names=@([SonicRetro.SonLVL.API.LevelData]::Game.Levels.Keys)
 foreach($name in $names){
  [SonLVLAuditLog]::Clear();$ok=$true;$errorText='';$missing=@();$placeholders=@()
  try{[SonicRetro.SonLVL.API.LevelData]::LoadLevel($name,$true)
   foreach($id in @([SonicRetro.SonLVL.API.LevelData]::Objects|ForEach-Object {$_.ID}|Sort-Object -Unique)){
    if(-not [SonicRetro.SonLVL.API.LevelData]::ObjTypes.ContainsKey([byte]$id)){$missing+=('{0:X2}' -f $id)}
   }
   foreach($entry in [SonicRetro.SonLVL.API.LevelData]::INIObjDefs.GetEnumerator()){
    $d=$entry.Value
    if($entry.Key -match '^[A-Fa-f0-9]{2}$' -and -not($d.CodeFile -or $d.XMLFile -or $d.Art -or $d.Image)){$placeholders+=$entry.Key}
   }
  }catch{$ok=$false;$errorText=$_.Exception.ToString()}
  $errors=@([SonLVLAuditLog]::Lines.ToArray()|Where-Object {$_ -match 'failed|Exception|not found|error'})
  $report+=[pscustomobject]@{profile=$profile;level=$name;loaded=$ok;error=$errorText;objectErrors=$errors;missing=$missing;placeholders=$placeholders}
  Write-Output "$profile : $name : $ok : $($errors.Count) errors : $($missing -join ',') missing"
 }
}
$report|ConvertTo-Json -Depth 5|Set-Content (Join-Path $root $ReportPath)
if(@($report|Where-Object {(-not $_.loaded) -or $_.objectErrors.Count -or $_.missing.Count -or $_.placeholders.Count}).Count){throw 'SonLVL object audit failed; see the JSON report.'}
