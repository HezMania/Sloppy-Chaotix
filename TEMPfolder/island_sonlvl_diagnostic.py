from pathlib import Path
p=Path('tools/check_island_sonlvl.ps1');s=p.read_text().replace('[SonicRetro.SonLVL.API.LevelData]::LoadLevel("Isolated Island Opening $section",$true)','try {[SonicRetro.SonLVL.API.LevelData]::LoadLevel("Isolated Island Opening $section",$true)} catch {Write-Output $_.Exception.ToString(); throw}');p.write_text(s)
