Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
[SonicRetro.SonLVL.API.LevelData]::LoadGame('F:\SonLVL\Dissasemblies\Sonic Engine\SonLVL INI Files\SonLVL.ini')
[SonicRetro.SonLVL.API.LevelData]::LoadLevel('World Entrance',$true)
foreach($id in @(0x60,0x61)){
 $d=[SonicRetro.SonLVL.API.LevelData]::ObjTypes[[byte]$id]
 Write-Output "$id : $($d.GetType().FullName) : $($d.Image.Bounds) : $($d.Name)"
 [SonicRetro.SonLVL.API.LevelData]::INIObjDefs[('{0:X2}' -f $id)].Image
 $bmp=$d.Image.GetBitmap().ToBitmap([SonicRetro.SonLVL.API.LevelData]::BmpPal);$bmp.Save("F:\SonLVL\Dissasemblies\Sonic Engine\TEMPfolder\world-preview-$id.png");$bmp.Dispose()
}
