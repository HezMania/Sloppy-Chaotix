param([string]$SonLVLApiPath='F:\SonLVL\SonLVLAPI.dll')
$ErrorActionPreference='Stop'
Add-Type -Path $SonLVLApiPath
Add-Type -AssemblyName System.Drawing
$project=Split-Path -Parent $PSScriptRoot
$output=Join-Path $project 'TEMPfolder/sonlvl-previews'
[IO.Directory]::CreateDirectory($output)|Out-Null
[SonicRetro.SonLVL.API.LevelData]::LoadGame((Join-Path $project 'SonLVL INI Files/SonLVL.ini'))
$cases=@('Legacy Tower','Green Hill Zone Act 1','Botanic Base Level 1 - Day','Speed Slider Level 1 - Day','Amazing Arena Level 1 - Day','Marina Madness Level 1 - Day','Chaotix Techno Tower Level 1 - Day','Isolated Island Opening 1','World Entrance')
$results=@();$total=0
foreach($name in $cases) {
 [SonicRetro.SonLVL.API.LevelData]::LoadLevel($name,$true)
 $entries=@([SonicRetro.SonLVL.API.LevelData]::ObjTypes.GetEnumerator()|Sort-Object Key)
 $sheet=New-Object Drawing.Bitmap 960,([Math]::Ceiling($entries.Count/8)*100)
 $g=[Drawing.Graphics]::FromImage($sheet);$g.Clear([Drawing.Color]::FromArgb(40,40,40));$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
 $font=New-Object Drawing.Font 'Arial',8
 $samples=0;$n=0
 foreach($entry in $entries) {
  $definition=$entry.Value;$sprite=$definition.Image
  if($sprite.Width -le 0 -or $sprite.Height -le 0){throw "Empty image: $name $($entry.Key)"}
  foreach($subtype in $definition.Subtypes){$image=$definition.SubtypeImage($subtype);if($image.Width -le 0 -or $image.Height -le 0){throw "Empty subtype image: $name $($entry.Key) $subtype"};$samples++}
  foreach($placed in @([SonicRetro.SonLVL.API.LevelData]::Objects|Where-Object ID -eq $entry.Key)) {
   $image=$definition.GetSprite($placed);if($image.Width -le 0 -or $image.Height -le 0){throw "Empty placed image: $name $($entry.Key)"};$samples++
  }
  $bitmap=$sprite.GetBitmap().ToBitmap([SonicRetro.SonLVL.API.LevelData]::BmpPal)
  $palette=$bitmap.Palette;$palette.Entries[0]=[Drawing.Color]::Transparent;$bitmap.Palette=$palette
  $scale=[Math]::Min(1,[Math]::Min(110.0/$bitmap.Width,68.0/$bitmap.Height))
  $x=($n%8)*120;$y=[Math]::Floor($n/8)*100
  $g.DrawImage($bitmap,[int]($x+60-$bitmap.Width*$scale/2),[int]($y+34-$bitmap.Height*$scale/2),[int][Math]::Max(1,$bitmap.Width*$scale),[int][Math]::Max(1,$bitmap.Height*$scale))
  $g.DrawString(('{0:X2} {1}' -f $entry.Key,$definition.Name),$font,[Drawing.Brushes]::White,[Drawing.RectangleF]::new($x+3,$y+70,114,28))
  $bitmap.Dispose();$n++
 }
 $path=Join-Path $output (($name -replace '[^A-Za-z0-9]+','-')+'.png');$sheet.Save($path,[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$font.Dispose();$sheet.Dispose()
 $results+=[pscustomobject]@{level=$name;definitions=$entries.Count;subtypeAndPlacementPreviews=$samples;contactSheet=$path};$total+=$samples
 Write-Output "$name : $($entries.Count) definitions : $samples previews"
}
[pscustomobject]@{status='PASS';previewCalls=$total;levels=$results}|ConvertTo-Json -Depth 5|Set-Content (Join-Path $project '32x/generated/sonlvl-preview-audit.json')
