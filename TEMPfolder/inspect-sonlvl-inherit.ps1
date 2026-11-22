Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
foreach($n in @('S1.S1ObjectEntry','Entry','ObjectEntry','S3K.Layout','LayoutFormatCombined')){
$t=[SonicRetro.SonLVL.API.LevelData].Assembly.GetType('SonicRetro.SonLVL.API.'+$n);Write-Output ('TYPE '+$n)
$t.GetConstructors([Reflection.BindingFlags]'Public,NonPublic,Instance')|ForEach-Object {$_.ToString()}
$t.GetFields([Reflection.BindingFlags]'Public,NonPublic,Instance')|ForEach-Object {"FIELD $($_.FieldType) $($_.Name)"}
$t.GetMethods()|Where-Object {$_.DeclaringType -eq $t}|ForEach-Object {"$($_.ToString()) virtual=$($_.IsVirtual) final=$($_.IsFinal) abstract=$($_.IsAbstract)"}
}
