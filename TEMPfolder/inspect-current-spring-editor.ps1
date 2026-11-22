Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
[SonicRetro.SonLVL.API.LevelData]::LoadGame('F:\SonLVL\Dissasemblies\Sonic Engine\SonLVL INI Files\SonLVL.ini')
[SonicRetro.SonLVL.API.LevelData]::LoadLevel('Speed Slider Level 1 - Day',$true)
$d=[SonicRetro.SonLVL.API.LevelData]::ObjTypes[[byte]4]
$d.GetType().FullName
$d | Format-List Name,Subtypes,DefaultSubtype
[SonicRetro.SonLVL.API.LevelData]::INIObjDefs['04'] | Format-List *
