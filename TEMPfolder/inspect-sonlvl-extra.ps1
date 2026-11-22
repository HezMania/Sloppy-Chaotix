Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
$t=[SonicRetro.SonLVL.API.LevelData]
$t.GetEvent('LogEvent').EventHandlerType.GetMethod('Invoke').ToString()
$t.GetMethods() | Where-Object Name -Match 'Draw|Palette|LoadGame|LoadLevel' | ForEach-Object {$_.ToString()}
[Reflection.Assembly]::LoadFile('F:\SonLVL\SonLVLAPI.dll').GetTypes()|Where-Object Name -Match 'GameInfo|LevelInfo|ImageFrom|LayoutFormat' | ForEach-Object {$_.FullName}
