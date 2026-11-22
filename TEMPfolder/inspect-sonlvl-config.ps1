Add-Type -Path 'F:\SonLVL\SonLVLAPI.dll'
foreach($n in @('GameInfo','LevelInfo')){$t=[SonicRetro.SonLVL.API.LevelData].Assembly.GetType('SonicRetro.SonLVL.API.'+$n);Write-Output $n;$t.GetProperties()|ForEach-Object{"$($_.PropertyType) $($_.Name)"}}
