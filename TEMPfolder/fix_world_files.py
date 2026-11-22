from pathlib import Path
p=Path('tools/build_world_stage_config.py');s=p.read_text().replace('bgm_ISL','bgm_World').replace('runtime_tiles=len(unique),','runtime_tiles=len(complete)//32,terrain_tiles=len(unique),');p.write_text(s)
p=Path('_inc/World Config.asm');s=p.read_text()+'\n include "_inc/World Native Maps.asm"\n';p.write_text(s)
p=Path('tools/build_world_editor.py');s=Path('tools/build_island_editor.py').read_text();s=s.replace("meta=json.loads((ROOT/'levels/island-import.json').read_text())['levels'][::2]", "meta=[dict(level=1,bounds=json.loads((ROOT/'levels/world-import.json').read_text())['bounds'],source_level=2)]")
s=s.replace('Isolated Island Opening {n}','World Entrance').replace('Isolated Island Opening ', 'World Entrance').replace('Island Shared','World Shared').replace('objIsland.ini','objWorld.ini').replace('island{n}-md.bin','world.bin').replace('island{n}-morning.bin','world-day.bin').replace('Isolated Island {n} {name}','World Entrance {name}').replace('Island Primary','World Primary').replace('Island Secondary','World Secondary').replace('island{n}.bin','world.bin')
s=s.replace("r'(?ms)^\\[World Entrance\\d+\\]", "r'(?ms)^\\[World Entrance\\]")
p.write_text(s)
