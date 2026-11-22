Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
$f=New-Object SonicRetro.SonLVL.API.S1.Object
$o=$f.ReadLayout([byte[]](0,1,0x32,0x34,0xA5,0x42,255,255))
$o[0].GetType().FullName
$o[0]|Format-List *
