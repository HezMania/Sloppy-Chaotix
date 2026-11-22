Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
Add-Type -ReferencedAssemblies 'F:\SonLVL\SonLVLAPI.dll' -TypeDefinition 'using System;using SonicRetro.SonLVL.API;public static class SpringEditorLog{public static void Attach(){LevelData.LogEvent+=a=>{foreach(string s in a)Console.WriteLine(s);};}}'
[SpringEditorLog]::Attach()
[SonicRetro.SonLVL.API.LevelData]::LoadGame('F:\SonLVL\Dissasemblies\Sonic Engine\SonLVL INI Files\SonLVL.ini')
[SonicRetro.SonLVL.API.LevelData]::LoadLevel('Speed Slider Level 1 - Day',$true)
