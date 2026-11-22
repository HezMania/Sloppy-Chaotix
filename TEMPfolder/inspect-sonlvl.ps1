Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
foreach($n in @('Sprite','SpriteInfo','ObjectDefinition','ObjectData','LayoutFormat','LayoutFormatCombined','LayoutData','BitmapBits','LevelData','XMLObjectDefinition','ImageFromBitmap')) {
 $t=[SonicRetro.SonLVL.API.LevelData].Assembly.GetType('SonicRetro.SonLVL.API.'+$n)
 if($null -eq $t){continue}
 Write-Output ('TYPE '+$t.FullName)
 $t.GetConstructors() | ForEach-Object {$_.ToString()}
 $t.GetProperties() | ForEach-Object {"PROP $($_.PropertyType) $($_.Name)"}
 if($n -in @('LayoutFormat','LayoutFormatCombined','LayoutData','ObjectDefinition','ObjectData','Sprite','SpriteInfo')){$t.GetMethods() | Where-Object {$_.DeclaringType -eq $t} | ForEach-Object {$_.ToString()}}
}
