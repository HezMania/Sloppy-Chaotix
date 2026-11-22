Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
$a=[SonicRetro.SonLVL.API.LevelData].Assembly
foreach($n in @('LevelData','ObjectData','LayoutData','LevelInfo','GameInfo','PixelStrip','ObjectHelper','S3K.Layout')) {
 $t=$a.GetType('SonicRetro.SonLVL.API.'+$n);Write-Output ('TYPE '+$n)
 $t.GetFields()|ForEach-Object{"FIELD $($_.FieldType) $($_.Name)"}
 if($n -eq 'LevelData'){$t.GetEvents()|ForEach-Object{$_.ToString()}}
 if($n -in @('ObjectHelper','S3K.Layout')){$t.GetMethods()|Where-Object {$_.DeclaringType -eq $t}|ForEach-Object {$_.ToString()}}
}
