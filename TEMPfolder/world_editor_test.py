from pathlib import Path
p=Path('tools/build_world_editor.py');s=p.read_text().replace('Add only five Island sections to both editor profiles, preserving all other levels.','Add one World Entrance editor section without changing existing levels.').replace('Both SonLVL profiles preserve existing sections and add5 Island openings with shared editable art/maps','Both SonLVL profiles preserve existing sections and add World Entrance with shared editable art/maps');p.write_text(s)
s=Path('tools/check_island_sonlvl.ps1').read_text();start=s.index(' foreach($section in 1..5)');s=s[:start]+''' try {[SonicRetro.SonLVL.API.LevelData]::LoadLevel("World Entrance",$true)} catch {Write-Output $_.Exception.ToString(); throw}
 if([SonicRetro.SonLVL.API.LevelData]::Tiles.Count -ne1132){throw 'World shared tile count differs'}
 Write-Output "$profile World Entrance loaded1132 shared tiles"
}
''';Path('tools/check_world_sonlvl.ps1').write_text(s)
