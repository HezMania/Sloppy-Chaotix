Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
[SonicRetro.SonLVL.API.BitmapBits].GetMethods()|Where-Object Name -eq 'ToBitmap'|ForEach-Object {$_.ToString()}
